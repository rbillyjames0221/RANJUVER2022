"""Original RAN map metadata and minimap axis import (asset-only).

WLD sources: DxLandManSaveLoad.cpp, DxLandMan.h, DxLandDef.{h,cpp}.
MMP source: Lib_Client/G-Logic/GLMapAxisInfo.cpp.
This recovers world names/IDs/navigation section marks and minimap axes,
NOT geometry, collision, portals, terrain or complete Godot scenes.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import math
import pathlib
import re
import struct
import sys
from typing import Any

from RanPort.Converters.bytecrypt import OriginalByteCrypt, ByteCryptError

LFS = b"version https://git-lfs.github.com/spec/v1"
HEADER_SIZE = 132
MAX_WLD_SIZE = 512 * 1024 * 1024
MAX_MMP_SIZE = 1024 * 1024
SUPPORTED_WLD = {0x0108, 0x0109, 0x0110, 0x0111, 0x0112, 0x0113,
                 0x0114, 0x0115, 0x0116, 0x0117, 0x0119, 0x0200}
MMP_KEYS = ("MINIMAPNAME", "MAPSIZE_X", "MAPSIZE_Y", "TEXTURE_SIZE", "TEXTURE_POS")


class WorldDecodeError(ValueError):
    pass


def _base(raw: bytes, source: str, family: str) -> dict[str, Any]:
    return {"schema_version": 1, "source_path": source.replace("\\", "/"),
            "source_sha256": hashlib.sha256(raw).hexdigest(),
            "source_bytes": len(raw), "asset_family": family,
            "source_was_modified": False, "parity_verified": False}


def decode_wld(raw: bytes, source: str = "<bytes>") -> dict[str, Any]:
    if raw.startswith(LFS):
        raise WorldDecodeError("WLD_LFS_POINTER_ONLY")
    if len(raw) < HEADER_SIZE or len(raw) > MAX_WLD_SIZE:
        raise WorldDecodeError("WLD_LENGTH_OUTSIDE_SAFE_LIMIT")
    result = _base(raw, source, "WORLD_WLD")
    filetype = raw[:128].split(b"\0", 1)[0].decode("ascii", "replace")
    ver = struct.unpack_from("<I", raw, 128)[0]
    result.update(file_type=filetype, world_version=ver,
                  status="BLOCKED_WLD_VERSION_OR_MAGIC")
    if filetype != "LAND.MAN" or ver not in SUPPORTED_WLD:
        result["reason"] = "Original DxLandMan unsupported LAND.MAN magic/version"
        return result
    # All supported DxLandMan::LoadFile_VER108 .. VER200 variants begin with
    # SNATIVEID DWORD + MAXLANDNAME[128] + SLAND_FILEMARK.LoadSet().
    # Only >=0x0200 activates EMBYTECRYPT_WLD; older bodies are plaintext.
    cipher = OriginalByteCrypt() if ver >= 0x0200 else None
    head = raw[HEADER_SIZE:HEADER_SIZE + 156]
    if cipher is not None:
        head = cipher.decode("WLD", head)
    if len(head) < 156:
        raise WorldDecodeError("WLD_TRUNCATED_ID_NAME_AND_MARKS")
    map_id = struct.unpack_from("<I", head, 0)[0]
    map_name = head[4:132].split(b"\0", 1)[0].decode("cp949", "replace")
    filemark_ver, filemark_size = struct.unpack_from("<II", head, 132)
    if filemark_ver not in (0x0100, 0x0101) or filemark_size != 16:
        raise WorldDecodeError("WLD_UNSUPPORTED_FILEMARK_LAYOUT")
    # 4 DWORD marks immediately follow filemark ver + size (stored at body[140]).
    marks = struct.unpack_from("<4I", head, 140)
    names = ("navi", "gate", "collision", "weather") if filemark_ver == 0x0100 else (
        "navi", "weather", "gate", "collision")
    result.update(
        status="WLD_HEADER_EXTRACTED_WORLD_GEOMETRY_BLOCKED",
        map_id_u32=map_id, map_name=map_name,
        filemark_version=filemark_ver,
        section_marks=dict(zip(names, marks)),
        bytecrypt_source_sha256=cipher.source_sha256 if cipher else None,
        decoded_header_bytes=156,
        opaque_world_payload_bytes=len(raw) - HEADER_SIZE - 156,
        opaque_world_payload_sha256=hashlib.sha256(raw[HEADER_SIZE + 156:]).hexdigest(),
        reason="Octree, terrain, objects, light, weather, gate and collision serializers not decoded",
    )
    return result


def decode_mmp(raw: bytes, source: str = "<bytes>") -> dict[str, Any]:
    if raw.startswith(LFS):
        raise WorldDecodeError("MMP_LFS_POINTER_ONLY")
    if not raw or len(raw) > MAX_MMP_SIZE:
        raise WorldDecodeError("MMP_SIZE_INVALID")
    result = _base(raw, source, "MINIMAP_MMP")
    content = raw.decode("utf-8-sig", "replace")
    if "\ufffd" in content:
        content = raw.decode("cp949", "replace")
    key_map: dict[str, list[str]] = {}
    for number, original in enumerate(content.splitlines(), 1):
        line = original.strip().strip("\ufeff")
        if not line or line.startswith(("#", "//", ";")):
            continue
        tokens = re.split(r"[\s,=;:]+", line, maxsplit=0)
        tokens = [t for t in tokens if t]
        if not tokens:
            continue
        key = tokens[0].upper()
        if key not in MMP_KEYS:
            result.setdefault("unrecognized_lines", []).append(number)
            continue
        if key in key_map:
            result.update(status="BLOCKED_DUPLICATE_MMP_KEY",
                          reason=key)
            return result
        key_map[key] = tokens[1:]
    missing = [k for k in MMP_KEYS if k not in key_map]
    if missing:
        result.update(status="BLOCKED_MMP_MISSING_TAGS", missing_tags=missing)
        return result
    lengths = {"MINIMAPNAME": 1, "MAPSIZE_X": 2, "MAPSIZE_Y": 2,
               "TEXTURE_SIZE": 2, "TEXTURE_POS": 4}
    for key, count in lengths.items():
        if len(key_map[key]) != count:
            result.update(status="BLOCKED_MMP_TAG_ARITY",
                          reason="%s expected %d, observed %d" % (key, count, len(key_map[key])))
            return result
    try:
        sizex, startx = map(int, key_map["MAPSIZE_X"])
        sizey, starty = map(int, key_map["MAPSIZE_Y"])
        tex_sizex, tex_sizey = map(float, key_map["TEXTURE_SIZE"])
        atlas = [float(v) for v in key_map["TEXTURE_POS"]]
    except ValueError as exc:
        raise WorldDecodeError("MMP_NUMERIC_CONVERSION_FAILED") from exc
    if (not all(math.isfinite(v) for v in [tex_sizex, tex_sizey, *atlas]) or
        tex_sizex <= 0 or tex_sizey <= 0 or sizex <= 0 or sizey <= 0):
        raise WorldDecodeError("MMP_INVALID_NONPOSITIVE_SIZE_OR_NAN")
    result.update(status="MINIMAP_AXES_EXTRACTED_UNVERIFIED",
                  minimap_texture=key_map["MINIMAPNAME"][0],
                  map_grid_size=[sizex, sizey], map_start=[startx, starty],
                  texture_size=[tex_sizex, tex_sizey],
                  texture_rect=atlas,
                  texture_uv=[atlas[0] / tex_sizex, atlas[1] / tex_sizey,
                              atlas[2] / tex_sizex, atlas[3] / tex_sizey],
                  coordinate_step_source_units=50,
                  warning="Original map axes and atlas only, no real world terrain or texture dependency parity")
    return result


def world_grid_index(world: float, start: int) -> int:
    """Original GLMapAxisInfo::Convert2MapPos: floor then signed int / 50."""
    if not math.isfinite(world):
        raise WorldDecodeError("WORLD_POSITION_NOT_FINITE")
    return math.trunc((math.floor(world) - start) / 50)


def convert_file(source: pathlib.Path, target: pathlib.Path) -> dict[str, Any]:
    record: dict[str, Any] = {"source_path": source.as_posix(), "state": "BLOCKED"}
    try:
        original = source.read_bytes()
        if source.suffix.lower() == ".mmp":
            data = decode_mmp(original, source.as_posix())
        elif source.suffix.lower() == ".wld":
            data = decode_wld(original, source.as_posix())
        else:
            raise WorldDecodeError("UNSUPPORTED_MAP_EXTENSION_" + source.suffix)
        encoded = (json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(encoded)
        record.update(state=data["status"], source_sha256=data["source_sha256"],
                      path=target.as_posix(), sha256=hashlib.sha256(encoded).hexdigest(),
                      version=data.get("world_version"),
                      reason=data.get("reason", data.get("warning", "")))
    except (OSError, ValueError, ByteCryptError, struct.error) as exc:
        record["reason"] = "%s: %s" % (type(exc).__name__, exc)
    return record


def main(argv: list[str] | None = None) -> int:
    arg = argparse.ArgumentParser(description=__doc__)
    source = arg.add_mutually_exclusive_group(required=True)
    source.add_argument("--source", type=pathlib.Path)
    source.add_argument("--source-dir", type=pathlib.Path)
    arg.add_argument("--out", required=True, type=pathlib.Path)
    args = arg.parse_args(argv)
    paths = ([args.source] if args.source else
             sorted(p for p in args.source_dir.rglob("*") if p.is_file()
                    and p.suffix.lower() in {".wld", ".mmp"}))
    counts: Counter[str] = Counter()
    report = []
    for original in paths:
        rel = original.relative_to(args.source_dir) if args.source_dir else pathlib.Path(original.name)
        row = convert_file(original, args.out / rel.with_suffix(rel.suffix.lower() + ".map.json"))
        counts[row["state"]] += 1
        report.append(row)
    args.out.mkdir(parents=True, exist_ok=True)
    summary = {"schema_version": 1, "total_files": len(paths),
               "state_counts": dict(sorted(counts.items())),
               "rows": report, "world_geometry_parity_verified": False}
    (args.out / "map_metadata_catalog.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "rows"}, indent=2))
    print("First blocked", [x for x in report if x["state"].startswith("BLOCKED")][:8])
    return 2 if args.source and counts["BLOCKED"] else 0


if __name__ == "__main__":
    sys.exit(main())
