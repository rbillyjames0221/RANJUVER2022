#!/usr/bin/env python3
"""Exhaustive Git-tree file/disposition registry for the RAN→Godot plan.

E1 static inventory only. Does not decode, convert, hydrate, execute, or certify data.
"""
from __future__ import annotations
import argparse
import collections
import csv
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "docs/godotport/generated"
BASELINE = {
    "RanClient": "4256cd35ca57e7b2ede789fca43659d1d3847b14",
    "RanSource": "0038b0e7b9381a767991bdd5c8160e18401e13df",
}

def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=ROOT)

def source_family(path: str) -> tuple[str, str, str]:
    mod = path.split("/")[1]
    if mod.startswith("Server"):
        return mod, "KEEP_AUTHORITY", "SERVER_ONLY"
    if mod == "GameClient":
        return mod, "RETIRE_AFTER_PARITY", "GODOT_CLIENT"
    if mod in {"Lib_Engine", "Lib_ClientUI"}:
        return mod, "SPLIT_CONVERTER_REPLACE_RUNTIME", "GODOT_AND_FORMAT_IR"
    if mod == "Lib_Client":
        return mod, "REVIEW_PER_FILE", "SERVER_OR_PORTABLE_CLIENT_MODEL"
    if mod == "Lib_Network":
        return mod, "KEEP_SERVER_ADAPT_CLIENT", "SERVER_PLUS_PROTOCOL"
    if mod == "GMTool":
        return mod, "REPLACE_AFTER_PARITY", "STUDIO_ADMIN"
    if mod.startswith("Editor") or mod == "EditGenItem":
        return mod, "REPLACE_AFTER_PARITY", "STUDIO_EDITOR"
    if mod in {"GameViewer", "GameEmulator"}:
        return mod, "REPLACE_AFTER_PARITY", "STUDIO_PREVIEW_TESTS"
    if mod in {"CryptionRCC", "FileCrypt"}:
        return mod, "REUSE_DECODER_CANDIDATE", "OFFLINE_CONVERTER"
    if mod in {"Tik", "BugTrap"}:
        return mod, "VENDOR_REVIEW", "REPLACE_OR_RETAIN_LEGACY"
    if mod in {"Lib_Helper", "Lib_ZLib"}:
        return mod, "PORTABILITY_AUDIT", "PORTABLE_CORE_CANDIDATE"
    return mod, "REVIEW_PER_FILE", "NOT_YET_ASSIGNED"

