"""Complete per-file *accounting* plus a conservative offline asset staging pipeline.

Every file is visited (including pointers, backups, server-only data and unknowns).
No unknown proprietary bytes are relabelled as Godot-ready. Original data is
read-only. A staged import is NEVER proof of game/asset semantic parity.

Repo-specific mapping: docs/godotport/02_RANCLIENT_CONVERSION_MATRIX.md.
"""
from __future__ import annotations

import collections
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import time
from typing import Any, Iterator

from RanPort.Converters.ui import write_registry
from RanPort.Converters.localization import write_text_registry
from RanPort.Converters.formats import HeaderError, inspect_header
from RanPort.Converters.gltf_audit import inspect_glb, GLBError
from RanPort.Converters.dependencies import image_index, stage_image_dependencies
from RanPort.Converters.x_skeleton import convert_file as convert_skeleton_frames
from RanPort.Converters.animation_cfg import convert_file as convert_animation_config
from RanPort.Converters.animation_bin import convert_file as convert_animation_tracks
from RanPort.Converters.world_metadata import convert_file as convert_map_metadata

VERSION = "0.1.0"
LFS_MAGIC = b"version https://git-lfs.github.com/spec/v1"
LFS_OID = re.compile(rb"oid sha256:([0-9a-f]{64})")
LFS_SIZE = re.compile(rb"size ([0-9]+)")
IMAGES = {".png", ".jpg", ".jpeg", ".bmp", ".tga"}
AUDIO = {".wav", ".ogg"}
STAGED = IMAGES | AUDIO
FAMILIES = (
    ("data/animation/", "ANIMATION"), ("data/effect/char/", "CHARACTER_VFX"),
    ("data/effect/", "VFX"), ("data/glogicserver/", "SERVER_GAME_DATA"),
    ("data/glogic/level/", "LEVEL"), ("data/glogic/quest/", "QUEST"),
    ("data/glogic/npctalk/", "NPC_TALK"), ("data/glogic/", "GAME_DATA"),
    ("data/gui/", "GUI"), ("data/map/", "WORLD"), ("data/object/", "OBJECT_MESH"),
    ("data/piece/", "PIECE"), ("data/skeleton/", "SKELETON"),
    ("data/skin/", "SKIN"), ("data/skinobject/", "SKINOBJECT"),
    ("data/textures/", "DATA_TEXTURE"), ("data/editor/", "EDITOR_ART"),
    ("data/help/", "HELP"), ("textures/", "TEXTURE"),
    ("sounds/bgm/", "BGM"), ("sounds/sfx/", "SFX"),
)
EXCLUDED = {"SERVER_CFG", "DATABASE", "LEGACY_ANTICHEAT", "SERVER_GAME_DATA", "LEGACY_WINDOWS_RUNTIME"}
TOOL = {"EDITOR_ART", "HELP"}
BINARY_RUNTIME = {".dll", ".exe"}


