"""Native serializer field widths, ordering, bounds and local LFS verification."""
import hashlib
import json
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch

from RanPort.Converters.bytecrypt import OriginalByteCrypt
from RanPort.Converters.world_catalog import (
    BASE_FLAGS, EXTRA_FLAGS, MOVE_FLAGS, WorldCatalogError, build_catalog,
    decode_level, decode_map_registry, decode_mst, fetch_sources, read_native, safe_reference,
)


def u32(value):
    return struct.pack("<I", value)


def string(value):
    raw = value.encode("ascii") + b"\0"
    return u32(len(raw)) + raw


def block(value):
    return u32(len(value)) + value


def serial(magic, body, mode):
    return magic.ljust(128, b"\0") + u32(0x200) + OriginalByteCrypt().encode(mode, body)


def registry_body(level="Fixture.LEV", record_version=0x203):
    flags = {name: (index % 2 == 0) for index, name in enumerate(BASE_FLAGS)}
    body = u32(1) + u32(record_version) + b"\1" + string(level)
    body += struct.pack("<HHI", 12, 7, 2)
    body += bytes(int(flags[name]) for name in BASE_FLAGS)
    body += string("Fixture Map") + string("fixture.ogg") + string("loading.dds")
    body += bytes([1, 0, 1, 0, 1, 0, 1, 0, 1, 0])
    if record_version >= 0x201:
        body += bytes([0, 1, 0, 1])
    if record_version >= 0x202:
        body += b"\1"
    if record_version >= 0x203:
        body += b"\0"
    return body


def registry(level="Fixture.LEV", record_version=0x203):
    return serial(b"GLMAPS_LIST", registry_body(level, record_version), "MAPSLIST")


def spawn_record(version=0x201):
    body = u32(3 | (7 << 16)) + b"npc fixture".ljust(65, b"\0") + bytes([1, 0, 1, 0, 1, 0, 1])
    body += struct.pack("<fii9f", 30.0, 8, 15, 100, 20, -30, 0, 1, 0, 1, 1, 1)
    body += u32(1) + u32(0x100) + u32(16) + struct.pack("<I3f", 0, 200, 30, -40) + u32(0)
    body += u32(1) + string("native group") + u32(1) + struct.pack("<HHI3f", 1, 20, 1, 120, 22, -32)
    body += u32(9) + string("fixture bus")
    if version == 0x201:
        body += struct.pack("<iiI", -1, 2, 3)
    return u32(version) + block(body)


def gate_record(bad_declared=False, nan=False):
    prop = bytearray(120)
    prop[:5] = b"gate\0"
    struct.pack_into("<5I", prop, 68, 9, 3, 1, 10 | (2 << 16), 1)
    struct.pack_into("<8f", prop, 88, 1, 2, -10, 0, -20, 30, 40, 50)
    point = struct.pack("<3f", float("nan") if nan else 10, 20, -30)
    return u32(0x101) + u32(136 if not bad_declared else 132) + prop + point


def level_body(bad_gate=False, nan_gate=False, spawn_version=0x201, placements=False):
    head = string("Fixture Map") + string("native-world.WLD") + struct.pack("<II", 4, 2)
    requirements = struct.pack("<IHHIIII IiIi?IIII", 0, 10, 99,
                               0xffffffff, 0xffffffff, 0, 100, 1, -3, 4, 10, True, 2, 3, 100, 200)
    schedules = u32(0x100) + block(u32(1) + spawn_record(spawn_version) + u32(0))
    gates = u32(1) + gate_record(bad_gate, nan_gate) + u32(0)
    etc = bytes([1, 1, 1, 0, 0, 1]) + struct.pack("<9fiiI i5f", 1, 2, 3, 4, 500, 1, 30, 40, 50,
                                                               60, 5, 1, 2, 3, 9, 8, 1, 2)
    effects, marks = b"", b""
    if placements:
        matrix = (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 10, 20, -30, 1)
        effects = (u32(0x103) + u32(357) + struct.pack("<2f", 1, 2)
                   + b"effect.egp".ljust(260, b"\0") + b"fixture effect".ljust(33, b"\0")
                   + struct.pack("<16f", *matrix) + u32(0))
        marks = (u32(1) + string("native landmark")
                 + struct.pack("<15f", 10, 20, -30, 0, 1, 0, 1, 1, 1, 30, 40, 50, -10, 0, -20) + u32(0))
    return (u32(0x102) + block(head) + u32(0x200) + block(requirements)
            + block(schedules) + block(gates) + u32(int(placements)) + block(effects) + u32(int(placements)) + block(marks)
            + u32(0x200) + block(etc))


