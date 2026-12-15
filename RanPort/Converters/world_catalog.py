"""Decode original map registry, level references, gates and spawn schedules.

Sources: GLMapList.cpp, GLMapNode.cpp, GLLevelFileSaveLoad.cpp,
GLLevelHead.cpp, GLLevelRequire.cpp, GLMobScheduleSaveLoad.cpp,
DxLandGateMan.{h,cpp}, GLLevelEtcFunction.cpp and SerialFile.cpp.

This is original asset metadata, not an emulation of server gameplay. The
registry's commission bool is inverted by SMAPNODE::operator=(SMAPNODE_DATA).
Level effect references/transforms do not imply EGP renderer parity. No
heuristic string scanning or inferred gate/spawn locations are used.
"""
from __future__ import annotations

import argparse
from collections import Counter
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path, PurePosixPath
import re
import struct
import subprocess
import tempfile
from typing import Any

from RanPort.Converters.bytecrypt import OriginalByteCrypt

ROOT = Path(__file__).resolve().parents[2]
LFS_PREFIX = b"version https://git-lfs.github.com/spec/v1"
MAX_FILE_BYTES = 16 * 1024 * 1024
MAX_HYDRATION_BYTES = 32 * 1024 * 1024
BASE_FLAGS = ("peace_zone", "commission", "pk_zone", "free_pk", "item_drop", "move",
              "restart", "pet_activity", "decrease_experience", "vehicle_activity", "club_battle_zone")
EXTRA_FLAGS = ("instant_map", "qbox_enable", "lunchbox_forbid", "combat_points_reset", "pk_map",
               "ui_map_select", "ui_map_info", "club_pk_record", "private_market", "party_sparring")
MOVE_FLAGS = ("block_taxi", "block_friend_card", "block_recall", "block_teleport")


class WorldCatalogError(ValueError):
    pass


class Reader:
    def __init__(self, data: bytes, context: str = "world"):
        self.data, self.pos, self.context = data, 0, context

    def take(self, size: int) -> bytes:
        if size < 0 or size > len(self.data) - self.pos:
            raise WorldCatalogError(f"{self.context}: truncated field at {self.pos}, need {size}")
        result = self.data[self.pos:self.pos + size]
        self.pos += size
        return result

    def u32(self) -> int:
        return struct.unpack("<I", self.take(4))[0]

    def i32(self) -> int:
        return struct.unpack("<i", self.take(4))[0]

    def u16(self) -> int:
        return struct.unpack("<H", self.take(2))[0]

    def boolean(self, width: int = 1) -> bool:
        value = self.u32() if width == 4 else self.take(1)[0]
        if value not in (0, 1):
            raise WorldCatalogError(f"{self.context}: invalid bool{width} {value}")
        return bool(value)

    def count(self, maximum: int = 65536) -> int:
        value = self.u32()
        if value > maximum:
            raise WorldCatalogError(f"{self.context}: count {value} exceeds {maximum}")
        return value

    def string(self, maximum: int = 4096) -> str:
        size = self.count(maximum)
        if size < 1:
            raise WorldCatalogError(f"{self.context}: string has no native terminator")
        data = self.take(size)
        if data[-1] != 0:
            raise WorldCatalogError(f"{self.context}: unterminated native string")
        return _text(data)

    def floats(self, count: int) -> list[float]:
        values = list(struct.unpack("<" + "f" * count, self.take(4 * count)))
        if not all(math.isfinite(value) for value in values):
            raise WorldCatalogError(f"{self.context}: nonfinite float")
        return values

    def block(self, label: str) -> Reader:
        return Reader(self.take(self.count(MAX_FILE_BYTES)), f"{self.context}/{label}")

    def done(self) -> None:
        if self.pos != len(self.data):
            raise WorldCatalogError(f"{self.context}: {len(self.data) - self.pos} unexpected trailing bytes")


def _text(raw: bytes) -> str:
    return raw.split(b"\0", 1)[0].decode("cp949", "replace")


