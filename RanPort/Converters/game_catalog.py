"""Stage original item/skill metadata and verified GUI atlas images for Godot.

Reads source assets or SHA-256-checked LFS objects without changing pointers.
Missing art and text remain explicit in the report. Catalog entries are not
inventory instances and never grant items or learned skills.
"""
import argparse
from collections import Counter
import gzip
import json
from pathlib import Path
import subprocess
import tempfile

from .corpus import source_for
from .game_data import decode_items, string_table
from .pipeline import digest, pointer
from .skill_data import decode_skills
from .texture_material import stage_texture


def gui_source(root, reference, *, provenance=None):
    """Resolve native GUI filenames without choosing an ambiguous source.

    TextureContainer::GetTextureFilePath tries MTF, then the requested name,
    then CFileFindTree::FindPathNameNoExtension. The latter strips the last
    extension and searches for that text within the indexed filename. Permit
    this last rule only for one distinct filename; filesystem iteration order
    cannot prove which of several different images the original client used.
    """
    root = Path(root)
    reference = reference.replace("\\", "/")
    if (not reference or reference in (".", "..") or reference != Path(reference).name
            or any(c in reference for c in ":,*?[]\0")):
        return None
    names = {}
    for folder in (root / "textures/gui", root / "data/textures/gui"):
        if (not folder.is_dir() or folder.is_symlink()
                or not folder.resolve().is_relative_to(root.resolve())):
            continue
        for path in folder.iterdir():
            if path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(root.resolve()):
                names.setdefault(path.name.casefold(), []).append(path)
    name = reference.casefold()
    dot = name.rfind(".")
    packed = name[:dot] + ".mtf" if dot >= 0 else ""
    method, matched = "EXACT_FILENAME", name
    if packed and packed in names:
        method, matched = "NATIVE_MTF_PRIORITY", packed
    elif name not in names:
        # CFileFind.cpp FindPathNameNoExtension only runs its substring search
        # when the requested name has an extension. Do not invent stem aliases.
        fallback = sorted(key for key in names if name[:dot] in key) if dot >= 0 else []
        if not fallback:
            return None
        if len(fallback) != 1:
            raise ValueError("Ambiguous native GUI filename fallback " + reference)
        method, matched = "NATIVE_FILENAME_SUBSTRING_FALLBACK", fallback[0]
    candidates = sorted(names[matched], key=lambda path: path.as_posix())
    equivalence = None
    if len(candidates) > 1:
        fingerprints = []
        for path in candidates:
            metadata = pointer(path)
            fingerprint = ((metadata.get("oid"), metadata.get("declared_size")) if metadata
                           else (digest(path), path.stat().st_size))
            if not fingerprint[0] or not fingerprint[1]:
                raise ValueError("Malformed native GUI atlas pointer " + reference)
            fingerprints.append(fingerprint)
        if len(set(fingerprints)) != 1:
            raise ValueError("Ambiguous native GUI atlas " + reference)
        equivalence = dict(sha256=fingerprints[0][0], bytes=fingerprints[0][1])
    selected = candidates[0].relative_to(root)
    if provenance is not None:
        provenance.update(reference=reference, method=method, matched_filename=matched,
                          selected=selected.as_posix(),
                          candidates=[p.relative_to(root).as_posix() for p in candidates])
        if equivalence is not None:
            provenance["equivalent_sources"] = equivalence
    return selected


def fetch(root, paths):
    if not paths:
        return
    if any(any(c in p.as_posix() for c in ",*?[]") for p in paths):
        raise ValueError("Unsafe LFS inclusion path")
    repo = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()).resolve()
    relative_root = root.resolve().relative_to(repo)
    subprocess.run(["git", "lfs", "fetch", "--include=" + ",".join((relative_root / p).as_posix() for p in paths),
                    "--exclude=", "origin", "HEAD"], check=True, timeout=900)


def original(root, relative, objects):
    source, _, _ = source_for(root, relative, None, objects)
    if source is None:
        raise ValueError(f"Unhydrated source {relative}; use --fetch")
    return source


