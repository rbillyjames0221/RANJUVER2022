#!/usr/bin/env python3
"""Machine-assist inventory of old RAN Editor/GMTool command IDs and handlers.

This scanner does not prove wiring or implement old editor dialogs. It emits
source-linked *candidates* for review and tests in RAN Studio. All existing
menus, dialogs, .rc tokens and C++ action maps must be reviewed manually.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "RanSource"
OUT = ROOT / "MobilePort/generated/editor_actions.csv"
MODULE_NAMES = (
    "EditGenItem", "EditorActivity", "EditorItem", "EditorItemMix", "EditorLevel",
    "EditorMapsList", "EditorMobNpc", "EditorNpcAction", "EditorQuest",
    "EditorSkill", "EditorSkinChar", "EditorSkinPiece", "EditorTaxi",
    "EditorText", "GMTool", "GameViewer", "GameEmulator", "CryptionRCC", "FileCrypt",
)
EXTRA_MODULE = SOURCE / "Lib_Engine" / "DxEffect"
ID = re.compile(r"\b(?:IDC|IDD|IDM|IDR|IDS|ID)_[A-Z0-9_]+\b")
DEFINE = re.compile(r"^\s*#\s*define\s+((?:IDC|IDD|IDM|IDR|IDS|ID)_[A-Z0-9_]+)\s+([^\s/]+)")
# These macro patterns are *potential handlers*; not validated actual call edges.
MACRO = re.compile(
    r"\b(ON_[A-Z0-9_]+)\s*\(\s*((?:IDC|IDD|IDM|IDR|IDS|ID)_[A-Z0-9_]+)"
    r"\s*,\s*([^\)\r\n]+)\)", re.MULTILINE
)
CASE = re.compile(r"\bcase\s+((?:IDC|IDD|IDM|IDR|IDS|ID)_[A-Z0-9_]+)\s*:")
HEADERS = ("resource.h",)
FIELDS = [
    "original_project", "legacy_action_id", "numeric_define", "referenced_by_rc",
    "resource_definitions", "source_handler_candidates", "equivalent_studio_tool",
    "android_mobile_editor", "ios_mobile_editor", "verified_behavior",
    "writeback_verified", "review_status", "blocker",
]


def decode(path: Path) -> str:
    return path.read_bytes().decode("utf-8-sig", errors="replace")


def display_path(path: Path) -> str:
    """Display repository-relative source paths; support isolated test fixtures."""
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def module_sources(module: Path):
    definitions: dict[str, list[str]] = defaultdict(list)
    values: dict[str, str] = {}
    in_resource: set[str] = set()
    handlers: dict[str, set[str]] = defaultdict(set)
    for header in sorted(module.rglob("*.h")):
        if header.name.lower() not in HEADERS:
            continue
        content = decode(header)
        for line_no, line in enumerate(content.splitlines(), 1):
            match = DEFINE.search(line)
            if match:
                key, value = match.groups()
                values[key] = value
                definitions[key].append(display_path(header) + ":" + str(line_no))
    for resource in sorted(module.rglob("*.rc")):
        for key in ID.findall(decode(resource)):
            in_resource.add(key)
    for code in sorted(module.rglob("*.cpp")):
        text = decode(code)
        for match in MACRO.finditer(text):
            macro, key, handler = match.groups()
            line_no = text.count("\n", 0, match.start()) + 1
            handlers[key].add(
                display_path(code) + ":" + str(line_no) + " "
                + macro + "(" + handler.strip() + ")")
        for match in CASE.finditer(text):
            key = match.group(1)
            line_no = text.count("\n", 0, match.start()) + 1
            handlers[key].add(
                display_path(code) + ":" + str(line_no) + " switch-case")
    return definitions, values, in_resource, handlers


def module_tool(name: str) -> str:
    names = {
        "EditorItem": "Items and Equipment", "EditGenItem": "Generation/Drop",
        "EditorItemMix": "Craft/Item Mix", "EditorSkill": "Skill/Combat",
        "EditorMobNpc": "Mob and NPC", "EditorNpcAction": "NPC Dialog/Actions",
        "EditorQuest": "Quest", "EditorActivity": "Activity and Events",
        "EditorLevel": "World/Level", "EditorMapsList": "World Atlas",
        "EditorSkinChar": "Character/Animation", "EditorSkinPiece": "Equipment/Piece",
        "EditorTaxi": "Taxi/Travel", "EditorText": "TextEdit/Localization",
        "GMTool": "RBAC Admin (requires security signoff)",
        "GameViewer": "Asset Preview", "GameEmulator": "Test Simulator",
        "CryptionRCC": "Archive Inspector", "FileCrypt": "File Format Inspector",
        "DxEffect": "Effects + CharEffect + Material + World VFX",
    }
    return names.get(name, "UNKNOWN")


def scan(source: Path) -> tuple[list[dict[str, str]], dict]:
    modules: list[tuple[str, Path]] = [(n, source / n) for n in MODULE_NAMES]
    modules.append(("DxEffect", source / "Lib_Engine" / "DxEffect"))
    rows: list[dict[str, str]] = []
    missing: list[str] = []
    counts: Counter[str] = Counter()
    for name, module in modules:
        if not module.exists():
            missing.append(str(module))
            continue
        definitions, values, in_resource, handlers = module_sources(module)
        ids = sorted(set(definitions) | in_resource | set(handlers))
        counts[name] = len(ids)
        for ident in ids:
            rows.append({
                "original_project": name,
                "legacy_action_id": ident,
                "numeric_define": values.get(ident, ""),
                "referenced_by_rc": "YES" if ident in in_resource else "NO",
                "resource_definitions": "; ".join(definitions.get(ident, [])),
                "source_handler_candidates": "; ".join(sorted(handlers.get(ident, []))),
                "equivalent_studio_tool": module_tool(name),
                "android_mobile_editor": "PWA_PROPOSED_NOT_IMPLEMENTED",
                "ios_mobile_editor": "PWA_PROPOSED_NOT_IMPLEMENTED",
                "verified_behavior": "NO",
                "writeback_verified": "NO",
                "review_status": "E1_E2_CANDIDATE_NOT_VERIFIED",
                "blocker": "MANUAL_MENU_TO_HANDLER_AND_FORMAT_PARITY_REQUIRED",
            })
    rows.sort(key=lambda x: (x["original_project"], x["legacy_action_id"]))
    return rows, {
        "schema_version": 1,
        "disclaimer": "Resource-token candidates, NOT a full editor-action test or proof.",
        "total_candidate_ids": len(rows),
        "candidate_ids_by_project": dict(sorted(counts.items())),
        "missing_module_paths": missing,
        "verified_editor_commands": 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    rows, summary = scan(args.source)
    if summary["missing_module_paths"]:
        raise ValueError("Missing source editor modules: " +
                         ", ".join(summary["missing_module_paths"]))
    if not args.validate_only:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        args.out.with_suffix(".summary.json").write_text(
            json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print("Written:", args.out)
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