def _metadata(raw: bytes, source: str) -> dict[str, Any]:
    return {"source": source.replace("\\", "/"), "source_bytes": len(raw),
            "source_sha256": hashlib.sha256(raw).hexdigest(),
            "original_runtime_parity_verified": False}


def _serial(raw: bytes, magic: bytes, mode: str) -> tuple[int, Reader]:
    if raw.startswith(LFS_PREFIX):
        raise WorldCatalogError("LFS pointer has not been hydrated")
    if len(raw) < 132 or len(raw) > MAX_FILE_BYTES:
        raise WorldCatalogError("Native serial file size outside safe bounds")
    if raw[:128].split(b"\0", 1)[0] != magic:
        raise WorldCatalogError("Unexpected native file magic")
    version = struct.unpack_from("<I", raw, 128)[0]
    data = raw[132:]
    if version >= 0x100:
        data = OriginalByteCrypt().decode(mode if version >= 0x200 else "OLD", data)
    return version, Reader(data, magic.decode("ascii"))


def decode_map_registry(raw: bytes, source: str = "<bytes>") -> dict[str, Any]:
    version, stream = _serial(raw, b"GLMAPS_LIST", "MAPSLIST")
    if version not in (0x100, 0x200):
        raise WorldCatalogError(f"Unsupported registry version {version:#x}")
    maps, seen = [], set()
    count = stream.count(1000)  # GLMapList::MAPLIST_MAX
    for _ in range(count):
        row_version = stream.u32()
        if row_version not in (0x102, 0x103, 0x200, 0x201, 0x202, 0x203):
            raise WorldCatalogError(f"Unsupported map record version {row_version:#x}")
        used = stream.boolean()
        level_file = stream.string(260)
        main_id, sub_id, field_server_id = stream.u16(), stream.u16(), stream.u32()
        native_id = main_id | (sub_id << 16)
        if native_id in seen:
            raise WorldCatalogError(f"Duplicate native map ID {native_id}")
        seen.add(native_id)
        flags = {name: stream.boolean() for name in BASE_FLAGS}
        name, bgm, loading_image = stream.string(), stream.string(), stream.string()
        present_extra = 2 if row_version == 0x102 else 5 if row_version == 0x103 else 10
        for flag in EXTRA_FLAGS[:present_extra]:
            flags[flag] = stream.boolean()
        if row_version >= 0x201:
            flags.update({flag: stream.boolean() for flag in MOVE_FLAGS})
        if row_version >= 0x202:
            flags["disable_system_buffs"] = stream.boolean()
        if row_version >= 0x203:
            flags["block_hp_potion"] = stream.boolean()
        runtime_flags = dict(flags)
        runtime_flags["commission"] = not flags["commission"]
        maps.append({"native_id": native_id, "main_id": main_id, "sub_id": sub_id,
                     "version": row_version, "used": used, "level_file": level_file,
                     "field_server_id": field_server_id, "name": name, "bgm": bgm,
                     "loading_image": loading_image, "serialized_flags": flags,
                     "runtime_flags": runtime_flags})
    stream.done()
    return {**_metadata(raw, source), "schema_version": 1, "file_version": version,
            "status": "NATIVE_MAP_REGISTRY_DECODED", "entry_count": len(maps),
            "used_count": sum(row["used"] for row in maps), "maps": maps}


def decode_mst(raw: bytes, source: str = "<bytes>") -> dict[str, Any]:
    """Corpus dispatcher: other .mst formats are explicitly unsupported."""
    if raw.startswith(LFS_PREFIX):
        raise WorldCatalogError("LFS pointer has not been hydrated")
    if len(raw) > MAX_FILE_BYTES:
        raise WorldCatalogError("MST input exceeds file budget")
    if len(raw) < 132 or raw[:128].split(b"\0", 1)[0] != b"GLMAPS_LIST":
        return {**_metadata(raw, source), "schema_version": 1, "status": "UNSUPPORTED_MST_MAGIC",
                "reason": "Only original GLMAPS_LIST .mst files have a registered decoder"}
    return decode_map_registry(raw, source)


