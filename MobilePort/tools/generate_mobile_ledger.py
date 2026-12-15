#!/usr/bin/env python3
"""Reconcile every original game file with its *proposed* Android/iOS disposition.

E1 static metadata only. No asset decoding, LFS hydration, device testing,
protocol parity or 100% conversion is implied. Standard-library only.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE_MANIFEST = ROOT / "docs/godotport/generated/manifest"
DEFAULT_OUT = ROOT / "MobilePort/generated/mobile_dispositions.csv"
BASELINE_COUNT = 59_351

COLUMNS = [
    "path", "root", "family", "extension", "original_disposition",
    "mobile_disposition", "proposed_equivalent", "android_status", "ios_status",
    "source_evidence", "mobile_evidence", "git_blob_sha", "lfs_sha256",
    "lfs_worktree_state", "format_proven", "runtime_parity_proven", "blocker",
]


def classify(row: dict[str, str]) -> str:
    root, family = row.get("root", ""), row.get("family", "")
    if root == "CLIENT":
        if family in {"DATABASE", "SERVER_CFG", "SERVER_GAME_DATA"}:
            return "SERVER_ONLY_NOT_SHIPPED"
        if family in {"LEGACY_ANTICHEAT", "LEGACY_WINDOWS_RUNTIME"}:
            return "RETIRED_NOT_SHIPPED"
        if family in {"EDITOR_ART"}:
            return "STUDIO_ONLY"
        if family in {"PATCH_OR_VERSION_METADATA"}:
            return "REPLACE_WITH_SIGNED_MANIFEST"
        if family in {"HELP", "RUNTIME_CONFIG"}:
            return "REVIEW_MOBILE_SAFE_SUBSET"
        return "MOBILE_CONVERSION_REQUIRED"
    if root == "SOURCE":
        if family.startswith("Server") or family in {"ServerLogin", "ServerAgent",
                                                        "ServerField", "ServerSession"}:
            return "SERVER_ONLY_NOT_SHIPPED"
        if family.startswith("Editor") or family in {
            "EditGenItem", "GMTool", "GameViewer", "GameEmulator"
        }:
            return "STUDIO_ONLY_REIMPLEMENT"
        if family in {"FileCrypt", "CryptionRCC"}:
            return "ISOLATED_CONVERTER_ONLY"
        if family in {"Tik", "BugTrap", "res"}:
            return "VENDOR_OR_LEGACY_REVIEW"
        if family in {"GameClient", "RanOnline.sln"}:
            return "REPLACE_WINDOWS_CLIENT"
        return "SPLIT_AND_PORTABILITY_AUDIT"
    return "UNKNOWN_BLOCKED"


def iter_manifest_rows(directory: Path):
    shards = sorted(directory.glob("client__*.csv")) + sorted(
        directory.glob("source__*.csv"))
    if not shards:
        raise ValueError("Missing original inventory shards: " + str(directory))
    seen: set[str] = set()
    for shard in shards:
        with shard.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if not reader.fieldnames or "path" not in reader.fieldnames:
                raise ValueError("Missing path column: " + str(shard))
            for source in reader:
                path = source.get("path", "").strip()
                if not path:
                    raise ValueError("Blank path in " + str(shard))
                if path in seen:
                    raise ValueError("Duplicate original path across shards: " + path)
                seen.add(path)
                yield source


def new_mobile_row(source: dict[str, str]) -> dict[str, str]:
    status = classify(source)
    root = source.get("root", "")
    original_blocker = source.get("blocker", "").strip()
    blocker = original_blocker or "AWAIT_SOURCE_AND_FIXTURE"
    return {
        "path": source.get("path", ""),
        "root": root,
        "family": source.get("family", ""),
        "extension": source.get("extension", ""),
        "original_disposition": source.get("disposition", ""),
        "mobile_disposition": status,
        "proposed_equivalent": source.get("proposed_equivalent", ""),
        "android_status": "UNVERIFIED",
        "ios_status": "UNVERIFIED",
        "source_evidence": source.get("evidence", "E1_GIT_PATH_ONLY"),
        "mobile_evidence": "E1_STATIC_CLASSIFICATION",
        "git_blob_sha": source.get("git_blob_sha", ""),
        "lfs_sha256": source.get("lfs_sha256", ""),
        "lfs_worktree_state": source.get("lfs_worktree_state", ""),
        "format_proven": source.get("format_proven", "NO"),
        "runtime_parity_proven": source.get("runtime_parity_proven", "NO"),
        "blocker": blocker,
    }


def collect(directory: Path, expected: int, allow_count_drift: bool):
    rows: list[dict[str, str]] = []
    original_counts: Counter[str] = Counter()
    outcomes: Counter[str] = Counter()
    for source in iter_manifest_rows(directory):
        row = new_mobile_row(source)
        rows.append(row)
        original_counts[row["root"]] += 1
        outcomes[row["mobile_disposition"]] += 1
    if len(rows) != expected and not allow_count_drift:
        raise ValueError(
            "Baseline count drift: expected " + str(expected) +
            " source+client original paths; got " + str(len(rows)) +
            ". Reconcile Git trees before accepting a different count.")
    rows.sort(key=lambda item: item["path"])
    return rows, {
        "schema_version": 1,
        "disclaimer": "Static E1 source inventory; every mobile compatibility test is unverified.",
        "original_total_paths": len(rows),
        "original_root_counts": dict(sorted(original_counts.items())),
        "proposed_disposition_counts": dict(sorted(outcomes.items())),
        "android_verified_paths": 0,
        "ios_verified_paths": 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, default=SOURCE_MANIFEST)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--expect", type=int, default=BASELINE_COUNT)
    parser.add_argument("--allow-count-drift", action="store_true",
                        help="use only after checking a changed git tree")
    parser.add_argument("--validate-only", action="store_true",
                        help="read/count/classify but do not write files")
    args = parser.parse_args()
    rows, summary = collect(args.inventory, args.expect, args.allow_count_drift)
    if not args.validate_only:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=COLUMNS)
            writer.writeheader()
            writer.writerows(rows)
        summary_path = args.out.with_suffix(".summary.json")
        summary_path.write_text(
            json.dumps(summary, indent=2, sort_keys=True) + "\n",
            encoding="utf-8")
        print("Written:", args.out)
        print("Summary:", summary_path)
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
