"""Stage the complete original NPC/monster catalog without changing LFS pointers.

Only the two requested database objects are fetched. CHF, dialogue and vendor
references are indexed against shipped paths; their presence is not a claim
that corresponding runtime behavior has been ported.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import subprocess

from .corpus import pointer, safe_file
from .crow_data import decode_crows
from .game_catalog import fetch, original
from .game_data import string_table


def level_links(catalog, output):
    path = output / "world_catalog.json"
    if not path.is_file():
        return dict(levels=0, schedules=0, linked=0, missing_native_ids=[])
    world = json.loads(path.read_text())
    by_id = {row["native_id"]: row for row in catalog["entries"]}
    seen, schedules, linked, missing = set(), 0, 0, Counter()
    for world_row in world.get("maps", []):
        rel = world_row.get("level", {}).get("path", "")
        if not rel or rel in seen:
            continue
        path = output / rel
        if not safe_file(output, path) or path.stat().st_size > 64 * 1024 * 1024:
            raise ValueError("Unsafe or missing generated native level " + rel)
        seen.add(rel)
        level = json.loads(path.read_text())
        for index, schedule in enumerate(level.get("spawn_schedules", [])):
            schedules += 1
            native_id = int(schedule["native_id"])
            if native_id not in by_id:
                missing[native_id] += 1
                continue
            linked += 1
            by_id[native_id].setdefault("level_uses", []).append(dict(
                map_native_id=world_row["native_id"], level=rel, schedule_index=index,
                source=level["source"], source_sha256=level["source_sha256"]))
    return dict(levels=len(seen), schedules=schedules, linked=linked,
                missing_native_ids=[dict(native_id=k, schedules=v) for k, v in sorted(missing.items())])


def reference_index(root, rows):
    # DxGlobalStage/DxResponseMan configure these native roots. Searching all
    # of glogic recursively incorrectly treats archived dialogue names as
    # ambiguous, and misses the separate server-only generated-item tables.
    roots = {"skin_object": "data/skinobject", "dialogue": "data/glogic/npctalk",
             "sale_file": "data/glogic", "shop_file": "data/glogic", "item_exchange_file": "data/glogic",
             "quest_item_file": "data/glogicserver", "item_drop_file": "data/glogicserver"}
    names = {}
    for folder_name in set(roots.values()):
        folder = root / folder_name
        indexed = defaultdict(list)
        for path in folder.iterdir():
            if path.is_file() and safe_file(root, path):
                indexed[path.name.casefold()].append(path)
        names[folder_name] = indexed
    refs = set()
    for row in rows:
        action, drops = row["action"], row["drops"]
        refs.add(("skin_object", row["skin_object"]))
        for key in ("dialogue", "shop_file", "item_exchange_file"):
            refs.add((key, action[key]))
        refs.update(("sale_file", name) for name in action["sale_files"])
        refs.update((key, drops[key]) for key in ("quest_item_file", "item_drop_file"))
    out = []
    for kind, name in sorted(refs):
        if not name:
            continue
        row = dict(kind=kind, reference=name, status="SOURCE_MISSING_OR_UNSAFE")
        normalized = name.replace("\\", "/")
        paths = names[roots[kind]].get(normalized.casefold(), []) if Path(normalized).name == normalized else []
        if len(paths) == 1:
            path = paths[0]
            mark = pointer(path)
            row.update(path=path.relative_to(root).as_posix(), status="SOURCE_REFERENCE_INDEXED",
                       source_sha256=mark["oid"] if mark else hashlib.sha256(path.read_bytes()).hexdigest(),
                       source_bytes=mark["declared_size"] if mark else path.stat().st_size,
                       content_decoded=False)
        elif len(paths) > 1:
            row["status"] = "SOURCE_REFERENCE_AMBIGUOUS"
        out.append(row)
    return out


def stage(root, output, do_fetch=False):
    root, output = root.resolve(), output.resolve()
    if output.is_relative_to(root):
        raise ValueError("Catalog output must be outside original source assets")
    paths = [Path("data/glogic/crow.mnsf"), Path("data/glogic/CrowStrTable.txt")]
    if do_fetch:
        fetch(root, paths)
    objects = Path(subprocess.check_output(["git", "rev-parse", "--git-common-dir"], text=True).strip()) / "lfs/objects"
    raw, text_raw = (original(root, p, objects).read_bytes() for p in paths)
    texts = string_table(text_raw)
    catalog = decode_crows(raw, paths[0].as_posix(), texts=texts["records"])
    catalog["localization"] = {k: v for k, v in texts.items() if k != "records"}
    catalog["reference_inventory"] = reference_index(root, catalog["entries"])
    catalog["counts"]["reference_status"] = dict(Counter(r["status"] for r in catalog["reference_inventory"]))
    catalog["level_links"] = level_links(catalog, output)
    output.mkdir(parents=True, exist_ok=True)
    (output / "crow_catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, separators=(",", ":")) + "\n")
    return catalog


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("RanClient/RAN EP7"))
    parser.add_argument("--output", type=Path, default=Path("RanGodot/generated"))
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    result = stage(args.source, args.output, args.fetch)
    print("CROW_CATALOG_PASS", json.dumps(dict(counts=result["counts"], levels=result["level_links"])))


if __name__ == "__main__":
    main()