def _level_head(stream: Reader) -> dict[str, Any]:
    version = stream.u32()
    block = stream.block("head")
    if version == 0x102:
        name, world_file = block.string(), block.string(260)
        division, brightness = block.u32(), block.u32()
    elif version == 0x101:
        world_file, name = block.string(260), block.string()
        brightness, division = block.u32(), block.u32()
    else:
        raise WorldCatalogError(f"Unsupported SLEVEL_HEAD {version:#x}")
    block.done()
    return {"version": version, "name": name, "world_file": world_file,
            "division": division, "brightness": brightness}


def _requirements(stream: Reader) -> dict[str, Any]:
    version = stream.u32()
    block = stream.block("requirements")
    row: dict[str, Any] = {"version": version}
    if version in (0x101, 0x102):
        row["party_member"] = block.boolean()
        row["level_comparison"], row["level"] = block.u32(), block.u16()
        row["level_2"] = block.u16() if version == 0x102 else 0
        for key in ("item_id", "skill_id", "completed_quest_id", "active_quest_id"):
            row[key] = block.u32()
        row["living_comparison"], row["living"] = block.u32(), block.i32()
        row["brightness_comparison"], row["brightness"] = block.u32(), block.i32()
    elif version in (0x103, 0x200):
        row["level_comparison"], row["level"], row["level_2"] = block.u32(), block.u16(), block.u16()
        for key in ("active_quest_id", "completed_quest_id", "skill_id", "item_id"):
            row[key] = block.u32()
        row["brightness_comparison"], row["brightness"] = block.u32(), block.i32()
        row["living_comparison"], row["living"] = block.u32(), block.i32()
        row["party_member"] = block.boolean()
        if version == 0x200:
            for key in ("contribution_comparison", "activity_comparison", "contribution", "activity"):
                row[key] = block.u32()
    else:
        raise WorldCatalogError(f"Unsupported SLEVEL_REQUIRE {version:#x}")
    block.done()
    return row


def _gate_list(stream: Reader) -> list[dict[str, Any]]:
    gates, seen = [], set()
    while stream.boolean(4):  # DxLandGateMan::Load uses Win32 BOOL, not bool.
        if len(gates) >= 65536:
            raise WorldCatalogError("Too many native gates")
        version, declared_size = stream.u32(), stream.u32()
        prop = Reader(stream.take(120), "gate-property")
        name = _text(prop.take(65))
        prop.take(3)  # Natural DWORD alignment in native PROPERTY.
        if version == 0x101:
            gate_id, flags, spawn_count = prop.u32(), prop.u32(), prop.count()
            target_map_id, target_gate_id = prop.u32(), prop.u32()
            division, minimum, maximum = prop.floats(2), prop.floats(3), prop.floats(3)
        elif version == 0x100:
            flags, gate_id, target_map_id, target_gate_id = prop.u32(), prop.u32(), prop.u32(), prop.u32()
            division, maximum, minimum = prop.floats(2), prop.floats(3), prop.floats(3)
            spawn_count = prop.count()
        else:
            raise WorldCatalogError(f"Unsupported gate PROPERTY {version:#x}")
        prop.done()
        # Native Save declares sizeof(PROPERTY)+sizeof(DWORD)+positions, but
        # writes PROPERTY+positions; that extra DWORD is not a payload field.
        if declared_size != 124 + spawn_count * 12:
            raise WorldCatalogError("Native gate declared-size convention mismatch")
        if gate_id in seen or any(a > b for a, b in zip(minimum, maximum)):
            raise WorldCatalogError("Duplicate gate ID or inverted gate bounds")
        seen.add(gate_id)
        positions = [stream.floats(3) for _ in range(spawn_count)]
        gates.append({"version": version, "name": name, "gate_id": gate_id, "flags": flags,
                      "can_enter": bool(flags & 1), "can_exit": bool(flags & 2),
                      "target_map_id": target_map_id, "target_main_id": target_map_id & 65535,
                      "target_sub_id": target_map_id >> 16, "target_gate_id": target_gate_id,
                      "division": division, "minimum": minimum, "maximum": maximum,
                      "spawn_positions": positions})
    stream.done()
    return gates


