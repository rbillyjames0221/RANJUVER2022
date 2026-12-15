"""Deterministic, bounded Git LFS hydration plans for the entire RanClient corpus.

The main game archives are 49k+ LFS pointers, roughly 6.76 GB in total
(source+client baseline). Planning is read-only, and hydration never silently
pulls the entire archive or overwrites generated Godot content. Each selected
object is SHA256/size verified against its ORIGINAL LFS OID, independently of
the proprietary decoder's verification. Use --hydrate-batch explicitly.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import pathlib
import subprocess
import sys
from typing import Any

from RanPort.Converters.pipeline import (
    EXCLUDED, TOOL, classify, digest, list_files, pointer,
)

SCHEMA_VERSION = 1
DEFAULT_MAX_BYTES = 64 * 1024 * 1024
DEFAULT_MAX_FILES = 150


class BatchError(ValueError):
    pass


def make_plan(client_root: pathlib.Path, *,
              max_batch_bytes: int = DEFAULT_MAX_BYTES,
              max_batch_files: int = DEFAULT_MAX_FILES,
              families: set[str] | None = None) -> dict[str, Any]:
    if max_batch_bytes <= 0 or max_batch_files <= 0:
        raise BatchError("Positive max_batch_bytes and max_batch_files required")
    if not client_root.is_dir():
        raise BatchError("Original RanClient directory missing")
    selected_families = {x.upper() for x in families} if families else None
    rows: list[dict[str, Any]] = []
    batch_list: list[dict[str, Any]] = []
    pending: list[dict[str, Any]] = []
    pending_bytes = 0
    totals: Counter[str] = Counter()
    case_seen: dict[str, str] = {}

    def commit_batch() -> None:
        nonlocal pending, pending_bytes
        if not pending:
            return
        batch_index = len(batch_list)
        batch_list.append({
            "index": batch_index, "file_count": len(pending),
            "declared_original_bytes": pending_bytes,
            "files": pending,
        })
        for entry in pending:
            rows[entry["row_index"]]["batch_index"] = batch_index
        pending, pending_bytes = [], 0

    for source, relative in list_files(client_root):
        rel = relative.as_posix()
        case = rel.casefold()
        if case in case_seen:
            raise BatchError("Original client file case-fold collision: " +
                             case_seen[case] + " vs " + rel)
        case_seen[case] = rel
        family = classify(relative)
        mark = pointer(source)
        row: dict[str, Any] = {
            "relative_path": rel, "family": family,
            "source_path": "RanClient/" + rel,
            "source_worktree_bytes": source.stat().st_size,
        }
        if family in EXCLUDED or family in TOOL:
            row["state"] = "EXCLUDED_NOT_PLAYER_ASSET"
        elif selected_families and family.upper() not in selected_families:
            row["state"] = "NOT_SELECTED_FAMILY"
        elif mark is None:
            row["state"] = "PRESENT_SOURCE_BYTES_UNVERIFIED"
        elif not mark.get("oid") or not mark.get("declared_size"):
            row["state"] = "BLOCKED_MALFORMED_LFS_POINTER"
        else:
            size = mark["declared_size"]
            row.update(lfs_sha256=mark["oid"], lfs_bytes=size)
            if size > max_batch_bytes:
                row["state"] = "BLOCKED_SINGLE_OBJECT_EXCEEDS_BATCH_LIMIT"
            else:
                row["state"] = "PLANNED_FOR_LFS_HYDRATION"
                if pending and (len(pending) >= max_batch_files or
                                pending_bytes + size > max_batch_bytes):
                    commit_batch()
                pending.append({
                    "row_index": len(rows),
                    "source_path": "RanClient/" + rel,
                    "relative_path": rel,
                    "sha256": mark["oid"],
                    "bytes": size,
                })
                pending_bytes += size
        totals[row["state"]] += 1
        rows.append(row)
    commit_batch()
    selected = sum(x["file_count"] for x in batch_list)
    if selected != totals["PLANNED_FOR_LFS_HYDRATION"]:
        raise BatchError("Lost pointer rows while allocating hydration batches")
    return {
        "schema_version": SCHEMA_VERSION,
        "client_root": str(client_root),
        "source_scope": "RanClient/**",
        "full_client_total_files": len(rows),
        "family_filter": sorted(selected_families) if selected_families else "ALL_ALLOWED_PLAYER_ASSETS",
        "max_batch_bytes": max_batch_bytes, "max_batch_files": max_batch_files,
        "batch_count": len(batch_list),
        "planned_lfs_objects": selected,
        "planned_original_bytes": sum(x["declared_original_bytes"] for x in batch_list),
        "state_counts": dict(sorted(totals.items())),
        "batches": batch_list, "source_records": rows,
        "no_proprietary_format_parity_claim": True,
        "warning": "This is a download plan, NOT a claim that planned assets have been hydrated or converted",
    }


def validate_batch(client_root: pathlib.Path, batch: dict[str, Any]) -> dict[str, Any]:
    failures: list[dict[str, str]] = []
    passed = 0
    bytes_checked = 0
    for item in batch["files"]:
        rel = pathlib.PurePosixPath(item["relative_path"])
        if rel.is_absolute() or ".." in rel.parts:
            failures.append({"path": item["relative_path"], "reason": "UNSAFE_PATH"})
            continue
        source = client_root.joinpath(*rel.parts)
        if not source.is_file() or source.is_symlink():
            failures.append({"path": item["relative_path"], "reason": "MISSING_SOURCE"})
            continue
        if pointer(source) is not None:
            failures.append({"path": item["relative_path"], "reason": "LFS_NOT_HYDRATED"})
            continue
        if source.stat().st_size != item["bytes"] or digest(source) != item["sha256"]:
            failures.append({"path": item["relative_path"], "reason": "LFS_HASH_OR_SIZE_MISMATCH"})
            continue
        passed += 1
        bytes_checked += item["bytes"]
    return {"batch_index": batch["index"], "expected": batch["file_count"],
            "verified": passed, "source_bytes_verified": bytes_checked,
            "failures": failures, "ok": not failures and passed == batch["file_count"],
            "original_client_parity_verified": False}


def _read_plan(path: pathlib.Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if (data.get("schema_version") != SCHEMA_VERSION or
        data.get("source_scope") != "RanClient/**" or
        not isinstance(data.get("batches"), list)):
        raise BatchError("Unsupported or malformed original-client hydration plan")
    return data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client-root", type=pathlib.Path, default=pathlib.Path("RanClient"))
    parser.add_argument("--out", type=pathlib.Path, default=pathlib.Path("RanPort/output/lfs-batches.json"))
    parser.add_argument("--max-batch-bytes", type=int, default=DEFAULT_MAX_BYTES)
    parser.add_argument("--max-batch-files", type=int, default=DEFAULT_MAX_FILES)
    parser.add_argument("--family", action="append", default=[])
    parser.add_argument("--batch-index", type=int, default=None)
    parser.add_argument("--verify-batch", action="store_true")
    parser.add_argument("--hydrate-batch", action="store_true",
                        help="Explicitly git lfs pull bounded original objects for selected index")
    parser.add_argument("--from-plan", type=pathlib.Path)
    args = parser.parse_args(argv)
    if (args.verify_batch or args.hydrate_batch) and args.batch_index is None:
        parser.error("Batch verification/hydration requires --batch-index")
    try:
        data = (_read_plan(args.from_plan) if args.from_plan else
                make_plan(args.client_root, max_batch_bytes=args.max_batch_bytes,
                          max_batch_files=args.max_batch_files,
                          families=set(args.family) or None))
        if args.batch_index is not None:
            if not 0 <= args.batch_index < len(data["batches"]):
                raise BatchError("Batch index out of range")
        if not args.from_plan:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(
                json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({k: data[k] for k in (
            "full_client_total_files", "state_counts", "planned_lfs_objects",
            "planned_original_bytes", "batch_count")}, indent=2))
        if args.hydrate_batch:
            batch = data["batches"][args.batch_index]
            if batch["declared_original_bytes"] > data["max_batch_bytes"] or (
                    batch["file_count"] > data["max_batch_files"]):
                raise BatchError("Hydration batch exceeds its immutable plan budget")
            include = ",".join(x["source_path"] for x in batch["files"])
            # Never shell interpolate source names; restrict to the checked-out
            # original paths and a bounded selection, not arbitrary globs.
            result = subprocess.run(
                ["git", "lfs", "pull", "--include=" + include, "--exclude="],
                check=False, timeout=1800,
            )
            if result.returncode:
                raise BatchError("git lfs pull rejected selected asset batch")
        if args.verify_batch or args.hydrate_batch:
            report = validate_batch(args.client_root, data["batches"][args.batch_index])
            print(json.dumps(report, ensure_ascii=False, indent=2))
            return 0 if report["ok"] else 3
        return 0
    except (BatchError, OSError, ValueError, subprocess.TimeoutExpired) as exc:
        print("RAN_LFS_PLAN_BLOCKED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