def stage(root, output, do_fetch=False):
    objects = Path(subprocess.check_output(["git", "rev-parse", "--git-common-dir"], text=True).strip()) / "lfs/objects"
    catalogs, all_rows = {}, []
    for key, database, localization, decoder in (
            ("items", "Item.isf", "ItemStrtable.txt", decode_items),
            ("skills", "skill.ssf", "SkillStrTable.txt", decode_skills)):
        database = Path("data/glogic") / database
        localization = Path("data/glogic") / localization
        if do_fetch:
            fetch(root, [database, localization])
        texts = string_table(original(root, localization, objects).read_bytes())
        catalog = decoder(original(root, database, objects).read_bytes(), database.as_posix(), texts=texts["records"])
        catalog["localization"] = {k: v for k, v in texts.items() if k != "records"}
        catalogs[key] = catalog
        all_rows.extend(catalog[key])
    references = {r["inventory_file"] for r in all_rows if r["inventory_file"]}
    lookups = {name: {} for name in sorted(references)}
    paths = {name: gui_source(root, name, provenance=lookups[name]) for name in lookups}
    if do_fetch:
        fetch(root, sorted(set(p for p in paths.values() if p is not None)))
    output.mkdir(parents=True, exist_ok=True)
    atlases, blockers = {}, []
    with tempfile.TemporaryDirectory(prefix=".ran-catalog-", dir=output) as tmp:
        staged = {}
        for name, rel in paths.items():
            if rel is None:
                blockers.append(dict(source=name, reason="ATLAS_SOURCE_MISSING_OR_UNSAFE"))
                continue
            if rel not in staged:
                target = Path(tmp) / (rel.name.lower() + ".png")
                report = stage_texture(original(root, rel, objects), target, original_name=rel.name)
                destination = output / "items" / target.name
                destination.parent.mkdir(parents=True, exist_ok=True)
                target.replace(destination)
                report.update(source=rel.as_posix(), png=destination.relative_to(output).as_posix())
                report["native_gui_lookups"] = []
                staged[rel] = report
            staged[rel]["native_gui_lookups"].append(lookups[name])
            atlases[name] = staged[rel]
    resolved = 0
    for row in all_rows:
        atlas = atlases.get(row["inventory_file"])
        x, y = row["icon_native_id"] & 65535, row["icon_native_id"] >> 16
        if atlas:
            width, height = atlas["dimensions"]
            # SkillFunc normalizes 35px cells against a 512x256 reference
            # texture. Preserve those UVs if source image dimensions differ.
            region = [x * 35 * width / 512, y * 35 * height / 256,
                      35 * width / 512, 35 * height / 256]
            if region[0] + region[2] <= width and region[1] + region[3] <= height:
                row["icon"] = dict(sheet=atlas["png"], x=region[0], y=region[1], w=region[2], h=region[3])
                resolved += 1
            else:
                blockers.append(dict(native_id=row["native_id"], reason="ICON_OUTSIDE_ATLAS"))
        # Source/header records and unknown types are still searchable, but
        # consumers can never use this report to mint a live item instance.
    catalogs["items"]["unknown_item_types"] = dict(Counter(r["item_type"] for r in catalogs["items"]["items"] if r["item_type"] >= 85))
    summary = dict(atlas_sheets=len(staged), resolved_icons=resolved, art_blockers=blockers,
                   native_filename_aliases=[proof for proof in lookups.values()
                       if proof.get("method") == "NATIVE_FILENAME_SUBSTRING_FALLBACK"],
                   unknown_item_types=catalogs["items"]["unknown_item_types"], original_parity_verified=False)
    for key, catalog in catalogs.items():
        rows = catalog[key]
        resolved = sum("icon" in r for r in rows)
        catalog["art"] = dict(sheets=list(staged.values()), resolved_icons=resolved, blockers=blockers)
        catalog["unresolved_names"] = [r["native_id"] for r in rows if not r["name_resolved"]]
        # Detailed source evidence stays available offline. Runtime loads only
        # what UI windows need, not thousands of block hashes/unused effect refs.
        audit = output / "catalog_audit" / (key + ".full.json.gz")
        audit.parent.mkdir(parents=True, exist_ok=True)
        audit.write_bytes(gzip.compress(json.dumps(catalog, ensure_ascii=False, separators=(",", ":")).encode(), compresslevel=1, mtime=0))
        common = ("native_id", "name", "name_id", "description", "name_resolved", "icon",
                  "class_mask", "min_level", "max_level")
        item_fields = ("category", "item_type", "rarity", "width", "height", "equip_slots", "enabled",
                       "max_stack", "required_stats", "school_mask", "required_alignment", "required_pa", "required_sa",
                       "required_activity", "required_contribution", "required_user_num", "flags", "suit_data",
                       "buy_price", "sell_price")
        skill_fields = ("levels", "learn", "learn_view", "role", "grade", "apply", "action")
        keep = common + (item_fields if key == "items" else skill_fields)
        runtime = {k: v for k, v in catalog.items() if k != key and k != "art"}
        runtime[key] = [{k: r[k] for k in keep if k in r} for r in rows]
        runtime["full_audit"] = audit.relative_to(output).as_posix()
        target = output / (key + ".json")
        target.write_text(json.dumps(runtime, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        summary[key + "_runtime_bytes"] = target.stat().st_size
        summary[key] = len(rows)
        summary[key + "_named"] = len(rows) - len(catalog["unresolved_names"])
        summary[key + "_icons"] = resolved
    (output / "game_catalog_report.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", type=Path, default=Path("RanClient/RAN EP7"))
    parser.add_argument("--out", type=Path, default=Path("RanGodot/generated"))
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    if args.out.resolve().is_relative_to(args.client.resolve()):
        parser.error("Output must not overwrite client sources")
    summary = stage(args.client, args.out, args.fetch)
    print("ORIGINAL_GAME_CATALOG", json.dumps({k: v for k, v in summary.items() if k != "art_blockers"}))


if __name__ == "__main__":
    main()