def _spawn_schedule(version: int, block: Reader) -> dict[str, Any]:
    if version not in (0x107, 0x108, 0x109, 0x200, 0x201):
        # The enclosing block is known. Preserve this record's identity as an
        # opaque bounded record rather than applying a newer field ordering.
        return {"version": version, "status": "UNSUPPORTED_SPAWN_VERSION",
                "bytes": len(block.data), "sha256": hashlib.sha256(block.data).hexdigest()}
    native_id, name = block.u32(), _text(block.take(65))
    days = [block.boolean() for _ in range(7)]
    regen_seconds, regen_hour, regen_minute = block.floats(1)[0], block.i32(), block.i32()
    position, rotation, scale = block.floats(3), block.floats(3), block.floats(3)
    actions = []
    while block.boolean(4):
        if len(actions) >= 4096:
            raise WorldCatalogError("Too many spawn actions")
        action_version, action_size = block.u32(), block.u32()
        if action_version != 0x100 or action_size != 16:
            raise WorldCatalogError("Unsupported SMOBACTION layout")
        kind, value = block.u32(), block.floats(3)
        if kind not in (0, 1):
            raise WorldCatalogError("Unknown native spawn action")
        actions.append({"kind": "move", "position": value} if kind == 0 else
                       {"kind": "stay", "seconds": value[0], "runtime_seconds": max(1.0, value[0]) if value[0] <= 0 else value[0]})
    unknown: dict[str, int] = {}
    if version == 0x107:
        unknown["extra_1"] = block.i32()
    elif version in (0x108, 0x109):
        unknown["extra_2"], unknown["extra_1"] = block.i32(), block.i32()
    leader, group, random_positions = block.boolean(4), block.string(), block.boolean(4)
    random_count, random_distance = block.u16(), block.u16()
    positions = [block.floats(3) for _ in range(block.count())]
    player_regen_gate, bus_location = block.u32(), block.string()
    if version in (0x108, 0x109):
        unknown["extra_unsigned"] = block.u32()
    elif version == 0x201:
        unknown["extra_1"], unknown["extra_2"], unknown["extra_unsigned"] = block.i32(), block.i32(), block.u32()
    block.done()
    return {"version": version, "status": "NATIVE_SPAWN_SCHEDULE_DECODED", "native_id": native_id,
            "main_id": native_id & 65535, "sub_id": native_id >> 16, "name": name,
            "days_of_week": days, "regen_seconds": regen_seconds, "regen_hour": regen_hour,
            "regen_minute": regen_minute, "position": position, "rotation": rotation, "scale": scale,
            "actions": actions, "leader": leader, "group": group, "random_positions": random_positions,
            "random_count": random_count, "random_distance": random_distance, "spawn_positions": positions,
            "player_regen_gate": player_regen_gate, "bus_location": bus_location, "unknown_native_fields": unknown}


def _spawn_list(stream: Reader) -> list[dict[str, Any]]:
    version = stream.u32()
    if version != 0x100:
        raise WorldCatalogError(f"Unsupported GLMobScheduleMan {version:#x}")
    block = stream.block("schedules")
    records = []
    while block.boolean(4):
        if len(records) >= 65536:
            raise WorldCatalogError("Too many spawn schedules")
        version = block.u32()
        records.append(_spawn_schedule(version, block.block("schedule")))
    block.done()
    stream.done()
    return records