def client_family(path: str) -> tuple[str, str, str]:
    p = path.casefold()
    if p.startswith("ranclient/cfg/"):
        return "SERVER_CFG", "KEEP_SERVER_ONLY", "EXCLUDE_CLIENT"
    if p.startswith("ranclient/database/"):
        return "DATABASE", "KEEP_SERVER_PRIVATE", "EXCLUDE_CLIENT"
    root = "ranclient/ran ep7/"
    if not p.startswith(root):
        return "UNMAPPED_CLIENT_ROOT", "INVESTIGATE", "TBD"
    rel = p[len(root):]
    ext = pathlib.PurePosixPath(path).suffix.casefold()
    if rel.startswith("hackshield/"):
        return "LEGACY_ANTICHEAT", "RETIRE_AFTER_SECURITY_REVIEW", "EXCLUDE_CLIENT"
    mapping = [
        ("data/animation/", "ANIMATION", "DECODE_AND_CONVERT", "ANIMATION_IR_GLB"),
        ("data/effect/char/", "CHARACTER_VFX", "DECODE_AND_CONVERT", "GODOT_EFFECT_RES"),
        ("data/effect/", "VFX", "DECODE_AND_CONVERT", "GODOT_EFFECT_RES"),
        ("data/glogic/level/", "LEVEL", "DECODE_AND_CONVERT", "LEVEL_IR"),
        ("data/glogic/quest/", "QUEST", "DECODE_AND_CONVERT", "QUEST_IR"),
        ("data/glogic/npctalk/", "NPC_TALK", "DECODE_AND_CONVERT", "DIALOGUE_IR"),
        ("data/glogicserver/", "SERVER_GAME_DATA", "KEEP_SERVER_STUDIO_EDIT", "EXCLUDE_CLIENT_UNLESS_PROVEN"),
        ("data/glogic/", "GAME_DATA", "DECODE_AND_CONVERT", "TYPED_GAME_IR"),
        ("data/gui/", "GUI", "REBUILD_WITH_ID_MAP", "GODOT_CONTROL"),
        ("data/map/", "WORLD", "DECODE_AND_CONVERT", "WORLD_IR_GODOT_SCENES"),
        ("data/object/", "OBJECT_MESH", "DECODE_AND_CONVERT", "GLB"),
        ("data/piece/", "PIECE", "DECODE_AND_CONVERT", "PIECE_IR"),
        ("data/skeleton/", "SKELETON", "DECODE_AND_CONVERT", "GLB_SKELETON"),
        ("data/skin/", "SKIN", "DECODE_AND_CONVERT", "GLB_SKIN"),
        ("data/skinobject/", "SKINOBJECT", "DECODE_AND_CONVERT", "EQUIPMENT_IR"),
        ("data/textures/", "DATA_TEXTURE", "DECODE_AND_CONVERT", "GODOT_TEXTURE"),
        ("data/editor/", "EDITOR_ART", "KEEP_STUDIO_ONLY", "STUDIO_PREVIEW"),
        ("data/help/", "HELP", "REVIEW_AND_CONVERT", "HELP_IR"),
        ("textures/", "TEXTURE", "DECODE_AND_CONVERT", "GODOT_TEXTURE"),
        ("sounds/bgm/", "BGM", "DECODE_AND_CONVERT", "GODOT_AUDIO"),
        ("sounds/sfx/", "SFX", "DECODE_AND_CONVERT", "GODOT_AUDIO"),
    ]
    for prefix, family, action, target in mapping:
        if rel.startswith(prefix):
            return family, action, target
    if ext in {".dll", ".exe"}:
        return "LEGACY_WINDOWS_RUNTIME", "RETIRE_AFTER_PARITY", "EXCLUDE_CLIENT"
    if ext in {".ini", ".cfg", ".json", ".txt"}:
        return "RUNTIME_CONFIG", "REVIEW_AND_CONVERT", "TYPED_SETTINGS"
    if ext == ".bin":
        return "PATCH_OR_VERSION_METADATA", "REVERSE_ENGINEER", "VERSIONED_CONTENT_MANIFEST"
    return "UNMAPPED_RUNTIME_FILE", "INVESTIGATE", "TBD"

