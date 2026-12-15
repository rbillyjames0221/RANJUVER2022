"""CLI for RanClient stage-one audit and asset staging.

Examples:
 python -m RanPort.cli scan --client-root RanClient --out /tmp/ran-audit.json --expected-files 55950
 python -m RanPort.cli convert --client-root RanClient --out RanGodot/generated
 python -m RanPort.cli verify --out RanGodot/generated
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

from RanPort.Converters.pipeline import convert, inventory, verify_catalog
from RanPort.Converters.ui import write_registry
from RanPort.Converters.localization import write_text_registry


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    scan = sub.add_parser("scan", help="Account for every file without converting")
    scan.add_argument("--client-root", type=pathlib.Path, default=pathlib.Path("RanClient"))
    scan.add_argument("--out", type=pathlib.Path, default=pathlib.Path("RanPort/output/scan.json"))
    scan.add_argument("--hash", action="store_true", help="Hash all hydrated bytes (expensive)")
    scan.add_argument("--expected-files", type=int, default=0)
    imp = sub.add_parser("convert", help="Stage safe assets and conservatively report all blockers")
    imp.add_argument("--client-root", type=pathlib.Path, default=pathlib.Path("RanClient"))
    imp.add_argument("--out", type=pathlib.Path, default=pathlib.Path("RanGodot/generated"))
    imp.add_argument("--locale", default="Common")
    imp.add_argument("--allow-dds", action="store_true", help="Experimental ImageMagick DDS to PNG")
    imp.add_argument("--allow-x", action="store_true", help="Experimental Assimp .x to glTF/GLB")
    imp.add_argument("--allow-rig-ir", action="store_true", help="Native X skeleton rest hierarchy JSON, still unverified")
    imp.add_argument("--allow-animation-cfg", action="store_true", help="Original animated CFG metadata IR only")
    imp.add_argument("--allow-animation-bin", action="store_true", help="Hydrated original BIN animated track-key IR")
    imp.add_argument("--allow-world-metadata", action="store_true", help="Original WLD header and MMP minimap metadata IR only")
    imp.add_argument("--max-conversions", type=int, default=0)
    imp.add_argument("--lfs-batch-plan", type=pathlib.Path, help="Use previously generated full_asset_batches JSON")
    imp.add_argument("--lfs-batch-index", type=int, help="Zero-based bounded LFS batch to convert")
    ui = sub.add_parser("ui", help="Convert 36 original UI XML layouts (41 XML incl 5 text files)")
    ui.add_argument("--source", type=pathlib.Path, default=pathlib.Path("RanClient/RAN EP7/data/gui"))
    ui.add_argument("--out", type=pathlib.Path, default=pathlib.Path("RanGodot/generated/ui_registry.json"))
    ui.add_argument("--locale", default="Common")
    ui.add_argument("--expected-controls", type=int, default=0)
    t = sub.add_parser("text", help="Convert five original localization resources")
    t.add_argument("--source", type=pathlib.Path, default=pathlib.Path("RanClient/RAN EP7/data/gui"))
    t.add_argument("--out", type=pathlib.Path, default=pathlib.Path("RanGodot/generated/text_registry.json"))
    t.add_argument("--locale", default="Common")
    t.add_argument("--expected-records", type=int, default=0)
    check = sub.add_parser("verify", help="Re-hash produced artifacts against the catalog")
    check.add_argument("--out", type=pathlib.Path, default=pathlib.Path("RanGodot/generated"))
    args = p.parse_args(argv)
    if args.command == "scan":
        result = inventory(args.client_root, hash_real_bytes=args.hash)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(json.dumps({k: v for k, v in result.items() if k not in {"files", "family_counts"}}, indent=2))
        if args.expected_files and result["total_files"] != args.expected_files:
            print("BASELINE DIFFERENCE: expected %d, got %d" %
                  (args.expected_files, result["total_files"]), file=sys.stderr)
            return 2
        return 0 if not result["casefold_collisions"] else 3
    if args.command == "ui":
        result = write_registry(args.source, args.out, args.locale)
        print(json.dumps({k: result[k] for k in ("status", "layout_count", "control_count", "unique_control_ids", "blockers")}, indent=2))
        if args.expected_controls and result["control_count"] != args.expected_controls:
            print("UI COUNT DIFFERENCE: expected %d got %d" %
                  (args.expected_controls, result["control_count"]), file=sys.stderr)
            return 3
        return 0 if not result["blockers"] else 2
    if args.command == "text":
        result = write_text_registry(args.source, args.out, args.locale)
        summary = {key: result[key] for key in
                   ("status", "source_count", "record_count", "unique_ids", "blockers")}
        print(json.dumps(summary, indent=2))
        if args.expected_records and result["record_count"] != args.expected_records:
            print("TEXT COUNT DIFFERENCE: expected %d got %d" %
                  (args.expected_records, result["record_count"]), file=sys.stderr)
            return 3
        return 0 if not result["blockers"] else 2
    if args.command == "convert":
        selected_paths = None
        if (args.lfs_batch_plan is None) != (args.lfs_batch_index is None):
            p.error("--lfs-batch-plan and --lfs-batch-index must be provided together")
        if args.lfs_batch_plan is not None:
            plan = json.loads(args.lfs_batch_plan.read_text(encoding="utf-8"))
            batches = plan.get("batches", [])
            if (plan.get("schema_version") != 1 or
                plan.get("source_scope") != "RanClient/**" or
                not isinstance(batches, list) or
                args.lfs_batch_index < 0 or args.lfs_batch_index >= len(batches)):
                p.error("Malformed/unsupported LFS batch plan or batch index")
            selected_paths = set()
            for row in batches[args.lfs_batch_index]["files"]:
                source = str(row.get("source_path", ""))
                source_rel = pathlib.PurePosixPath(source)
                if (not source.startswith("RanClient/RAN EP7/") or
                    source_rel.is_absolute() or ".." in source_rel.parts or
                    source in selected_paths):
                    p.error("Unsafe or duplicate input path in batch plan")
                selected_paths.add(source)
            if len(selected_paths) != batches[args.lfs_batch_index].get("file_count"):
                p.error("LFS batch count does not match planned paths")
        result = convert(args.client_root, args.out, locale=args.locale, allow_dds=args.allow_dds,
                         allow_x=args.allow_x, allow_rig_ir=args.allow_rig_ir,
                         allow_animation_cfg=args.allow_animation_cfg,
                         allow_animation_bin=args.allow_animation_bin,
                         allow_world_metadata=args.allow_world_metadata,
                         selected_paths=selected_paths,
                         max_conversions=args.max_conversions)
        report = {k: v for k, v in result.items()
                  if k not in {"assets", "rigs", "animation_configs",
                               "animation_curves", "world_metadata"}}
        report["artifact_counts"] = {key: len(result.get(key, [])) for key in (
            "assets", "rigs", "animation_configs", "animation_curves", "world_metadata")}
        print(json.dumps(report, indent=2))
        return 0  # Blockers are reported, not hidden. Use release gates to reject shipping.
    if args.command == "verify":
        result = verify_catalog(args.out)
        print(json.dumps(result, indent=2))
        return 0 if result["ok"] else 3
    return 2


if __name__ == "__main__":
    sys.exit(main())