def _etc_functions(stream: Reader) -> dict[str, Any]:
    version = stream.u32()
    block = stream.block("etc-functions")
    if version != 0x200:
        return {"version": version, "status": "OPAQUE_LEVEL_ETC_FUNCTIONS", "bytes": len(block.data),
                "sha256": hashlib.sha256(block.data).hexdigest()}
    names = ("time_limit", "camera_control", "land_effect", "difficulty", "around_regen", "mob_chase")
    flags = {name: block.boolean() for name in names}
    result: dict[str, Any] = {"version": version, "flags": flags}
    if flags["camera_control"]:
        result["camera"] = dict(zip(("up", "down", "left", "right", "far", "near", "x", "y", "z"), block.floats(9)))
    if flags["time_limit"]:
        result["time_limit_minutes"], result["announcement_interval_minutes"] = block.i32(), block.i32()
    if flags["land_effect"]:
        effects = []
        for _ in range(block.count(4096)):
            kind, values = block.i32(), block.floats(5)
            low, high = values[1:3], values[3:5]
            effects.append({"kind": kind, "value": values[0], "serialized_minimum": low,
                            "serialized_maximum": high, "minimum": [min(a, b) for a, b in zip(low, high)],
                            "maximum": [max(a, b) for a, b in zip(low, high)]})
        result["land_effects"] = effects
    block.done()
    return result


def _land_effects(stream: Reader, present: bool) -> list[dict[str, Any]]:
    """DXLANDEFF::LOAD_0100..0103; the v103 size omits its two floats."""
    effects = []
    while present:
        if len(effects) >= 65536:
            raise WorldCatalogError("Too many level effect placements")
        version, size = stream.u32(), stream.u32()
        if version not in (0x100, 0x101, 0x102, 0x103):
            raise WorldCatalogError(f"Unsupported DXLANDEFF placement {version:#x}")
        if size != (329 if version == 0x100 else 357):
            raise WorldCatalogError("DXLANDEFF declared-size convention mismatch")
        values = stream.floats(2) if version == 0x103 else [1.0, 1.0]
        if version in (0x100, 0x101):
            name, reference = _text(stream.take(33)), _text(stream.take(260))
        else:
            reference, name = _text(stream.take(260)), _text(stream.take(33))
        row: dict[str, Any] = {"version": version, "name": name, "reference": reference,
                               "native_values": values}
        if version == 0x100:
            row.update(position=stream.floats(3), rotation=stream.floats(3), scale=stream.floats(3))
        else:
            matrix = stream.floats(16)
            row.update(matrix_row_major=matrix, position=matrix[12:15])
        effects.append(row)
        present = stream.boolean(4)
    stream.done()
    return effects


def _landmarks(stream: Reader, present: bool) -> list[dict[str, Any]]:
    """GLLANDMARK::LOAD: version, C string, affine parts, max then min."""
    records = []
    while present:
        if len(records) >= 65536:
            raise WorldCatalogError("Too many native landmarks")
        version = stream.u32()
        if version != 1:
            raise WorldCatalogError(f"Unsupported GLLANDMARK {version:#x}")
        row = {"version": version, "text": stream.string(), "position": stream.floats(3),
               "rotation": stream.floats(3), "scale": stream.floats(3),
               "maximum": stream.floats(3), "minimum": stream.floats(3)}
        records.append(row)
        present = stream.boolean(4)
    stream.done()
    return records


def decode_level(raw: bytes, source: str = "<bytes>") -> dict[str, Any]:
    version, stream = _serial(raw, b"glmap", "LEVEL_NEW")
    if version not in (0x105, 0x200):
        raise WorldCatalogError(f"Unsupported GLLevelFile order {version:#x}")
    head, requirements = _level_head(stream), _requirements(stream)
    spawns = _spawn_list(stream.block("mob-schedule"))
    gates = _gate_list(stream.block("gates"))
    present = stream.boolean(4)
    effects = _land_effects(stream.block("land_effects"), present)
    present = stream.boolean(4)
    landmarks = _landmarks(stream.block("landmarks"), present)
    etc = _etc_functions(stream)
    stream.done()
    unsupported = sum(row["status"].startswith("UNSUPPORTED") for row in spawns)
    return {**_metadata(raw, source), "schema_version": 1, "file_version": version,
            "status": "NATIVE_LEVEL_PARTIAL_SPAWNS_UNSUPPORTED" if unsupported else "NATIVE_LEVEL_REFERENCES_GATES_SPAWNS_DECODED", "head": head,
            "requirements": requirements, "gates": gates, "spawn_schedules": spawns,
            "etc_functions": etc, "land_effects": effects, "landmarks": landmarks,
            "effect_count": len(effects), "landmark_count": len(landmarks),
            "gate_count": len(gates), "spawn_schedule_count": len(spawns),
            "unsupported_spawn_count": unsupported,
            "coordinate_system": "original DirectX source units; Godot conversion is x*0.1,y*0.1,-z*0.1"}


