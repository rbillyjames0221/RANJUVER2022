import base64
import hashlib
import json
from pathlib import Path
import struct
import tempfile
import unittest
import zlib

from RanPort.Converters.bytecrypt import OriginalByteCrypt
from RanPort.Converters.crow_catalog import level_links, reference_index
from RanPort.Converters.crow_data import decode_crows
from RanPort.Converters.crow_preview import placements
from RanPort.Converters.skin_piece import PieceError


class CrowDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads((Path(__file__).parent / "fixtures/crow_source_records.json").read_text())
        cls.cipher = OriginalByteCrypt()
        cls.header = base64.b64decode(cls.fixture["native_header_base64"])
        cls.records = [zlib.decompress(base64.b64decode(r["encrypted_record_zlib_base64"])) for r in cls.fixture["records"]]

    def database(self, records=None):
        records = self.records if records is None else records
        return self.header + self.cipher.encode("CROW", struct.pack("<II", 0x200, len(records))) + b"".join(records)

    def mutate(self, offset, value):
        payload = bytearray(self.cipher.decode("CROW", self.database()[132:]))
        payload[offset:offset + len(value)] = value
        return self.header + self.cipher.encode("CROW", bytes(payload))

    def test_actual_encrypted_source_records(self):
        self.assertEqual(self.cipher.decode("CROW", base64.b64decode(self.fixture["original_payload_prefix_base64"])),
                         struct.pack("<II", 0x200, 1050))
        for expected, record in zip(self.fixture["records"], self.records):
            self.assertEqual(len(record), expected["bytes"])
            self.assertEqual(hashlib.sha256(record).hexdigest(), expected["encrypted_record_sha256"])
            self.assertEqual(hashlib.sha256(self.cipher.decode("CROW", record)).hexdigest(), expected["source_record_sha256"])
        parsed = decode_crows(self.database(), texts={"CN_000_000": "Little Hooligan", "CN_008_003": "Grocery Merchant"})
        monster, vendor = parsed["entries"]
        self.assertEqual((monster["native_id"], monster["kind"], monster["stats"]["hp"]), (0, "monster", 180))
        self.assertEqual(monster["stats"]["level"], 2)
        self.assertEqual(monster["skin_object"], "mob_ch_01.chf")
        self.assertEqual(monster["attacks"][0]["damage"], [8, 17])
        self.assertEqual(monster["attacks"][0]["animation_info"]["division_frames"][0], 3360)
        self.assertEqual(monster["drops"]["quest_item_file"], "q_Lv2.genitem")
        self.assertEqual((vendor["native_id"], vendor["name"], vendor["skin_object"]),
                         (196616, "Grocery Merchant", "npc_mg.chf"))
        self.assertEqual(vendor["action"]["dialogue"], "npc_1_shop1.ntk")
        self.assertEqual(vendor["action"]["sale_files"], ["inven1_0_3.crowsale", "inven1_0_1.crowsale", "inven1_0_2.crowsale"])
        self.assertFalse(parsed["native_simulation_implemented"])

    def test_native_generation_size_is_not_serialized_block_length(self):
        parsed = decode_crows(self.database())
        gen = next(c for c in parsed["entries"][1]["source_chunks"] if c["kind"] == 3)
        self.assertEqual((gen["declared_size"], gen["serialized_bytes"]), (76, 28))
        self.assertEqual(len(parsed["entries"][1]["attacks"]), 10)

    def test_truncation_trailing_and_duplicate_native_id_fail(self):
        for bad in (self.database()[:-1], self.database() + b"x", self.database([self.records[0]] * 2)):
            with self.subTest(length=len(bad)), self.assertRaises(PieceError):
                decode_crows(bad)

    def test_unknown_versions_counts_and_basic_layout_fail(self):
        for offset, value in ((0, struct.pack("<I", 0x201)), (4, struct.pack("<I", 1048577)),
                              (8, struct.pack("<I", 0x102)), (12, struct.pack("<I", 42)),
                              (16, struct.pack("<I", 0x204)), (20, struct.pack("<I", 147)),
                              (24 + 96, b"\x02")):
            with self.subTest(offset=offset), self.assertRaises(PieceError):
                decode_crows(self.mutate(offset, value))

    def test_level_join_preserves_valid_id_zero_and_reports_missing(self):
        catalog = decode_crows(self.database())
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / "world_catalog.json").write_text(json.dumps({"maps": [
                {"native_id": 2, "level": {"path": "school.json"}}]}))
            (path / "school.json").write_text(json.dumps({"source": "school.lev", "source_sha256": "a" * 64,
                "spawn_schedules": [{"native_id": 0}, {"native_id": 196616}, {"native_id": 123456}]}))
            result = level_links(catalog, path)
            self.assertEqual((result["linked"], result["schedules"]), (2, 3))
            self.assertEqual(catalog["entries"][0]["level_uses"][0]["schedule_index"], 0)
            self.assertEqual(result["missing_native_ids"], [{"native_id": 123456, "schedules": 1}])

    def test_native_reference_roots_do_not_cross_resolve_archived_files(self):
        parsed = decode_crows(self.database())
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for folder in ("skinobject", "glogic", "glogic/npctalk", "glogicserver"):
                (root / "data" / folder).mkdir(parents=True, exist_ok=True)
            (root / "data/glogic/npc_1_shop1.ntk").write_bytes(b"wrong root")
            (root / "data/glogic/npctalk/NPC_1_Shop1.ntk").write_bytes(b"correct native root")
            (root / "data/glogicserver/q_Lv2.genitem").write_bytes(b"server content")
            refs = reference_index(root, parsed["entries"])
            dialogue = next(r for r in refs if r["kind"] == "dialogue")
            drop = next(r for r in refs if r["reference"] == "q_Lv2.genitem")
            self.assertEqual(dialogue["path"], "data/glogic/npctalk/NPC_1_Shop1.ntk")
            self.assertEqual(drop["path"], "data/glogicserver/q_Lv2.genitem")
            self.assertFalse(drop["content_decoded"])

    def test_placements_keep_source_order_and_report_bound_omissions(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / "world_catalog.json").write_text(json.dumps({"maps": [
                {"native_id": 2, "level": {"path": "school.json"}}]}))
            schedules = [dict(native_id=0 if i != 1 else 999, position=[i, 3, -4], rotation=[0.2, 0.3, 0.4],
                              scale=[1, 2, 3], random_positions=True, days_of_week=[False] * 7,
                              actions=[dict(kind="move", position=[i + 1, 3, -4])]) for i in range(67)]
            (path / "school.json").write_text(json.dumps({"source": "school.lev", "source_sha256": "a" * 64,
                                                         "spawn_schedules": schedules}))
            result = placements(path, (0, 196616))
            row = result["maps"][0]
            self.assertEqual((row["available_schedules"], row["exported_schedules"], row["omitted_schedules"]), (66, 64, 2))
            self.assertEqual([r["schedule_index"] for r in row["schedules"][:3]], [0, 2, 3])
            self.assertEqual(row["schedules"][0]["rotation"], [0.2, 0.3, 0.4])
            self.assertEqual(row["schedules"][0]["scale"], [1, 2, 3])
            self.assertEqual(row["schedules"][0]["actions"], schedules[0]["actions"])
            self.assertFalse(result["native_simulation_implemented"])


if __name__ == "__main__":
    unittest.main()