def level(**kwargs):
    return serial(b"glmap", level_body(**kwargs), "LEVEL_NEW")


class WorldCatalogTests(unittest.TestCase):
    def test_corpus_dispatch_only_claims_supported_mst_magic(self):
        from RanPort.Converters.corpus import DECODERS
        self.assertIs(DECODERS[("GAME_DATA", ".mst")], decode_mst)
        self.assertIs(DECODERS[("LEVEL", ".lev")], decode_level)
        self.assertEqual(decode_mst(b"other native .mst file")["status"], "UNSUPPORTED_MST_MAGIC")
        self.assertEqual(decode_mst(registry())["entry_count"], 1)

    def test_registry_bool_width_ids_and_runtime_commission_inversion(self):
        result = decode_map_registry(registry(), "fixture.mst")
        self.assertEqual((result["entry_count"], result["used_count"]), (1, 1))
        row = result["maps"][0]
        self.assertEqual(row["native_id"], 12 | (7 << 16))
        self.assertEqual(row["name"], "Fixture Map")
        self.assertEqual(row["field_server_id"], 2)
        self.assertFalse(row["serialized_flags"]["commission"])
        self.assertTrue(row["runtime_flags"]["commission"])
        self.assertTrue(row["runtime_flags"]["block_friend_card"])
        self.assertFalse(row["runtime_flags"]["block_hp_potion"])
        self.assertEqual(len(row["serialized_flags"]), len(BASE_FLAGS) + len(EXTRA_FLAGS) + len(MOVE_FLAGS) + 2)
        self.assertFalse(result["original_runtime_parity_verified"])

    def test_older_registry_has_only_its_serialized_fields(self):
        result = decode_map_registry(registry(record_version=0x200))
        flags = result["maps"][0]["serialized_flags"]
        self.assertIn("party_sparring", flags)
        self.assertNotIn("block_taxi", flags)

    def test_level_decodes_real_serializer_order_and_gate_padding(self):
        result = decode_level(level())
        self.assertEqual(result["head"]["world_file"], "native-world.WLD")
        self.assertEqual(result["requirements"]["level"], 10)
        self.assertEqual(result["requirements"]["brightness"], -3)
        gate = result["gates"][0]
        self.assertEqual(gate["gate_id"], 9)
        self.assertEqual((gate["target_main_id"], gate["target_sub_id"]), (10, 2))
        self.assertEqual(gate["minimum"], [-10, 0, -20])
        self.assertEqual(gate["spawn_positions"], [[10, 20, -30]])
        spawn = result["spawn_schedules"][0]
        self.assertEqual(spawn["native_id"], 3 | (7 << 16))
        self.assertEqual(spawn["position"], [100, 20, -30])
        self.assertEqual(spawn["actions"], [{"kind": "move", "position": [200, 30, -40]}])
        self.assertEqual(spawn["player_regen_gate"], 9)
        self.assertEqual(spawn["unknown_native_fields"], {"extra_1": -1, "extra_2": 2, "extra_unsigned": 3})
        self.assertEqual(result["etc_functions"]["land_effects"][0]["minimum"], [1, 2])
        self.assertEqual(result["etc_functions"]["land_effects"][0]["maximum"], [9, 8])
        self.assertEqual(result["unsupported_spawn_count"], 0)

    def test_effect_and_landmark_placements_preserve_native_transforms(self):
        result = decode_level(level(placements=True))
        self.assertEqual((result["effect_count"], result["landmark_count"]), (1, 1))
        effect = result["land_effects"][0]
        self.assertEqual(effect["reference"], "effect.egp")
        self.assertEqual(effect["native_values"], [1, 2])
        self.assertEqual(effect["position"], [10, 20, -30])
        self.assertEqual(result["landmarks"][0]["text"], "native landmark")
        self.assertEqual(result["landmarks"][0]["minimum"], [-10, 0, -20])

    def test_all_truncated_registry_and_level_prefixes_fail(self):
        for decoder, raw in ((decode_map_registry, registry()), (decode_level, level())):
            for length in range(len(raw)):
                with self.subTest(decoder=decoder.__name__, length=length):
                    with self.assertRaises(WorldCatalogError):
                        decoder(raw[:length])
            with self.assertRaises(WorldCatalogError):
                decoder(raw + b"\0")

    def test_native_limits_bad_bool_block_size_and_nan(self):
        bad = bytearray(registry_body())
        bad[8] = 2
        with self.assertRaises(WorldCatalogError):
            decode_map_registry(serial(b"GLMAPS_LIST", bad, "MAPSLIST"))
        with self.assertRaises(WorldCatalogError):
            decode_map_registry(serial(b"GLMAPS_LIST", u32(1001), "MAPSLIST"))
        with self.assertRaises(WorldCatalogError):
            decode_level(level(bad_gate=True))
        with self.assertRaises(WorldCatalogError):
            decode_level(level(nan_gate=True))
        with self.assertRaises(WorldCatalogError):
            decode_level(LFS_PREFIX)

    def test_unknown_spawn_version_is_explicit_bounded_partial(self):
        result = decode_level(level(spawn_version=0x999))
        self.assertEqual(result["unsupported_spawn_count"], 1)
        self.assertEqual(result["status"], "NATIVE_LEVEL_PARTIAL_SPAWNS_UNSUPPORTED")
        self.assertNotIn("position", result["spawn_schedules"][0])
        self.assertEqual(result["gate_count"], 1)

    def test_lfs_objects_require_declared_size_and_sha256(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            raw = registry()
            oid = hashlib.sha256(raw).hexdigest()
            pointer = root / "map.mst"
            pointer.write_text(f"version https://git-lfs.github.com/spec/v1\noid sha256:{oid}\nsize {len(raw)}\n")
            objects = root / "objects"
            target = objects / oid[:2] / oid[2:4] / oid
            target.parent.mkdir(parents=True)
            with self.assertRaisesRegex(WorldCatalogError, "UNAVAILABLE"):
                read_native(pointer, objects)
            target.write_bytes(raw)
            self.assertEqual(read_native(pointer, objects), raw)
            target.write_bytes(bytes([raw[0] ^ 1]) + raw[1:])
            with self.assertRaisesRegex(WorldCatalogError, "HASH_MISMATCH"):
                read_native(pointer, objects)

    def test_casefold_catalog_separate_level_details_and_missing_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / "levels"
            folder.mkdir()
            (folder / "fixture.lev").write_bytes(level())
            source = root / "maps.mst"
            source.write_bytes(registry())
            output = root / "output/world_catalog.json"
            result = build_catalog(source, folder, output)
            self.assertEqual(result["unique_decoded_levels"], 1)
            self.assertEqual(result["decoded_spawn_schedule_count"], 1)
            row = result["maps"][0]
            self.assertEqual(row["world_file"], "native-world.WLD")
            details = json.loads((output.parent / row["level"]["path"]).read_text())
            self.assertEqual(details["spawn_schedule_count"], 1)
            (folder / "fixture.lev").unlink()
            result = build_catalog(source, folder, output)
            self.assertEqual(result["maps"][0]["level"]["reason"], "LEVEL_FILE_MISSING")

    def test_reference_traversal_is_not_resolved(self):
        for value in ("../bad.lev", "/tmp/bad.lev", "C:\\bad.lev", "sub/../bad.lev", ""):
            with self.subTest(value=value), self.assertRaises(WorldCatalogError):
                safe_reference(value)
        self.assertEqual(safe_reference("sub\\ok.lev"), "sub/ok.lev")

    def test_fetch_budget_rejects_large_inventory_before_network_download(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "map.mst"
            source.write_bytes(registry())
            folder = root / "level"
            folder.mkdir()
            for i in range(3):
                oid = str(i) * 64
                (folder / f"large{i}.lev").write_text(
                    f"version https://git-lfs.github.com/spec/v1\noid sha256:{oid}\nsize {12 * 1024 * 1024}\n")
            with patch("RanPort.Converters.world_catalog.subprocess.check_output", return_value=str(root)), \
                    patch("RanPort.Converters.world_catalog.subprocess.run") as download:
                with self.assertRaisesRegex(WorldCatalogError, "32 MiB budget"):
                    fetch_sources(source, folder)
                download.assert_not_called()


LFS_PREFIX = b"version https://git-lfs.github.com/spec/v1\n"

if __name__ == "__main__":
    unittest.main()