def read_native(path: Path, lfs_objects: Path | None = None) -> bytes:
    if path.stat().st_size > MAX_FILE_BYTES:
        raise WorldCatalogError("Input exceeds file budget")
    raw = path.read_bytes()
    if not raw.startswith(LFS_PREFIX):
        return raw
    match = re.fullmatch(rb"version https://git-lfs.github.com/spec/v1\noid sha256:([0-9a-f]{64})\nsize (\d+)\n?", raw)
    if not match:
        raise WorldCatalogError("Invalid LFS pointer")
    oid, size = match[1].decode("ascii"), int(match[2])
    if size > MAX_FILE_BYTES:
        raise WorldCatalogError("LFS declaration exceeds file budget")
    objects = lfs_objects or default_lfs_objects()
    target = objects / oid[:2] / oid[2:4] / oid
    if not target.is_file():
        raise WorldCatalogError("LFS_OBJECT_UNAVAILABLE")
    if target.stat().st_size != size:
        raise WorldCatalogError("LFS_OBJECT_SIZE_MISMATCH")
    raw = target.read_bytes()
    if hashlib.sha256(raw).hexdigest() != oid:
        raise WorldCatalogError("LFS_OBJECT_HASH_MISMATCH")
    return raw


@lru_cache(maxsize=1)
def default_lfs_objects() -> Path:
    # Worktrees use a .git file and share their parent's LFS object directory.
    try:
        common = Path(subprocess.check_output(["git", "rev-parse", "--git-common-dir"], cwd=ROOT,
                                             text=True, stderr=subprocess.DEVNULL).strip())
        return (common if common.is_absolute() else ROOT / common) / "lfs/objects"
    except (OSError, subprocess.CalledProcessError):
        return ROOT / ".git/lfs/objects"


def fetch_sources(registry: Path, level_directory: Path) -> dict[str, int]:
    """Hydrate only an explicit registry and bounded .lev pointer inventory."""
    repo = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=ROOT, text=True).strip()).resolve()
    paths = [registry, *(path for path in sorted(level_directory.rglob("*"))
                        if path.is_file() and path.suffix.casefold() == ".lev")]
    if len(paths) > 512:
        raise WorldCatalogError("World hydration exceeds the 512-file budget")
    include, objects = [], {}
    for path in paths:
        if path.is_symlink() or not path.resolve().is_relative_to(repo):
            raise WorldCatalogError("World hydration source is outside the repository")
        relative = path.resolve().relative_to(repo).as_posix()
        if any(character in relative for character in ",*?[]"):
            raise WorldCatalogError("Unsafe LFS inclusion path")
        if path.stat().st_size > MAX_FILE_BYTES:
            raise WorldCatalogError("World hydration input exceeds file budget")
        raw = path.read_bytes()
        if raw.startswith(LFS_PREFIX):
            match = re.fullmatch(rb"version https://git-lfs.github.com/spec/v1\noid sha256:([0-9a-f]{64})\nsize (\d+)\n?", raw)
            if not match:
                raise WorldCatalogError("Malformed world LFS pointer")
            oid, size = match[1].decode("ascii"), int(match[2])
            if size > MAX_FILE_BYTES or (oid in objects and objects[oid] != size):
                raise WorldCatalogError("Invalid world LFS object size")
            objects[oid] = size
            include.append(relative)
    total = sum(objects.values())
    if total > MAX_HYDRATION_BYTES:
        raise WorldCatalogError(f"World hydration exceeds the 32 MiB budget: {total} bytes")
    if include:
        subprocess.run(["git", "lfs", "fetch", "--include=" + ",".join(include), "--exclude=", "origin", "HEAD"],
                       cwd=repo, check=True, timeout=900)
    return {"requested_paths": len(include), "unique_objects": len(objects), "declared_bytes": total}


