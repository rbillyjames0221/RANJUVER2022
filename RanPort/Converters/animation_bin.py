"""Decode RAN AnimContainer .bin track KEY DATA into typed Godot-readable JSON IR.

Source: RanSource/Lib_Engine/Meshs/SAnimationSaveLoad.cpp,
SAnimation.h, DxAniKeys.h, SAnimation.cpp, SerialFile.cpp.
This is a format-preserving frame/curve importer, NOT an AnimationPlayer
export or validated skeleton skinning. Key unit is exactly 4800/s in C++.
Serialized D3DXMATRIXA16 is assumed to follow VS x86 16-byte alignment:
time DWORD, 12-byte padding, 64-byte matrix (80 total), verified on fixtures.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import math
import pathlib
import struct
import sys
from typing import Any

from RanPort.Converters.animation_cfg import Cursor, CfgDecodeError
from RanPort.Converters.bytecrypt import OriginalByteCrypt, ByteCryptError

KEYS_PER_SECOND = 4800.0
MAX_FILE = 64 * 1024 * 1024
MAX_KEYS_PER_TRACK = 1_000_000
MAX_BONES = 2048
LFS_PREFIX = b"version https://git-lfs.github.com/spec/v1"


class ClipDecodeError(ValueError):
    pass


def _u32(cursor: Cursor) -> int:
    return cursor.u32()


def _limit(count: int, kind: str) -> int:
    if count > MAX_KEYS_PER_TRACK:
        raise ClipDecodeError("EXCESSIVE_" + kind + "_COUNT_%d" % count)
    return count


def _read_keys(cursor: Cursor, *, key_type: str) -> list[dict[str, Any]]:
    stride = {"rotation": 20, "translation": 16, "scale": 16,
              "matrix": 80, "quatpos": 36}[key_type]
    count = _limit(_u32(cursor), key_type)
    if count > (len(cursor.data) - cursor.pos) // stride:
        raise ClipDecodeError("TRUNCATED_" + key_type + "_KEYS")
    values = cursor.take(count * stride)
    items: list[dict[str, Any]] = []
    for n in range(count):
        offset = n * stride
        time = struct.unpack_from("<I", values, offset)[0]
        key: dict[str, Any] = {"time_key": time, "time_seconds": time / KEYS_PER_SECOND}
        if key_type == "rotation":
            quat = struct.unpack_from("<4f", values, offset + 4)
            key["quat_xyzw_d3dx"] = list(quat)
        elif key_type in ("translation", "scale"):
            xyz = struct.unpack_from("<3f", values, offset + 4)
            key["xyz_d3dx"] = list(xyz)
        elif key_type == "matrix":
            # D3DXMATRIXA16 aligned to 16; original raw DWORD padding preserved.
            key["raw_padding_12_bytes"] = values[offset + 4:offset + 16].hex()
            key["matrix_row_d3dx"] = list(struct.unpack_from("<16f", values, offset + 16))
        else:
            scale = struct.unpack_from("<3f", values, offset + 4)
            location = struct.unpack_from("<3f", values, offset + 16)
            packed = struct.unpack_from("<II", values, offset + 28)
            quat = [
                (((packed[0] >> 16) & 0xFFFF) - 32767) / 32768.0,
                ((packed[0] & 0xFFFF) - 32767) / 32768.0,
                (((packed[1] >> 16) & 0xFFFF) - 32767) / 32768.0,
                (packed[1] & 0xFFFF) / 65535.0,
            ]
            key.update(scale_d3dx=list(scale), translation_d3dx=list(location),
                       packed_quat_u32=list(packed), reconstructed_quat_xyzw=quat)
        for field in ("xyz_d3dx", "quat_xyzw_d3dx", "matrix_row_d3dx",
                      "scale_d3dx", "translation_d3dx", "reconstructed_quat_xyzw"):
            if field in key and not all(math.isfinite(v) for v in key[field]):
                raise ClipDecodeError("NONFINITE_" + key_type + "_KEY")
        items.append(key)
    return items


def _track(cursor: Cursor) -> dict[str, Any]:
    version = _u32(cursor)
    if version not in (0x0100, 0x0101, 0x0102, 0x0103):
        raise ClipDecodeError("UNSUPPORTED_BONE_TRACK_VERSION_%04x" % version)
    data: dict[str, Any] = {"track_version": version}
    if version in (0x0102, 0x0103):
        bone = cursor.c_string()
        if len(bone) > 256 or "\0" in bone:
            raise ClipDecodeError("INVALID_BONE_NAME")
        data["bone_name"] = bone
        data["rotation"] = _read_keys(cursor, key_type="rotation")
        if version == 0x0103:
            data["legacy_marker_1"] = _u32(cursor)
        data["translation"] = _read_keys(cursor, key_type="translation")
        if version == 0x0102:
            data["legacy_marker_1"] = _u32(cursor)
        data["quatpos"] = _read_keys(cursor, key_type="quatpos")
        if version == 0x0102:
            data["legacy_marker_2"] = _u32(cursor)
        data["matrix"] = _read_keys(cursor, key_type="matrix")
        if version == 0x0103:
            data["legacy_marker_2"] = _u32(cursor)
        data["scale"] = _read_keys(cursor, key_type="scale")
    else:
        data["translation"] = _read_keys(cursor, key_type="translation")
        data["rotation"] = _read_keys(cursor, key_type="rotation")
        data["scale"] = _read_keys(cursor, key_type="scale")
        data["matrix"] = _read_keys(cursor, key_type="matrix")
        data["quatpos"] = _read_keys(cursor, key_type="quatpos") if version == 0x0101 else []
        bone = cursor.c_string()
        if len(bone) > 256 or "\0" in bone:
            raise ClipDecodeError("INVALID_BONE_NAME")
        data["bone_name"] = bone
    if not bone:
        if not data["matrix"] or any(data[k] for k in ("rotation", "translation", "quatpos", "scale")):
            raise ClipDecodeError("INVALID_BONE_NAME")
        # Preserve unnamed matrix channels for root-motion research. A blank
        # name is not evidence that the channel belongs on the rig root.
        data["binding"] = "UNBOUND_MATRIX"
    data["key_counts"] = {
        name: len(data[name]) for name in ("rotation", "translation", "scale", "matrix", "quatpos")
    }
    for key_name in ("rotation", "translation", "scale", "matrix", "quatpos"):
        times = [v["time_key"] for v in data[key_name]]
        if any(times[i] > times[i + 1] for i in range(len(times) - 1)):
            data.setdefault("warnings", []).append(key_name + " key times are not sorted")
    return data


def _track_group(cursor: Cursor, name: str) -> list[dict[str, Any]]:
    count = _u32(cursor)
    if count > MAX_BONES:
        raise ClipDecodeError("EXCESSIVE_" + name + "_TRACK_COUNT_%d" % count)
    return [_track(cursor) for _ in range(count)]


def decode_bin(raw: bytes, source: str = "<bytes>",
               cipher: OriginalByteCrypt | None = None) -> dict[str, Any]:
    if raw.startswith(LFS_PREFIX):
        raise ClipDecodeError("LFS_POINTER_ONLY")
    if len(raw) < 132 or len(raw) > MAX_FILE:
        raise ClipDecodeError("BIN_FILE_OUTSIDE_SIZE_LIMIT")
    name = raw[:128].split(b"\0", 1)[0].decode("ascii", "replace")
    version = struct.unpack_from("<I", raw, 128)[0]
    result: dict[str, Any] = {
        "schema_version": 1, "source_path": source.replace("\\", "/"),
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "source_bytes": len(raw),
        "file_type": name, "version": version,
        "status": "BLOCKED_BIN_UNSUPPORTED",
        "native_track_time_units_per_second": 4800,
        "source_was_modified": False,
        "godot_animation_player_parity_verified": False,
    }
    if name != "AnimContainer":
        result["reason"] = "NOT_ANIM_CONTAINER_" + name
        return result
    if version not in (0x0100, 0x0101, 0x0102, 0x0103, 0x0104, 0x0200):
        result["reason"] = "UNSUPPORTED_ANIMATION_CONTAINER_VERSION_%04x" % version
        return result
    payload = raw[132:]
    if version >= 0x0200:
        c = cipher or OriginalByteCrypt()
        payload = c.decode("BIN", payload)
        result["bytecrypt_source_sha256"] = c.source_sha256
    cursor = Cursor(payload)
    groups: list[dict[str, Any]] = []
    if version == 0x0100:
        groups.append({"name": "whole_body", "tracks": _track_group(cursor, "whole_body")})
    elif version == 0x0101:
        for label in ("whole_body", "upper_body"):
            groups.append({"name": label, "tracks": _track_group(cursor, label)})
    elif version == 0x0102:
        for label in ("upper_body", "whole_body"):
            groups.append({"name": label, "tracks": _track_group(cursor, label)})
    elif version == 0x0103:
        groups.append({"name": "upper_body", "tracks": _track_group(cursor, "upper_body")})
        result["legacy_container_marker"] = _u32(cursor)
        groups.append({"name": "whole_body", "tracks": _track_group(cursor, "whole_body")})
    elif version == 0x0104:
        for label in ("whole_body", "upper_body_1", "upper_body_2"):
            groups.append({"name": label, "tracks": _track_group(cursor, label)})
    else:
        for label in ("upper_body", "whole_body"):
            groups.append({"name": label, "tracks": _track_group(cursor, label)})
    result["groups"] = groups
    result["track_count"] = sum(len(g["tracks"]) for g in groups)
    result["key_count"] = sum(
        sum(t["key_counts"].values()) for g in groups for t in g["tracks"])
    if cursor.pos != len(payload):
        result.update(status="PARTIAL_BIN_TRAILING_BYTES_BLOCKED",
                      parsed_payload_bytes=cursor.pos,
                      opaque_tail_bytes=len(payload) - cursor.pos,
                      opaque_tail_sha256=hashlib.sha256(payload[cursor.pos:]).hexdigest(),
                      reason="Unexpected bytes at end of native animated key stream")
        return result
    unbound = [{"group": group["name"], "index": index, "keys": len(track["matrix"])}
               for group in groups for index, track in enumerate(group["tracks"])
               if track.get("binding") == "UNBOUND_MATRIX"]
    if unbound:
        result.update(status="PARTIAL_BIN_UNBOUND_MATRIX_TRACK", unbound_tracks=unbound,
                      decoded_payload_bytes=cursor.pos, reason="Matrix track has no native bone name")
        return result
    result.update(status="ANIMATION_KEYS_IR_DECODED_UNVERIFIED",
                  decoded_payload_bytes=cursor.pos,
                  warning="Bone curves decoded, but inverse-bind, rotation and playback parity unverified")
    return result


def convert_file(source: pathlib.Path, target: pathlib.Path) -> dict[str, Any]:
    record: dict[str, Any] = {"source_path": source.as_posix(), "state": "BLOCKED"}
    try:
        raw = source.read_bytes()
        data = decode_bin(raw, str(source))
        target.parent.mkdir(parents=True, exist_ok=True)
        encoded = (json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")
        target.write_bytes(encoded)
        record.update(
            state=data["status"], version=data.get("version"),
            source_sha256=data["source_sha256"],
            path=target.as_posix(),
            sha256=hashlib.sha256(encoded).hexdigest(),
            track_count=data.get("track_count", 0),
            key_count=data.get("key_count", 0),
            reason=data.get("reason", data.get("warning", "")),
        )
    except (OSError, CfgDecodeError, ClipDecodeError, ByteCryptError,
            UnicodeError, ValueError, struct.error) as exc:
        record["reason"] = "%s: %s" % (type(exc).__name__, exc)
    return record


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument("--source", type=pathlib.Path)
    input_group.add_argument("--source-dir", type=pathlib.Path)
    parser.add_argument("--out", type=pathlib.Path, required=True)
    parser.add_argument("--max-files", type=int, default=0)
    args = parser.parse_args(argv)
    if args.max_files < 0:
        parser.error("--max-files cannot be negative")
    if args.source_dir:
        if not args.source_dir.is_dir():
            parser.error("source directory not found")
        paths = sorted(p for p in args.source_dir.rglob("*") if p.is_file()
                       and not p.is_symlink() and p.suffix.casefold() == ".bin")
    else:
        paths = [args.source]
    if args.max_files:
        paths = paths[:args.max_files]
    rows: list[dict[str, Any]] = []
    counts: Counter[str] = Counter()
    versions: Counter[str] = Counter()
    for original in paths:
        relative = original.relative_to(args.source_dir) if args.source_dir else pathlib.Path(original.name)
        row = convert_file(original, args.out / relative.with_suffix(".anim.bin.json"))
        rows.append(row)
        counts[row["state"]] += 1
        if row.get("version") is not None:
            versions["0x%04x" % row["version"]] += 1
    report = {
        "schema_version": 1,
        "scope": "ANIMATION_BIN_CURVES_ONLY_NO_SKINNING_OR_RUNTIME_PARITY",
        "total_files": len(rows), "state_counts": dict(sorted(counts.items())),
        "versions": dict(sorted(versions.items())),
        "parity_verified": False, "files": rows,
    }
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "animation_bin_catalog.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "files"}, indent=2))
    print("First blocked", [r for r in rows if r["state"] != "ANIMATION_KEYS_IR_DECODED_UNVERIFIED"][:8])
    return 2 if args.source and counts["BLOCKED"] else 0


if __name__ == "__main__":
    sys.exit(main())