def digest(path: pathlib.Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def pointer(path: pathlib.Path) -> dict[str, Any] | None:
    if path.stat().st_size > 512:
        return None
    with path.open("rb") as stream:
        data = stream.read(512)
    if not data.startswith(LFS_MAGIC):
        return None
    oid, size = LFS_OID.search(data), LFS_SIZE.search(data)
    return {
        "oid": oid.group(1).decode() if oid else None,
        "declared_size": int(size.group(1)) if size else None,
        "warning": "Git LFS pointer is NOT original asset bytes",
    }


def list_files(client_root: pathlib.Path) -> Iterator[tuple[pathlib.Path, pathlib.Path]]:
    """Yield every file beneath RanClient, including metadata not owned by Godot."""
    if not client_root.is_dir():
        raise NotADirectoryError(client_root)
    for folder, subfolders, filenames in os.walk(client_root, followlinks=False):
        subfolders[:] = sorted(x for x in subfolders if not (pathlib.Path(folder) / x).is_symlink())
        for filename in sorted(filenames):
            path = pathlib.Path(folder) / filename
            if not path.is_file() or path.is_symlink():
                raise RuntimeError("Refusing non-regular/symlink input: " + str(path))
            yield path, path.relative_to(client_root)


def classify(rel: pathlib.Path) -> str:
    parts = [p.casefold() for p in rel.parts]
    if parts[0] == "cfg":
        return "SERVER_CFG"
    if parts[0] == "database":
        return "DATABASE"
    if parts[0] != "ran ep7":
        return "UNKNOWN_CLIENT_ROOT"
    tail = "/".join(parts[1:])
    if tail.startswith("hackshield/"):
        return "LEGACY_ANTICHEAT"
    for prefix, family in FAMILIES:
        if tail.startswith(prefix):
            return family
    if rel.suffix.casefold() in BINARY_RUNTIME:
        return "LEGACY_WINDOWS_RUNTIME"
    if rel.suffix.casefold() == ".bin":
        return "PATCH_OR_VERSION_METADATA"
    if rel.suffix.casefold() in {".ini", ".cfg", ".txt"}:
        return "RUNTIME_CONFIG"
    return "UNKNOWN_RUNTIME_FILE"


def inventory(client_root: pathlib.Path, hash_real_bytes: bool = False) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    cases: dict[str, list[str]] = collections.defaultdict(list)
    families: collections.Counter[str] = collections.Counter()
    pointer_count, pointer_bytes = 0, 0
    for path, relative in list_files(client_root):
        src = relative.as_posix()
        key = src.casefold()
        cases[key].append(src)
        family = classify(relative)
        families[family] += 1
        marker = pointer(path)
        row: dict[str, Any] = {
            "source_path": "RanClient/" + src, "relative_path": src,
            "legacy_kind": family, "extension": path.suffix.casefold() or "<none>",
            "file_bytes_in_worktree": path.stat().st_size,
            "state": "POINTER_BLOCKED" if marker else "PRESENT_UNVERIFIED",
            "evidence": "E1_WORKTREE_BYTES", "format_proven": False,
            "parity_proven": False,
        }
        if marker:
            pointer_count += 1
            pointer_bytes += marker.get("declared_size") or 0
            row["lfs"] = marker
        elif hash_real_bytes:
            row["source_sha256"] = digest(path)
        rows.append(row)
    collisions = [paths for paths in cases.values() if len(paths) > 1]
    return {
        "schema_version": 1, "converter_version": VERSION,
        "root": "RanClient", "input_folder": str(client_root),
        "total_files": len(rows), "family_counts": dict(sorted(families.items())),
        "pointer_count": pointer_count, "lfs_declared_bytes": pointer_bytes,
        "casefold_collisions": collisions,
        "files": rows,
        "assurance": "E1 input presence only: NO mass conversion or semantic parity claimed",
    }


def _under_runtime(relative: pathlib.Path) -> pathlib.Path | None:
    if relative.parts and relative.parts[0].casefold() == "ran ep7":
        return pathlib.Path(*relative.parts[1:])
    return None


def _run_tool(argv: list[str], output: pathlib.Path) -> tuple[bool, str]:
    try:
        result = subprocess.run(argv, capture_output=True, text=True, timeout=180, check=False)
        if result.returncode:
            return False, "EXIT_%d: %s" % (result.returncode, (result.stderr or result.stdout)[-400:])
        if not output.is_file() or output.stat().st_size == 0:
            return False, "Exporter returned success without a non-empty file"
        return True, ""
    except (OSError, subprocess.TimeoutExpired) as exc:
        return False, "%s: %s" % (type(exc).__name__, exc)


def _source_to_destination(source_rel: pathlib.Path, fmt: str) -> pathlib.Path:
    target = pathlib.Path(*source_rel.parts)
    if fmt == "dds":
        return target.with_suffix(".png")
    if fmt == "x":
        return target.with_suffix(".glb")
    return target


def _convert_one(
    source: pathlib.Path,
    relative: pathlib.Path,
    dest_root: pathlib.Path,
    *,
    allow_dds: bool,
    allow_x: bool,
    available_images: dict[str, list[pathlib.Path]] | None = None,
    client_root: pathlib.Path | None = None,
) -> dict[str, Any]:
    family = classify(relative)
    src = relative.as_posix()
    result: dict[str, Any] = {
        "source_path": "RanClient/" + src, "family": family,
        "source_bytes": source.stat().st_size, "state": "BLOCKED_UNKNOWN_FORMAT",
        "evidence": "E1_INVENTORY", "artifacts": [],
    }
    marker = pointer(source)
    if marker:
        result["lfs"] = marker
    if family in EXCLUDED:
        result.update(state="EXCLUDED_UNVERIFIED", reason="Server/tool/legacy-only candidate; cannot ship in Godot")
        return result
    if family in TOOL:
        result.update(state="TOOL_ONLY_UNVERIFIED", reason="Not packaged; owner review required")
        return result
    if marker:
        result.update(state="POINTER_BLOCKED", reason="Hydrate source via git lfs pull --include")
        return result
    if family in {"UNKNOWN_CLIENT_ROOT", "UNKNOWN_RUNTIME_FILE"}:
        result["reason"] = "Unmapped file; requires reader/owner confirmation"
        return result
    if family == "GUI":
        result.update(state="UI_BATCH_PENDING", reason="UI is processed as a complete XMLList set")
        return result
    suffix = relative.suffix.casefold()
    if suffix not in STAGED and not (suffix == ".dds" and allow_dds) and not (suffix == ".x" and allow_x):
        result["reason"] = "Proprietary/unsupported format; original decoder and golden fixture required"
        return result
    try:
        result["format_probe"] = inspect_header(source)
    except HeaderError as exc:
        result.update(state="BLOCKED_SIGNATURE_MISMATCH", reason=str(exc))
        return result
    runtime_rel = _under_runtime(relative)
    if runtime_rel is None:
        result["reason"] = "Outside approved client runtime"
        return result
    target_rel = _source_to_destination(runtime_rel, "dds" if suffix == ".dds" else "x" if suffix == ".x" else "")
    output = dest_root / "assets" / target_rel
    output.parent.mkdir(parents=True, exist_ok=True)
    # Avoid dangling output files masquerading as results of a failed conversion.
    if suffix == ".dds":
        image_tool = shutil.which("magick") or shutil.which("convert")
        if image_tool is None:
            result.update(state="BLOCKED_MISSING_TOOL", reason="ImageMagick magick or convert CLI required for DDS")
            return result
        ok, issue = _run_tool([image_tool, str(source), str(output)], output)
    elif suffix == ".x":
        if shutil.which("assimp") is None:
            result.update(state="BLOCKED_MISSING_TOOL", reason="Assimp CLI required for experimental .x export")
            return result
        ok, issue = _run_tool(["assimp", "export", str(source), str(output), "-fglb2"], output)
        if ok:
            try:
                result["glb_inspection"] = inspect_glb(output)
            except GLBError as exc:
                ok, issue = False, "GLB container validation: " + str(exc)
    else:
        shutil.copyfile(source, output)
        ok, issue = True, ""
    if not ok:
        output.unlink(missing_ok=True)
        result.update(state="BLOCKED_EXPORT_FAILURE", reason=issue)
        return result
    if suffix == ".x":
        listed_images = result["glb_inspection"].get("image_uris", [])
        if listed_images and client_root is not None and available_images is not None:
            result["image_dependencies"] = stage_image_dependencies(
                listed_images, output, dest_root, available_images, client_root)
        else:
            result["image_dependencies"] = []
    src_hash, out_hash = digest(source), digest(output)
    if suffix in STAGED and src_hash != out_hash:
        output.unlink(missing_ok=True)
        result.update(state="BLOCKED_HASH_MISMATCH", reason="Lossless copy changed source bytes")
        return result
    result.update(
        state="STAGED_UNVERIFIED", evidence="E2_BYTE_STAGING_ONLY",
        source_sha256=src_hash,
        artifacts=[{
            "path": "res://generated/assets/" + target_rel.as_posix(),
            "sha256": out_hash, "bytes": output.stat().st_size,
            "format": "glb" if suffix == ".x" else "png" if suffix == ".dds" else suffix.lstrip("."),
            "inspection": result.get("glb_inspection") if suffix == ".x" else result.get("format_probe"),
            "dependencies": result.get("image_dependencies", []) if suffix == ".x" else [],
        }],
        reason="Needs Godot import, texture/material/animation and original-runtime parity checks",
    )
    return result


def convert(
    client_root: pathlib.Path,
    dest_root: pathlib.Path,
    *,
    locale: str = "Common",
    allow_dds: bool = False,
    allow_x: bool = False,
    allow_rig_ir: bool = False,
    allow_animation_cfg: bool = False,
    allow_animation_bin: bool = False,
    allow_world_metadata: bool = False,
    selected_paths: set[str] | None = None,
    max_conversions: int = 0,
) -> dict[str, Any]:
    """Stage verified byte copies and optional *experimental* converters.

    max_conversions=0 means unlimited; other inputs still get explicit rows.
    Converted DDS and .x are NOT certified as faithful: import/roundtrip follows.
    """
    if max_conversions < 0:
        raise ValueError("max_conversions cannot be negative")
    dest_root.mkdir(parents=True, exist_ok=True)
    if dest_root.resolve() == client_root.resolve() or client_root.resolve() in dest_root.resolve().parents:
        raise ValueError("Output cannot be inside immutable RanClient")
    scan = inventory(client_root)
    if scan["casefold_collisions"]:
        raise ValueError("Input case collisions, stop conversion: " + str(scan["casefold_collisions"][:5]))
    entries: list[dict[str, Any]] = []
    rig_exports: list[dict[str, Any]] = []
    animation_configs: list[dict[str, Any]] = []
    animation_curves: list[dict[str, Any]] = []
    world_metadata: list[dict[str, Any]] = []
    seen_outputs: dict[str, str] = {}
    conversions = 0
    selected_seen: set[str] = set()
    # Index all plausible original texture locations once. Never resolve a
    # bare filename by guesswork when multiple source families share it.
    all_image_files = [
        source for source, relative in list_files(client_root)
        if classify(relative) in {"TEXTURE", "DATA_TEXTURE"} and
           relative.suffix.casefold() in IMAGES
    ] if allow_x else []
    available_images = image_index(all_image_files)
    for source, relative in list_files(client_root):
        suffix, family = relative.suffix.casefold(), classify(relative)
        full_name = "RanClient/" + relative.as_posix()
        # Chunking never silently removes paths. All unselected original paths
        # retain explicit deferred dispositions in this full-client ledger.
        if selected_paths is not None and full_name not in selected_paths and (
                family not in EXCLUDED | TOOL | {"GUI"}):
            entries.append({
                "source_path": full_name, "family": family,
                "state": "DEFERRED_NOT_SELECTED_IN_LFS_BATCH",
                "reason": "Exact bounded batch excludes this source",
                "artifacts": [], "parity_verified": False,
            })
            continue
        if selected_paths is not None and full_name in selected_paths:
            selected_seen.add(full_name)
        should_try = family not in EXCLUDED | TOOL | {"GUI"} and (
            suffix in STAGED or (allow_dds and suffix == ".dds") or
            (allow_x and suffix == ".x") or
            (allow_rig_ir and family == "SKELETON" and suffix == ".x") or
            (allow_animation_cfg and family == "ANIMATION" and suffix == ".cfg") or
            (allow_animation_bin and family == "ANIMATION" and suffix == ".bin") or
            (allow_world_metadata and family == "WORLD" and suffix in {".mmp", ".wld"})
        )
        marker = pointer(source) if should_try else None
        if max_conversions and should_try and marker is None and conversions >= max_conversions:
            entries.append({"source_path": "RanClient/" + relative.as_posix(), "family": family,
                            "state": "DEFERRED_BATCH", "artifacts": [], "reason": "max_conversions limit"})
            continue
        row = _convert_one(source, relative, dest_root, allow_dds=allow_dds, allow_x=allow_x, available_images=available_images, client_root=client_root)
        # Native rest-frame IR is separate from the GLB mesh converter.
        if allow_rig_ir and family == "SKELETON" and suffix == ".x" and marker is None:
            skeleton_rel = pathlib.Path(*relative.parts[3:])
            rig_target = dest_root / "rigs" / skeleton_rel.with_suffix(".rig.json")
            native = convert_skeleton_frames(source, rig_target)
            row["native_x_frame_ir"] = native
            if native["state"] == "FRAME_HIERARCHY_EXTRACTED_UNVERIFIED":
                rig_exports.append({
                    "path": "res://generated/rigs/" + skeleton_rel.with_suffix(".rig.json").as_posix(),
                    "sha256": native["sha256"],
                    "legacy_source_path": row["source_path"],
                    "source_sha256": native["source_sha256"],
                    "frame_count": native["frame_count"],
                    "state": native["state"],
                    "parity_verified": False,
                })
                if not row["artifacts"]:
                    row["state"] = native["state"]
                    row["reason"] = "Only Frame hierarchy; mesh, skinning, clips and parity BLOCKED"
            elif not row["artifacts"]:
                row["reason"] = "Native X Frame import blocked: " + native.get("reason", "")
        # Asset-only: preserve metadata and keyframes as unverified typed IR.
        # LFS pointers remain blocked; C++ effect payloads remain explicitly partial.
        is_cfg = allow_animation_cfg and family == "ANIMATION" and suffix == ".cfg"
        is_bin = allow_animation_bin and family == "ANIMATION" and suffix == ".bin"
        if (is_cfg or is_bin) and marker is None:
            anim_source_rel = pathlib.Path(*relative.parts[3:])
            output_suffix = ".anim.cfg.json" if is_cfg else ".anim.bin.json"
            section = "cfg" if is_cfg else "bin"
            output_rel = pathlib.Path("animation") / section / anim_source_rel.with_suffix(output_suffix)
            target = dest_root / output_rel
            native = (convert_animation_config if is_cfg else convert_animation_tracks)(source, target)
            row["native_animation_inspection"] = native
            row["state"] = native["state"]
            row["reason"] = native.get("reason", "")
            row["evidence"] = "E3_CPP_SERIALIZER_STRUCTURAL_ONLY"
            if native.get("sha256") and target.is_file():
                entry = {
                    "path": "res://generated/" + output_rel.as_posix(),
                    "sha256": native["sha256"],
                    "source_sha256": native["source_sha256"],
                    "legacy_source_path": row["source_path"],
                    "state": native["state"], "version": native.get("version"),
                    "parity_verified": False,
                }
                if is_cfg:
                    animation_configs.append(entry)
                else:
                    animation_curves.append(entry)
        # Original RAN world/minimap metadata (not a fabricated terrain scene).
        if (allow_world_metadata and family == "WORLD" and
            suffix in {".mmp", ".wld"} and marker is None):
            map_source_rel = pathlib.Path(*relative.parts[3:])
            output_rel = pathlib.Path("world") / map_source_rel.with_suffix(
                map_source_rel.suffix.lower() + ".map.json")
            target = dest_root / output_rel
            native = convert_map_metadata(source, target)
            row["native_world_metadata_inspection"] = native
            row["state"] = native["state"]
            row["reason"] = native.get("reason", "")
            row["evidence"] = "E3_PARTIAL_ORIGINAL_MAP_METADATA_NO_TERRAIN"
            if native.get("sha256") and target.is_file():
                world_metadata.append({
                    "path": "res://generated/" + output_rel.as_posix(),
                    "sha256": native["sha256"],
                    "source_sha256": native["source_sha256"],
                    "legacy_source_path": row["source_path"],
                    "version": native.get("version"),
                    "state": native["state"], "parity_verified": False,
                })
        # The limit counts *hydrated candidates*, never Git LFS pointer text.
        # Every unresolved LFS pointer remains an explicit POINTER_BLOCKED row.
        if should_try and marker is None:
            conversions += 1
        for artifact in row["artifacts"]:
            k = artifact["path"].casefold()
            if k in seen_outputs:
                raise ValueError("Output collision: %s versus %s" % (seen_outputs[k], row["source_path"]))
            seen_outputs[k] = row["source_path"]
        entries.append(row)
    if selected_paths is not None:
        missing_selection = sorted(selected_paths - selected_seen)
        if missing_selection:
            raise ValueError(
                "Selected original assets missing from current client tree or excluded: "
                + str(missing_selection[:12]))
    # Treat RAN UI as one ordered set; each source file retains a separate row.
    ui_root = client_root / "RAN EP7" / "data" / "gui"
    if ui_root.is_dir() and (ui_root / "XMLList.ini").exists():
        ui = write_registry(ui_root, dest_root / "ui_registry.json", locale)
        by_file = {x["file"].casefold(): x for x in ui["sources"]}
        for item in entries:
            if item["family"] != "GUI":
                continue
            original_name = pathlib.Path(item["source_path"]).name.casefold()
            source_info = by_file.get(original_name)
            if source_info:
                item["state"] = source_info["state"]
                item["reason"] = source_info.get("blocker", "UI structural records only; handlers unresolved")
                item["evidence"] = "E3_UI_STRUCTURAL_ONLY" if item["state"] == "DECODED_UNVERIFIED" else "E1_INVENTORY"
            elif original_name == "xmllist.ini":
                item["state"] = "PARSED_XML_LIST_UNVERIFIED"
                item["reason"] = "List parsed; runtime layout creation not verified"
        ui_summary = {
            "state": ui["status"], "layouts": ui["layout_count"], "controls": ui["control_count"],
            "blockers": ui["blockers"], "path": "res://generated/ui_registry.json",
        }
        text_data = write_text_registry(ui_root, dest_root / "text_registry.json", locale)
        text_by_file = {x["file"].casefold(): x for x in text_data["sources"]}
        for item in entries:
            if item["family"] != "GUI":
                continue
            original_name = pathlib.Path(item["source_path"]).name.casefold()
            source_info = text_by_file.get(original_name)
            if source_info is not None:
                item["state"] = source_info["state"]
                item["evidence"] = "E3_TEXT_STRUCTURAL_ONLY" if item["state"].startswith("DECODED") else "E1_INVENTORY"
                item["reason"] = source_info.get("blocker", "Text values preserved; source handler/locale parity pending")
        text_summary = {
            "state": text_data["status"], "records": text_data["record_count"],
            "sources": text_data["source_count"], "blockers": text_data["blockers"],
            "duplicates": len(text_data["duplicate_records"]),
            "path": "res://generated/text_registry.json",
        }
    else:
        ui_summary = {"state": "BLOCKED_UI_LIST_MISSING", "blockers": ["No XMLList.ini"]}
        text_summary = {"state": "BLOCKED_TEXT_MISSING", "blockers": ["No GUI source folder"]}
    counts = dict(sorted(collections.Counter(row["state"] for row in entries).items()))
    export = [dict(legacy_source_path=row["source_path"], **artifact)
              for row in entries for artifact in row["artifacts"]]
    catalog = {
        "schema_version": 1, "converter_version": VERSION,
        "source_root": "RanClient/RAN EP7", "files_visited": len(entries),
        "selected_batch_sources": len(selected_seen) if selected_paths is not None else None,
        "input_files": scan["total_files"], "lfs_pointer_count": scan["pointer_count"],
        "lfs_original_bytes_unavailable": scan["lfs_declared_bytes"],
        "state_counts": counts, "ui": ui_summary, "localization": text_summary,
        "assets": export, "rigs": rig_exports,
        "animation_configs": animation_configs, "animation_curves": animation_curves,
        "world_metadata": world_metadata,
        "proven_parity": False,
        "warning": "Staged only: DO NOT SHIP until all required content and protocol gates pass",
    }
    (dest_root / "asset_catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report = {
        "schema_version": 1, "converter_version": VERSION,
        "source_scope": "RanClient/**", "total_files": len(entries),
        "casefold_collisions": scan["casefold_collisions"], "state_counts": counts,
        "ui": ui_summary, "localization": text_summary, "files": entries,
        "unverified": True, "blocker_count": len(entries) - counts.get("STAGED_UNVERIFIED", 0),
    }
    (dest_root / "conversion_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return catalog


def verify_catalog(dest_root: pathlib.Path) -> dict[str, Any]:
    catalog = json.loads((dest_root / "asset_catalog.json").read_text(encoding="utf-8"))
    issues: list[str] = []
    seen: set[str] = set()
    for item in catalog["assets"]:
        url = item["path"]
        if not url.startswith("res://generated/assets/"):
            issues.append("Unapproved URL: " + url)
            continue
        relative = pathlib.PurePosixPath(url.removeprefix("res://generated/"))
        if ".." in relative.parts or relative.is_absolute():
            issues.append("Traversal: " + url)
            continue
        folded = url.casefold()
        if folded in seen:
            issues.append("Duplicate asset destination: " + url)
        seen.add(folded)
        actual = dest_root.joinpath(*relative.parts)
        if not actual.is_file():
            issues.append("Missing staged artifact: " + url)
        elif digest(actual) != item["sha256"]:
            issues.append("Artifact hash mismatch: " + url)
    rig_check_count = 0
    for item in catalog.get("rigs", []):
        path = str(item.get("path", ""))
        prefix = "res://generated/rigs/"
        if not path.startswith(prefix):
            issues.append("Unapproved native rig URI: " + path)
            continue
        relative = pathlib.PurePosixPath(path.removeprefix("res://generated/"))
        if relative.is_absolute() or ".." in relative.parts:
            issues.append("Native rig traversal: " + path)
            continue
        actual = dest_root.joinpath(*relative.parts)
        rig_check_count += 1
        if not actual.is_file() or digest(actual) != item.get("sha256"):
            issues.append("Native rig artifact hash mismatch: " + path)
            continue
        try:
            raw = json.loads(actual.read_text(encoding="utf-8"))
            if (raw.get("status") != "FRAME_HIERARCHY_EXTRACTED_UNVERIFIED" or
                raw.get("frame_count") != item.get("frame_count") or
                raw.get("source_sha256") != item.get("source_sha256")):
                issues.append("Native rig IR provenance/record mismatch: " + path)
        except (OSError, UnicodeError, json.JSONDecodeError, AttributeError):
            issues.append("Native rig IR cannot be read: " + path)
    animation_checked = 0
    for collection, prefix in (
        ("animation_configs", "res://generated/animation/cfg/"),
        ("animation_curves", "res://generated/animation/bin/"),
    ):
        for entry in catalog.get(collection, []):
            uri = str(entry.get("path", ""))
            if not uri.startswith(prefix):
                issues.append("Unapproved animation IR path: " + uri)
                continue
            rel = pathlib.PurePosixPath(uri.removeprefix("res://generated/"))
            if rel.is_absolute() or ".." in rel.parts:
                issues.append("Animation IR path traversal: " + uri)
                continue
            if uri.casefold() in seen:
                issues.append("Duplicate artifact URI: " + uri)
            seen.add(uri.casefold())
            actual = dest_root.joinpath(*rel.parts)
            animation_checked += 1
            if not actual.is_file() or digest(actual) != entry.get("sha256"):
                issues.append("Animation IR hash mismatch: " + uri)
                continue
            try:
                model = json.loads(actual.read_text(encoding="utf-8"))
                if (not isinstance(model, dict) or
                    model.get("status") != entry.get("state") or
                    model.get("source_sha256") != entry.get("source_sha256") or
                    model.get("version") != entry.get("version") or
                    model.get("source_was_modified") is not False):
                    issues.append("Animation IR source provenance mismatch: " + uri)
                if entry.get("parity_verified") is not False:
                    issues.append("Unverified animation marked production parity: " + uri)
            except (OSError, UnicodeError, json.JSONDecodeError, AttributeError):
                issues.append("Unparseable animation IR: " + uri)
    world_checked = 0
    for entry in catalog.get("world_metadata", []):
        uri = str(entry.get("path", ""))
        if not uri.startswith("res://generated/world/"):
            issues.append("Unapproved world metadata URI: " + uri)
            continue
        rel = pathlib.PurePosixPath(uri.removeprefix("res://generated/"))
        if rel.is_absolute() or ".." in rel.parts:
            issues.append("World metadata path traversal: " + uri)
            continue
        if uri.casefold() in seen:
            issues.append("Duplicate world metadata destination: " + uri)
        seen.add(uri.casefold())
        output = dest_root.joinpath(*rel.parts)
        world_checked += 1
        if not output.is_file() or digest(output) != entry.get("sha256"):
            issues.append("World metadata SHA256 mismatch: " + uri)
            continue
        try:
            model = json.loads(output.read_text(encoding="utf-8"))
            if (not isinstance(model, dict) or
                model.get("status") != entry.get("state") or
                model.get("source_sha256") != entry.get("source_sha256") or
                model.get("world_version") != entry.get("version") or
                model.get("source_was_modified") is not False or
                model.get("parity_verified") is not False or
                entry.get("parity_verified") is not False):
                issues.append("World metadata source/version parity mismatch: " + uri)
        except (OSError, UnicodeError, json.JSONDecodeError, AttributeError):
            issues.append("Unparseable world metadata IR: " + uri)
    image_dependency_count = 0
    missing_dependency_count = 0
    for item in catalog["assets"]:
        for dep in item.get("dependencies", []):
            image_dependency_count += 1
            if dep["status"] != "STAGED_UNVERIFIED":
                missing_dependency_count += 1
                continue
            external = dep["path"]
            if not external.startswith("res://generated/assets/"):
                issues.append("Unsafe staged image URI: " + external)
                continue
            rel = pathlib.PurePosixPath(external.removeprefix("res://generated/"))
            if ".." in rel.parts:
                issues.append("Staged image URI traversal: " + external)
                continue
            staged = dest_root.joinpath(*rel.parts)
            if not staged.is_file() or digest(staged) != dep["sha256"]:
                issues.append("External image hash failure: " + external)
    return {
        "rigs_checked": rig_check_count,
        "animation_ir_checked": animation_checked,
        "world_metadata_checked": world_checked,
        "image_dependencies": image_dependency_count,
        "unresolved_image_dependencies": missing_dependency_count,
        "checked": len(catalog["assets"]),
        "issues": issues, "ok": not issues,
        "parity_verified": False,
    }