def pointer_info(repo_path: str) -> tuple[str, str, str]:
    try:
        p = ROOT / repo_path
        if not p.is_file() or p.stat().st_size > 512:
            return "NOT_PROVEN", "", ""
        with p.open("rb") as f:
            data = f.read(512)
        if not data.startswith(b"version https://git-lfs.github.com/spec/v1"):
            return "NOT_A_POINTER_IN_WORKTREE", "", ""
        oid = re.search(rb"oid sha256:([a-f0-9]{64})", data)
        size = re.search(rb"size (\d+)", data)
        return "POINTER_ONLY", oid.group(1).decode() if oid else "", size.group(1).decode() if size else ""
    except (OSError, ValueError):
        return "FILE_NOT_ACCESSIBLE", "", ""

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--expect-baseline", action="store_true")
    p.add_argument("--strict-formats", action="store_true")
    args = p.parse_args()
    trees = {k: git("rev-parse", "HEAD:" + k).decode().strip() for k in BASELINE}
    drift = {k: {"expected": BASELINE[k], "actual": trees[k]}
             for k in BASELINE if trees[k] != BASELINE[k]}
    if drift and args.expect_baseline:
        raise RuntimeError("Unexpected game-source tree: " + json.dumps(drift))
    raw = git("ls-tree", "-r", "-z", "-l", "HEAD", "--", "RanSource", "RanClient")
    entries = [x for x in raw.split(b"\0") if x]
    rows = []
    family_counts, action_counts, extension_counts = collections.Counter(), collections.Counter(), collections.Counter()
    casefold_paths = collections.defaultdict(list)
    blockers = []
    for item in entries:
        header, name = item.split(b"\t", 1)
        mode, kind, sha, size = header.decode("ascii").split(" ")
        if kind != "blob":
            continue
        path = name.decode("utf-8", "surrogateescape")
        root = "SOURCE" if path.startswith("RanSource/") else "CLIENT"
        family, action, target = source_family(path) if root == "SOURCE" else client_family(path)
        suffix = pathlib.PurePosixPath(path).suffix.lower() or "<none>"
        lfs_state, lfs_oid, lfs_size = pointer_info(path)
        row = {
            "path": path, "root": root, "family": family, "extension": suffix,
            "disposition": action, "proposed_equivalent": target,
            "git_blob_sha": sha, "git_blob_bytes": size,
            "lfs_worktree_state": lfs_state, "lfs_sha256": lfs_oid,
            "lfs_declared_bytes": lfs_size,
            "evidence": "E1_GIT_PATH_ONLY", "format_proven": "NO", "runtime_parity_proven": "NO",
            "blocker": "UNKNOWN_FORMAT_OR_OWNER" if family.startswith("UNMAPPED") else "AWAIT_SOURCE_AND_FIXTURE",
        }
        rows.append(row)
        family_counts[family] += 1
        action_counts[action] += 1
        extension_counts[suffix] += 1
        casefold_paths[path.casefold()].append(path)
        if family.startswith("UNMAPPED"):
            blockers.append(row)
    if not rows:
        raise RuntimeError("No tracked game files. Checkout full repository before running.")
    src_count = sum(r["root"] == "SOURCE" for r in rows)
    client_count = len(rows) - src_count
    if not drift and (src_count, client_count) != (3401, 55950):
        raise RuntimeError(f"Baseline count mismatch: {src_count} source; {client_count} client")
    output = OUT / "manifest"
    output.mkdir(parents=True, exist_ok=True)
    for old in output.glob("*.csv"):
        old.unlink()
    fields = list(rows[0])
    groups = collections.defaultdict(list)
    for row in sorted(rows, key=lambda x: x["path"]):
        groups[("source__" if row["root"] == "SOURCE" else "client__") + row["family"]].append(row)
    shards = []
    for family, records in sorted(groups.items()):
        for n in range(0, len(records), 4000):
            filename = f"{family.lower()}__{n//4000+1:03}.csv"
            with (output / filename).open("w", newline="", encoding="utf-8", errors="surrogateescape") as f:
                writer = csv.DictWriter(f, fieldnames=fields)
                writer.writeheader()
                writer.writerows(records[n:n+4000])
            shards.append({"file": filename, "count": min(4000, len(records)-n)})
    collisions = {k: v for k, v in casefold_paths.items() if len(v) > 1}
    summary = {
        "source_tree": trees["RanSource"], "client_tree": trees["RanClient"],
        "baseline_mismatch": drift, "source_files": src_count, "client_files": client_count, "total": len(rows),
        "families": dict(sorted(family_counts.items())), "actions": dict(sorted(action_counts.items())),
        "extensions": dict(sorted(extension_counts.items())),
        "unclassified_count": len(blockers), "unclassified_paths": [x["path"] for x in blockers],
        "casefold_collision_count": len(collisions), "casefold_collisions": list(collisions.values()),
        "shards": shards, "assurance": "Only E1 inventory established; format and runtime parity NOT proven"
    }
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "PORT_COVERAGE.json").open("w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
        f.write("\n")
    lines = ["# Generated Godot-port per-file registry", "",
             "**Static Git-tree classifications ONLY, not decoded/ported.**", "",
             f"Source: {src_count}; client: {client_count}; total: {len(rows)}.",
             f"Unclassified files: {len(blockers)}; casefold collisions: {len(collisions)}.", "",
             "See [PORT_COVERAGE.json](../PORT_COVERAGE.json) for all totals, unknowns, and collision groups.", "",
             "Every tracked game file appears exactly once, including server-only and retired candidates.", "",
             "| File | Rows |", "|---|---:|"]
    lines += [f"| [{s['file']}]({s['file']}) | {s['count']} |" for s in shards]
    (output / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"total": len(rows), "source": src_count, "client": client_count,
                      "shards": len(shards), "unclassified": len(blockers),
                      "casefold_collisions": len(collisions), "baseline_match": not drift}, indent=2))
    return 2 if args.strict_formats and blockers else 0

if __name__ == "__main__":
    sys.exit(main())
