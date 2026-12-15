"""Source-aligned RAN .cfg animation *metadata* decoder (not the .bin clip).

Source anchors:
  RanSource/Lib_Engine/Meshs/SAnimationInfo.h
  RanSource/Lib_Engine/Meshs/SAnimationInfoSaveLoad.cpp
  RanSource/Lib_Engine/DxSound/CharacterSound.h
  RanSource/Lib_Engine/Meshs/DxAniBoneScale.cpp
  RanSource/Lib_Engine/Common/SerialFile.cpp, ByteCrypt.cpp

Each original file has an untouched 128-byte FILETYPE + little-endian DWORD
version header. Version >=0x0200 applies EMBYTECRYPT_CFG to the *payload*,
not the header. Effect records follow DxEffect/EffAni/DxEffAni*.cpp and .h.
Unknown layouts are reported without seeking past untrusted bytes.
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

from RanPort.Converters.bytecrypt import OriginalByteCrypt, ByteCryptError

HEADER_LENGTH = 132
MAX_CFG = 16 * 1024 * 1024
SUPPORTED_VERSIONS = frozenset({0x0101, 0x0102, 0x0103, 0x0104,
                                0x0105, 0x0106, 0x0107, 0x0108, 0x0109, 0x0110,
                                0x0111, 0x0112, 0x0114, 0x0115, 0x0200})
SOUND_BYTES = 388  # C++ SChaSoundData with 2-byte end padding
STRIKE_LIMIT = 9
DIV_LIMIT = 8
SOUND_LIMIT = 10
LFS_PREFIX = b"version https://git-lfs.github.com/spec/v1"


class CfgDecodeError(ValueError):
    pass


class Cursor:
    def __init__(self, payload: bytes):
        self.data = payload
        self.pos = 0

    def take(self, size: int) -> bytes:
        if size < 0 or size > len(self.data) - self.pos:
            raise CfgDecodeError("TRUNCATED_CFG_AT_OFFSET_%d_NEED_%d" % (self.pos, size))
        result = self.data[self.pos:self.pos + size]
        self.pos += size
        return result

    def u32(self) -> int:
        return struct.unpack("<I", self.take(4))[0]

    def i32(self) -> int:
        return struct.unpack("<i", self.take(4))[0]

    def u16(self) -> int:
        return struct.unpack("<H", self.take(2))[0]

    def f32(self) -> float:
        return struct.unpack("<f", self.take(4))[0]

    def text(self, size: int) -> str:
        return self.take(size).split(b"\0", 1)[0].decode("cp949", errors="replace")

    def c_string(self) -> str:
        length = self.u32()  # CSerialFile << std::string stores len+1
        if not 1 <= length <= 4096:
            raise CfgDecodeError("BAD_CSTRING_LENGTH_%d" % length)
        blob = self.take(length)
        if not blob.endswith(b"\0"):
            raise CfgDecodeError("UNTERMINATED_CSTRING")
        return blob[:-1].decode("cp949", errors="replace")


def _header(raw: bytes) -> tuple[str, int, bytes]:
    if raw.startswith(LFS_PREFIX):
        raise CfgDecodeError("LFS_POINTER_ONLY")
    if len(raw) < HEADER_LENGTH or len(raw) > MAX_CFG:
        raise CfgDecodeError("CFG_SIZE_OUTSIDE_BOUNDS")
    name = raw[:128].split(b"\0", 1)[0].decode("ascii", errors="replace")
    version = struct.unpack_from("<I", raw, 128)[0]
    return name, version, raw[132:]


def _strikes(cursor: Cursor) -> tuple[int, list[dict[str, int]]]:
    count = cursor.u16()
    if count > STRIKE_LIMIT:
        raise CfgDecodeError("BAD_STRIKE_COUNT_%d" % count)
    all_rows = [{"piece_id": cursor.u32(), "effect_id": cursor.u32(),
                 "frame_key": cursor.u32()} for _ in range(STRIKE_LIMIT)]
    return count, all_rows[:count]


def _divisions(cursor: Cursor) -> tuple[int, list[int]]:
    count = cursor.u16()
    if count > DIV_LIMIT:
        raise CfgDecodeError("BAD_DIVISION_COUNT_%d" % count)
    frames = [cursor.u16() for _ in range(DIV_LIMIT)]
    return count, frames[:count]


def _sounds(cursor: Cursor) -> dict[str, Any]:
    start = cursor.pos
    count = cursor.i32()
    if not 0 <= count <= SOUND_LIMIT:
        raise CfgDecodeError("BAD_SOUND_COUNT_%d" % count)
    names = [cursor.text(32) for _ in range(SOUND_LIMIT)]
    loops = [cursor.i32() for _ in range(SOUND_LIMIT)]
    frames = [cursor.u16() for _ in range(SOUND_LIMIT + 1)]
    padding = cursor.take(2)
    if cursor.pos - start != SOUND_BYTES:
        raise CfgDecodeError("SOUND_STRUCT_SIZE_MISMATCH")
    return {
        "count": count, "sound_events": [
            {"file": names[i], "loop": loops[i] != 0, "frame_key": frames[i]}
            for i in range(count)
        ],
        "all_slots_sha256": hashlib.sha256(cursor.data[start:cursor.pos]).hexdigest(),
        "padding_hex": padding.hex(),
    }


def _sounds_old(cursor: Cursor, *, model: int) -> dict[str, Any]:
    """Old Windows structs, including explicit C++ 4-byte alignment padding."""
    if model not in (102, 103):
        raise CfgDecodeError("BAD_SOUND_MODEL")
    begin = cursor.pos
    slots = 6 if model == 102 else 10
    count = cursor.i32()
    if not 0 <= count <= slots:
        raise CfgDecodeError("BAD_LEGACY_SOUND_COUNT_%d" % count)
    names = [cursor.text(32) for _ in range(slots)]
    buffers = [cursor.u16() for _ in range(slots)]
    loops = [cursor.i32() for _ in range(slots)]
    play_types = [cursor.u16() for _ in range(slots)]
    frames = [cursor.u16() for _ in range(slots + 1)]
    pad = cursor.take(2)
    expected = 260 if model == 102 else 428
    if cursor.pos - begin != expected:
        raise CfgDecodeError("BAD_LEGACY_SOUND_STRUCT_SIZE")
    return {
        "count": count,
        "sound_events": [
            {"file": names[i], "buffers": buffers[i],
             "loop": loops[i] != 0, "play_type": play_types[i],
             "frame_key": frames[i]} for i in range(count)],
        "all_slots_sha256": hashlib.sha256(cursor.data[begin:cursor.pos]).hexdigest(),
        "padding_hex": pad.hex(),
        "historical_layout": model,
    }


def _old_struct_metadata(cursor: Cursor, version: int) -> dict[str, Any]:
    """C++ SANIMCONINFO_101 .. 104 read through sizeof(struct)."""
    clip, skeleton = cursor.text(128), cursor.text(128)
    flags = cursor.u32()
    start, end, original_end, unit = cursor.u32(), cursor.u32(), cursor.u32(), cursor.u32()
    main, sub = cursor.u32(), cursor.u32()
    div_count, divisions = _divisions(cursor)
    strike_count, strikes = (0, [])
    if version == 0x0104:
        strike_count, strikes = _strikes(cursor)
    return {
        "clip_name": clip, "skeleton_name": skeleton,
        "references": {"clip_x": clip, "skeleton_x": skeleton,
                       "clip_bin_candidate": clip[:-2] + ".bin" if clip.lower().endswith(".x") else ""},
        "flag_raw": flags, "loop_flag": bool(flags & 0x10),
        "upper_body_flag": bool(flags & 0x100),
        "lower_body_flag": bool(flags & 0x200),
        "start_key": start, "end_key": end, "original_end_key": original_end,
        "unit_time_raw": unit, "main_type_id": main, "sub_type_id": sub,
        "division_count": div_count, "division_frame_keys": divisions,
        "strike_count": strike_count, "strikes": strikes, "warnings": [],
    }


def _bone_scale(cursor: Cursor) -> list[dict[str, Any]]:
    bones = cursor.u32()
    if bones > 2048:
        raise CfgDecodeError("BAD_BONE_SCALE_COUNT_%d" % bones)
    result: list[dict[str, Any]] = []
    for _ in range(bones):
        name = cursor.c_string()
        points = cursor.u32()
        if points > 65536:
            raise CfgDecodeError("BAD_BONE_SCALE_POINT_COUNT_%d" % points)
        data = []
        for _ in range(points):
            key = cursor.u32()
            scale = cursor.f32()
            if not -10000.0 <= scale <= 10000.0:
                raise CfgDecodeError("BAD_BONE_SCALE_FLOAT")
            data.append({"frame_key": key, "scale": scale})
        result.append({"bone": name, "points": data})
    return result


def _basic(cursor: Cursor, *, newer_order: bool,
           dynamic_names: bool = False) -> dict[str, Any]:
    references: dict[str, str] = {}
    if dynamic_names:
        for field in ("cfg_file", "clip_x", "clip_bin", "skeleton_x"):
            references[field] = cursor.c_string()
        clip_name = references["clip_x"]
        skeleton_name = references["skeleton_x"]
    else:
        clip_name, skeleton_name = cursor.text(128), cursor.text(128)
        references = {"clip_x": clip_name, "skeleton_x": skeleton_name}
        if clip_name.lower().endswith(".x"):
            references["clip_bin_candidate"] = clip_name[:-2] + ".bin"
    flags = cursor.u32()
    if newer_order:
        unit, start, end, original_end = (
            cursor.u32(), cursor.u32(), cursor.u32(), cursor.u32())
    else:
        start, end, original_end, unit = (
            cursor.u32(), cursor.u32(), cursor.u32(), cursor.u32())
    main_type, sub_type = cursor.u32(), cursor.u32()
    if newer_order:
        strike_count, strikes = _strikes(cursor)
        div_count, divs = _divisions(cursor)
    else:
        div_count, divs = _divisions(cursor)
        strike_count, strikes = _strikes(cursor)
    warnings = []
    if end < start or original_end < start:
        warnings.append("End time precedes start time; preserve original value")
    if not unit:
        warnings.append("Unit-time=0; cannot derive timing")
    return {
        "clip_name": clip_name, "skeleton_name": skeleton_name,
        "references": references, "flag_raw": flags,
        "loop_flag": bool(flags & 0x0010),
        "upper_body_flag": bool(flags & 0x0100),
        "lower_body_flag": bool(flags & 0x0200),
        "start_key": start, "end_key": end, "original_end_key": original_end,
        "unit_time_raw": unit, "main_type_id": main_type, "sub_type_id": sub_type,
        "division_count": div_count, "division_frame_keys": divs,
        "strike_count": strike_count, "strikes": strikes,
        "warnings": warnings,
    }


def _read_effect(cursor: Cursor) -> dict[str, Any]:
    # SANIMCONINFO stores the factory type, then each subclass repeats its ID.
    kind, repeated, version, size = (cursor.u32() for _ in range(4))
    sizes = {(0, 0x100): 400, (0, 0x101): 464, (1, 0x100): 28, (3, 0x100): 32}
    if kind != repeated or sizes.get((kind, version)) != size:
        raise CfgDecodeError(f"Unsupported effect {kind}/{repeated} v{version:x} size {size}")
    raw = cursor.take(size)
    c = Cursor(raw)
    row = {"type": kind, "version": version, "property_sha256": hashlib.sha256(raw).hexdigest()}
    if kind == 0:
        flags, key = c.u32(), c.u32()
        values = [c.f32() for _ in range(18 if version == 0x101 else 2)]
        if not all(math.isfinite(x) for x in values):
            raise CfgDecodeError("Nonfinite single-effect property")
        row.update(kind="single", flags=flags, frame_key=key, factor=values[0],
                   scale=values[1], matrix_d3dx=values[2:] or None, effect=c.text(128),
                   bone_first=c.text(128), bone_second=c.text(128))
    elif kind == 1:
        row.update(kind="ghosting", flags=c.u32(), frame_key=c.u32(), end_key=c.u32(),
                   count=c.u32(), alpha_max=c.u32(), unit=c.u32(), color=c.u32())
    else:
        row.update(kind="faceoff", texture=c.text(32))
    return row


def timeline(cfg: dict[str, Any]) -> dict[str, Any]:
    """Ordered event keys in native time. Preserve ties and never execute effect data."""
    core = cfg["core"]
    events = []
    for kind, rows in (("sound", cfg.get("sound", {}).get("sound_events", [])),
                       ("strike", core["strikes"]), ("effect", cfg.get("effects", []))):
        for row in rows:
            if "frame_key" in row:
                # DxSkinAniControl::GETCURKEYTIME divides the playback clock
                # by m_UNITTIME before passing frame numbers to CheckCreateEff.
                unit = core["unit_time_raw"] if kind == "effect" else 1
                if unit <= 0:
                    raise CfgDecodeError("INVALID_EFFECT_FRAME_DURATION")
                events.append({"kind": kind, "tick": row["frame_key"] * unit, "data": row})
                if kind == "effect" and "end_key" in row:
                    events.append({"kind": "effect_end", "tick": row["end_key"] * unit, "data": row})
    return {"source_sha256": cfg["source_sha256"], "status": cfg["status"],
            "start": core["start_key"], "end": core["end_key"], "loop": core["loop_flag"],
            "ticks_per_second": 4800, "events": sorted(events, key=lambda event: event["tick"])}


def decode_cfg(raw: bytes, source: str = "<bytes>",
               cipher: OriginalByteCrypt | None = None) -> dict[str, Any]:
    filename, version, payload = _header(raw)
    original_hash = hashlib.sha256(raw).hexdigest()
    result: dict[str, Any] = {
        "schema_version": 1,
        "source_path": source.replace("\\", "/"),
        "source_sha256": original_hash,
        "source_bytes": len(raw),
        "file_type": filename, "version": version,
        "status": "BLOCKED_CFG_UNSUPPORTED",
        "evidence": "Original RAN C++ readers + bounded bytes, NOT original player parity",
        "animation_clip_converted": False,
        "source_was_modified": False,
    }
    if filename != "SANIMCONINFO":
        result["reason"] = "UNKNOWN_FILE_TYPE_" + filename
        return result
    if version not in SUPPORTED_VERSIONS:
        result["reason"] = "VERSION_NEEDS_ADDITIONAL_SERIALIZER_%04x" % version
        return result
    if version >= 0x0200:
        used_cipher = cipher or OriginalByteCrypt()
        payload = used_cipher.decode("CFG", payload)
        result["bytecrypt_source_sha256"] = used_cipher.source_sha256
    cursor = Cursor(payload)
    if version in (0x0101, 0x0102, 0x0103, 0x0104):
        result["core"] = _old_struct_metadata(cursor, version)
        # Before sound data, C++ aligns the _101/_102/_103 structs to 4.
        if version != 0x0104:
            cursor.take(2)
        if version >= 0x0102:
            result["sound"] = _sounds_old(cursor, model=102 if version == 0x0102 else 103)
        if cursor.pos != len(payload):
            result.update(status="PARTIAL_CFG_TRAILING_BYTES_BLOCKED",
                          reason="Unexpected bytes after native sizeof(struct)",
                          trailing_bytes=len(payload)-cursor.pos,
                          trailing_sha256=hashlib.sha256(payload[cursor.pos:]).hexdigest())
            return result
        result.update(status="CFG_METADATA_DECODED_NO_ANIMATION",
                      decoded_payload_bytes=cursor.pos,
                      warning="Legacy struct metadata only; no .bin animation, VFX or runtime parity")
        return result
    newer = version >= 0x0108 and version not in (0x0111, 0x0112, 0x0114, 0x0115)
    dynamic = version in (0x0111, 0x0112, 0x0114, 0x0115)
    result["core"] = _basic(cursor, newer_order=newer, dynamic_names=dynamic)
    # Original _0107 and _0111..0115 save sound before variable effects.
    if version in (0x0105, 0x0106, 0x0107, 0x0111, 0x0112, 0x0114, 0x0115):
        result["sound"] = _sounds_old(cursor, model=103) if version == 0x0105 else _sounds(cursor)
    effects = cursor.u32()
    if effects > 4096:
        raise CfgDecodeError("BAD_EFFECT_COUNT_%d" % effects)
    result["effect_count"] = effects
    effect_start = cursor.pos
    result["effects"] = []
    try:
        for _ in range(effects):
            result["effects"].append(_read_effect(cursor))
    except CfgDecodeError as exc:
        opaque = payload[effect_start:]
        result.update(status="PARTIAL_CFG_METADATA_EFFECTS_BLOCKED", reason=str(exc),
                      opaque_tail_bytes=len(opaque),
                      opaque_tail_sha256=hashlib.sha256(opaque).hexdigest(),
                      parsed_payload_prefix_bytes=effect_start)
        return result
    result["bone_scale"] = [] if version in (0x0105, 0x0106) else _bone_scale(cursor)
    if version not in (0x0105, 0x0106, 0x0107, 0x0111, 0x0112, 0x0114, 0x0115):
        result["sound"] = _sounds(cursor)
    if cursor.pos != len(payload):
        result.update(
            status="PARTIAL_CFG_TRAILING_BYTES_BLOCKED",
            reason="Unknown bytes after recognized version fields",
            trailing_bytes=len(payload) - cursor.pos,
            trailing_sha256=hashlib.sha256(payload[cursor.pos:]).hexdigest(),
        )
        return result
    result.update(
        status="CFG_METADATA_DECODED_NO_ANIMATION",
        decoded_payload_bytes=cursor.pos,
        warning="Source-aligned metadata only: .bin bone keys, VFX, render/game parity unverified",
    )
    return result


def convert_file(source: pathlib.Path, target: pathlib.Path) -> dict[str, Any]:
    record: dict[str, Any] = {"source_path": source.as_posix(), "state": "BLOCKED"}
    try:
        raw = source.read_bytes()
        data = decode_cfg(raw, str(source))
        target.parent.mkdir(parents=True, exist_ok=True)
        encoded = (json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")
        target.write_bytes(encoded)
        record.update(
            state=data["status"], version=data.get("version"),
            source_sha256=data["source_sha256"],
            path=target.as_posix(),
            sha256=hashlib.sha256(encoded).hexdigest(),
            effect_count=data.get("effect_count"),
            reason=data.get("reason", data.get("warning", "")),
        )
    except (OSError, CfgDecodeError, ByteCryptError,
            UnicodeError, ValueError) as exc:
        record["reason"] = "%s: %s" % (type(exc).__name__, exc)
    return record


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--source", type=pathlib.Path)
    source.add_argument("--source-dir", type=pathlib.Path)
    parser.add_argument("--out", required=True, type=pathlib.Path)
    parser.add_argument("--max-files", type=int, default=0)
    args = parser.parse_args(argv)
    if args.max_files < 0:
        parser.error("--max-files cannot be negative")
    if args.source_dir:
        if not args.source_dir.is_dir():
            parser.error("source directory not found")
        paths = sorted(p for p in args.source_dir.rglob("*") if p.is_file()
                       and not p.is_symlink() and p.suffix.casefold() == ".cfg")
    else:
        paths = [args.source]
    if args.max_files:
        paths = paths[:args.max_files]
    counts: Counter[str] = Counter()
    versions: Counter[str] = Counter()
    rows: list[dict[str, Any]] = []
    for original in paths:
        relative = original.relative_to(args.source_dir) if args.source_dir else pathlib.Path(original.name)
        output = args.out / relative.with_suffix(".anim.cfg.json")
        row = convert_file(original, output)
        rows.append(row)
        counts[row["state"]] += 1
        if row.get("version") is not None:
            versions["0x%04x" % row["version"]] += 1
    summary: dict[str, Any] = {
        "schema_version": 1,
        "scope": "ANIMATION_CFG_ONLY_NO_BIN_OR_GAMEPLAY",
        "total_files": len(rows), "state_counts": dict(sorted(counts.items())),
        "versions": dict(sorted(versions.items())),
        "parity_verified": False,
        "files": rows,
    }
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "animation_cfg_catalog.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "files"}, indent=2))
    print("First blocked", [r for r in rows if r["state"] != "CFG_METADATA_DECODED_NO_ANIMATION"][:8])
    return 2 if args.source and counts["BLOCKED"] else 0


if __name__ == "__main__":
    sys.exit(main())
