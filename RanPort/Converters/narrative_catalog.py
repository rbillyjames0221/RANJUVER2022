"""Stage all shipped QST/NTK definitions and report original reference gaps.

Files remain offline evidence. No NPC choice executes, no condition is tested
against a player, and no quest state or reward is granted by this module.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import subprocess

from .bytecrypt import OriginalByteCrypt
from .corpus import safe_file
from .dialogue_data import decode_dialogue
from .game_catalog import fetch, original
from .pipeline import pointer
from .quest_data import decode_quest, decode_quest_registry
from .skin_piece import PieceError


NONE_ID = 0xffffffff


def bind_registry(quests, registry):
    by_name, missing = {}, []
    for row in quests:
        name = Path(row["source"]).name.casefold()
        if name in by_name:
            raise PieceError("Ambiguous quest filename " + name)
        by_name[name] = row
        row["native_ids"] = []
    effective = {}
    for entry in registry["entries"]:
        row = by_name.get(entry["file"].casefold())
        entry["definition_decoded"] = row is not None
        if row is not None:
            entry["source"] = row["source"]
            entry["title"] = row["title"]
        if not entry["effective"]:
            continue
        if row is None:
            missing.append(dict(native_id=entry["native_id"], file=entry["file"], line=entry["line"]))
        else:
            row["native_ids"].append(entry["native_id"])
            effective[entry["native_id"]] = row
    return effective, missing


def cross_references(quests, dialogues, registry, related):
    """Join explicit serialized identities; UINT_MAX is absent, zero is valid."""
    effective, missing_files = bind_registry(quests, registry)
    indexes = dict(related, quest=effective)
    totals, unresolved = Counter(), Counter()

    def add(row, kind, native_id, at, *, step=None):
        if native_id is None or native_id == NONE_ID:
            return
        index = indexes.get(kind)
        target = index.get(native_id) if index is not None else None
        status = "CATALOG_NOT_AVAILABLE" if index is None else "TARGET_MISSING" if target is None else "RESOLVED"
        if step is not None and target is not None and not 0 <= step < len(target["steps"]):
            status = "QUEST_STEP_OUT_OF_RANGE"
        ref = dict(kind=kind, native_id=native_id, at=at, status=status)
        if step is not None:
            ref["step"] = step
        if target is not None:
            ref["name"] = target.get("name", target.get("title", ""))
        row.setdefault("references", []).append(ref)
        totals[(kind, status)] += 1
        if status != "RESOLVED":
            unresolved[(kind, native_id, step, status)] += 1

    def item_refs(row, values, at):
        for i, item in enumerate(values):
            add(row, "item", item["native_id"], f"{at}[{i}]")

    for row in quests:
        row["references"] = []
        start = row["start"]
        if start:
            for kind in ("item", "skill", "map"):
                add(row, kind, start[kind + "_id"], "start." + kind)
        rewards = row["rewards"]
        item_refs(row, rewards["items"], "rewards.items")
        for i, native_id in enumerate(rewards["skill_ids"]):
            add(row, "skill", native_id, f"rewards.skill_ids[{i}]")
        add(row, "quest", rewards["quest_id"], "rewards.quest_id")
        for i, objective in enumerate(row["steps"]):
            at = f"steps[{i}]"
            for kind in ("kill", "talk", "guard"):
                add(row, "crow", objective[kind]["crow_id"], at + "." + kind)
            for kind in ("reach", "defend", "map_move"):
                if objective[kind]:
                    add(row, "map", objective[kind]["map_id"], at + "." + kind)
            item_refs(row, objective["gift_items"], at + ".gift_items")
            for j, native_id in enumerate(objective["reset_item_ids"]):
                add(row, "item", native_id, f"{at}.reset_item_ids[{j}]")
            for j, generated in enumerate(objective["generated_items"]["items"]):
                add(row, "item", generated["item_id"], f"{at}.generated_items[{j}]")
                for k, native_id in enumerate(generated["crow_ids"]):
                    add(row, "crow", native_id, f"{at}.generated_items[{j}].crow_ids[{k}]")
        progress = row["progress_events"]
        if progress and progress["enabled"]:
            for key in ("start_map", "end_map", "fail_map"):
                add(row, "map", progress[key]["map_id"], "progress_events." + key)

    def condition_refs(row, c, at):
        if c is None:
            return
        add(row, "quest", c["quest_id"], at + ".quest_id", step=c["quest_step"])
        for key in ("completed_quest_ids", "disallowed_quest_ids"):
            for i, native_id in enumerate(c[key]):
                add(row, "quest", native_id, f"{at}.{key}[{i}]")
        item_refs(row, c["items"], at + ".items")
        for key in ("learned_skills", "buffs"):
            for i, item in enumerate(c[key]):
                add(row, "skill", item["native_id"], f"{at}.{key}[{i}]")
        for i, native_id in enumerate(c["disallowed_skill_ids"]):
            add(row, "skill", native_id, f"{at}.disallowed_skill_ids[{i}]")

    dialogue_names = {}
    for row in dialogues:
        name = Path(row["source"]).name.casefold()
        if name in dialogue_names:
            raise PieceError("Ambiguous NPC dialogue filename " + name)
        dialogue_names[name] = row
        row.update(references=[], npc_ids=[])
        for page in row["pages"]:
            for i, case in enumerate(page["cases"]):
                at = f"page[{page['native_id']}].cases[{i}]"
                condition_refs(row, case["condition"], at + ".condition")
                for choice in case["talks"]:
                    choice_at = at + f".talk[{choice['native_id']}]"
                    condition_refs(row, choice["condition"], choice_at + ".condition")
                    # These arrays are only consumed by the matching action.
                    if choice["action"] == 3:
                        for j, native_id in enumerate(choice["quest_start_ids"]):
                            add(row, "quest", native_id, f"{choice_at}.quest_start_ids[{j}]")
                    elif choice["action"] == 4:
                        add(row, "quest", choice["action_param1"], choice_at + ".quest_step", step=choice["action_param2"])
                    if choice["action"] == 2 and choice["action_number"] == 5:
                        item_refs(row, choice["required_items"], choice_at + ".required_items")
                        item_refs(row, choice["result_items"], choice_at + ".result_items")
    missing_dialogues = []
    for crow in related.get("crow", {}).values():
        name = crow.get("action", {}).get("dialogue", "")
        if not name:
            continue
        row = dialogue_names.get(name.casefold())
        if row is None:
            missing_dialogues.append(dict(native_id=crow["native_id"], file=name))
        else:
            row["npc_ids"].append(crow["native_id"])
    return dict(registry_definitions_missing=missing_files,
                unregistered_quest_files=[row["source"] for row in quests if not row["native_ids"]],
                npc_dialogue_files_missing=missing_dialogues,
                reference_counts=[dict(kind=k, status=s, uses=n) for (k, s), n in sorted(totals.items())],
                unresolved_targets=[dict(kind=k, native_id=i, step=step, status=s, uses=n)
                                    for (k, i, step, s), n in sorted(unresolved.items(), key=lambda x: str(x[0]))])


def related_catalogs(folder):
    out, provenance = {}, []
    for kind, filename, field in (("crow", "crow_catalog.json", "entries"), ("item", "items.json", "items"),
                                 ("skill", "skills.json", "skills"), ("map", "world_catalog.json", "maps")):
        path = folder / filename
        if not path.is_file():
            continue
        if not safe_file(folder, path) or path.stat().st_size > 128 * 1024 * 1024:
            raise ValueError("Unsafe or oversized related catalog " + filename)
        raw = path.read_bytes()
        data = json.loads(raw)
        rows = data[field]
        out[kind] = {row["native_id"]: row for row in rows}
        if len(out[kind]) != len(rows):
            raise ValueError("Duplicate related native ID " + kind)
        provenance.append(dict(kind=kind, file=filename, sha256=hashlib.sha256(raw).hexdigest(), entries=len(rows)))
    return out, provenance


def _write(path, data):
    if path.is_symlink() or any(parent.is_symlink() for parent in path.parents):
        raise ValueError("Unsafe narrative output path " + str(path))
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    if temp.is_symlink():
        raise ValueError("Unsafe narrative output temporary path " + str(temp))
    temp.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    temp.replace(path)


def stage(root, output, do_fetch=False, related=None):
    root, output = root.resolve(), output.resolve()
    if output.is_relative_to(root) or root.is_relative_to(output):
        raise ValueError("Narrative output must be separate from original sources")
    paths = []
    for folder, suffixes in (("quest", (".qst", ".lst")), ("npctalk", (".ntk",))):
        for path in sorted((root / "data/glogic" / folder).iterdir()):
            if path.suffix.casefold() in suffixes:
                if not safe_file(root, path):
                    raise ValueError("Unsafe narrative source " + str(path))
                paths.append(path.relative_to(root))
    if not paths or len(paths) > 1500:
        raise ValueError("Narrative source count outside bounded 1..1500 budget")
    total = 0
    for path in paths:
        mark = pointer(root / path)
        total += mark["declared_size"] if mark else (root / path).stat().st_size
    if total > 32 * 1024 * 1024:
        raise ValueError("Narrative sources exceed 32 MiB budget")
    if do_fetch:
        for index in range(0, len(paths), 128):
            fetch(root, paths[index:index + 128])
    objects = Path(subprocess.check_output(["git", "rev-parse", "--git-common-dir"], text=True).strip()) / "lfs/objects"
    cipher, sources, blockers, quests, dialogues, registries = OriginalByteCrypt(), [], [], [], [], []
    for path in paths:
        raw = original(root, path, objects).read_bytes()
        provenance = dict(source=path.as_posix(), sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw))
        sources.append(provenance)
        decoder = decode_quest if path.suffix.casefold() == ".qst" else decode_dialogue if path.suffix.casefold() == ".ntk" else None
        try:
            row = decoder(raw, path.as_posix(), cipher=cipher) if decoder else decode_quest_registry(raw, path.as_posix())
        except PieceError as error:
            blockers.append(dict(**provenance, reason=str(error), status="UNSUPPORTED_OR_INVALID_SOURCE"))
            continue
        (quests if decoder is decode_quest else dialogues if decoder is decode_dialogue else registries).append(row)
    if len(registries) != 1 or Path(registries[0]["source"]).name.casefold() != "quest.lst":
        raise ValueError("Expected one decoded original quest.lst registry")
    registry = registries[0]
    related_rows, related_provenance = related_catalogs((related or output).resolve())
    gaps = cross_references(quests, dialogues, registry, related_rows)
    catalogs = {}
    for kind, rows in (("quest", quests), ("dialogue", dialogues)):
        entries = []
        for row in rows:
            # Byte-identical files can have different registry IDs or NPC
            # owners. Key derived records by source path, not content hash.
            path = Path("narrative") / (kind + "s") / (hashlib.sha256(row["source"].encode("utf-8")).hexdigest() + ".json")
            _write(output / path, row)
            entry = {key: row[key] for key in ("source", "source_sha256", "source_bytes", "version", "status")}
            entry["data"] = path.as_posix()
            if kind == "quest":
                entry.update(native_ids=row["native_ids"], title=row["title"], description=row["description"],
                             step_count=len(row["steps"]), area=row["area"], flags=row["flags"], start=row["start"])
            else:
                entry.update(npc_ids=row["npc_ids"], counts=row["counts"], features=row["features"],
                             entry_page_id=row["entry_page_id"], entry_page_present=row["entry_page_present"],
                             invalid_feature_flags=row["invalid_feature_flags"])
            entries.append(entry)
        catalog = dict(schema_version=1, entries=entries, native_simulation_implemented=False,
                       original_runtime_parity_verified=False, text_source="embedded serialized strings", encoding="cp1252",
                       text_encoding_verified=False)
        if kind == "quest":
            catalog["registry"] = registry
        _write(output / (kind + "_catalog.json"), catalog)
        catalogs[kind] = catalog
    report = dict(schema_version=1, status="NARRATIVE_DEFINITIONS_DECODED" if not blockers else "NARRATIVE_PARTIAL",
                  source_count=len(sources), source_bytes=sum(s["bytes"] for s in sources), sources=sources,
                  bytecrypt_source_sha256=cipher.source_sha256, related_catalogs=related_provenance,
                  quest_files=len(quests), quest_versions=dict(Counter(f"{q['version']:04x}" for q in quests)),
                  quest_steps=sum(len(q["steps"]) for q in quests),
                  step_versions=dict(Counter(f"{s['version']:04x}" for q in quests for s in q["steps"])),
                  registry_entries=len(registry["entries"]),
                  dialogue_files=len(dialogues), dialogue_pages=sum(d["counts"]["pages"] for d in dialogues),
                  dialogue_cases=sum(d["counts"]["cases"] for d in dialogues),
                  dialogue_choices=sum(d["counts"]["talks"] for d in dialogues),
                  invalid_feature_flags=[dict(source=d["source"], **f) for d in dialogues for f in d["invalid_feature_flags"]],
                  missing_page_references=[dict(source=d["source"], **ref) for d in dialogues for ref in d["missing_page_references"]],
                  missing_entry_page_files=[d["source"] for d in dialogues if not d["entry_page_present"]],
                  non_ascii_string_count=sum(len(row["non_ascii_strings"]) for row in quests + dialogues),
                  blockers=blockers, gaps=gaps, native_simulation_implemented=False, original_runtime_parity_verified=False)
    _write(output / "narrative_report.json", report)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", type=Path, default=Path("RanClient/RAN EP7"))
    parser.add_argument("--out", type=Path, default=Path("RanGodot/generated"))
    parser.add_argument("--related", type=Path, help="Optional folder with item/skill/crow/map catalogs")
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    report = stage(args.client, args.out, args.fetch, args.related)
    print(json.dumps({k: v for k, v in report.items() if k not in
                      ("sources", "gaps", "missing_page_references", "invalid_feature_flags")}, indent=2))
    return 1 if report["blockers"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