def _write_json(path: Path, data: dict[str, Any], compact: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf-8", delete=False) as handle:
        temporary = Path(handle.name)
        try:
            json.dump(data, handle, ensure_ascii=False, allow_nan=False,
                      indent=None if compact else 2, separators=(",", ":") if compact else None)
            handle.write("\n")
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def safe_reference(value: str) -> str:
    normalized = value.replace("\\", "/")
    path = PurePosixPath(normalized)
    if not normalized or path.is_absolute() or ":" in normalized or any(part in (".", "..") for part in normalized.split("/")):
        raise WorldCatalogError("Unsafe native file reference")
    return path.as_posix()


def build_catalog(registry: Path, level_directory: Path, output: Path,
                  lfs_objects: Path | None = None) -> dict[str, Any]:
    catalog = decode_map_registry(read_native(registry, lfs_objects), registry.name)
    index: dict[str, list[Path]] = {}
    for path in sorted(level_directory.rglob("*")):
        if path.is_file():
            index.setdefault(path.relative_to(level_directory).as_posix().casefold(), []).append(path)
    level_folder = output.parent / "world_levels"
    decoded: dict[str, dict[str, Any]] = {}
    states: Counter[str] = Counter()
    for row in catalog["maps"]:
        try:
            relative = safe_reference(row["level_file"])
            candidates = index.get(relative.casefold(), [])
            if not candidates:
                raise WorldCatalogError("LEVEL_FILE_MISSING")
            if len(candidates) != 1:
                raise WorldCatalogError("LEVEL_FILENAME_CASE_COLLISION")
            source = candidates[0]
            key = source.relative_to(level_directory).as_posix()
            if key not in decoded:
                level = decode_level(read_native(source, lfs_objects), key)
                filename = hashlib.sha256(key.casefold().encode()).hexdigest()[:16] + ".json"
                _write_json(level_folder / filename, level, compact=True)
                decoded[key] = {"status": level["status"], "path": "world_levels/" + filename,
                                "source": key, "source_sha256": level["source_sha256"],
                                "world_file": level["head"]["world_file"],
                                "name": level["head"]["name"], "requirements": level["requirements"],
                                "gate_count": level["gate_count"], "spawn_schedule_count": level["spawn_schedule_count"],
                                "effect_count": level["effect_count"], "landmark_count": level["landmark_count"],
                                "unsupported_spawn_count": level["unsupported_spawn_count"],
                                "gates": level["gates"]}
            row["level"] = decoded[key]
            row["world_file"] = decoded[key]["world_file"]
        except (OSError, ValueError, struct.error) as exc:
            row["level"] = {"status": "BLOCKED_LEVEL_METADATA", "reason": str(exc)}
        states[row["level"]["status"]] += 1
    catalog.update(status="NATIVE_WORLD_CATALOG", unique_decoded_levels=len(decoded),
                   level_state_counts=dict(sorted(states.items())),
                   unique_world_references=len({row["world_file"].casefold() for row in decoded.values()}),
                   decoded_gate_count=sum(row["gate_count"] for row in decoded.values()),
                   decoded_spawn_schedule_count=sum(row["spawn_schedule_count"] for row in decoded.values()),
                   decoded_effect_count=sum(row["effect_count"] for row in decoded.values()),
                   decoded_landmark_count=sum(row["landmark_count"] for row in decoded.values()))
    _write_json(output, catalog)
    return catalog


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, required=True)
    parser.add_argument("--levels", type=Path, default=ROOT / "RanClient/RAN EP7/data/glogic/level")
    parser.add_argument("--lfs-objects", type=Path)
    parser.add_argument("--fetch", action="store_true", help="fetch only bounded registry + .lev LFS paths")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.fetch:
        print(json.dumps({"hydration": fetch_sources(args.registry, args.levels)}))
    result = build_catalog(args.registry, args.levels, args.out, args.lfs_objects)
    print(json.dumps({key: value for key, value in result.items() if key != "maps"}, indent=2))


if __name__ == "__main__":
    main()
