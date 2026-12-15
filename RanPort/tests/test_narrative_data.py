import base64
import copy
import hashlib
import json
from pathlib import Path
import struct
import tempfile
import unittest
import zlib

from RanPort.Converters.bytecrypt import OriginalByteCrypt
from RanPort.Converters.dialogue_data import decode_dialogue
from RanPort.Converters.narrative_catalog import bind_registry, cross_references, stage
from RanPort.Converters.quest_data import decode_quest, decode_quest_registry
from RanPort.Converters.skin_piece import PieceError


class NarrativeDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads((Path(__file__).parent / "fixtures/narrative_source_files.json").read_text())
        cls.raw = {Path(row["source"]).name.casefold(): zlib.decompress(base64.b64decode(row["source_zlib_base64"]))
                   for row in cls.fixture["files"]}
        cls.cipher = OriginalByteCrypt()

    def quest(self, name="00001s.qst"):
        return decode_quest(self.raw[name], "data/glogic/quest/" + name, self.cipher)

    def dialogue(self, name="npc_1_shop1.ntk"):
        return decode_dialogue(self.raw[name], "data/glogic/npctalk/" + name, self.cipher)

    def mutate(self, name, offset, value):
        raw = self.raw[name]
        header, mode = (132, "OLD") if name.endswith(".qst") else (134, "NPCTALK")
        payload = bytearray(self.cipher.decode(mode, raw[header:]))
        payload[offset:offset + len(value)] = value
        return raw[:header] + self.cipher.encode(mode, bytes(payload))

    def test_exact_original_file_hashes_and_all_supplied_quest_versions(self):
        versions = set()
        for row in self.fixture["files"]:
            raw = self.raw[Path(row["source"]).name.casefold()]
            self.assertEqual(len(raw), row["bytes"])
            self.assertEqual(hashlib.sha256(raw).hexdigest(), row["sha256"])
            if row["source"].endswith(".qst"):
                decoded = decode_quest(raw, row["source"], self.cipher)
                versions.add(decoded["version"])
                self.assertEqual(decoded["source_sha256"], row["sha256"])
                self.assertFalse(decoded["native_simulation_implemented"])
        self.assertEqual(versions, {1, 5, 8, 9, 0x10, 0x11, 0x12, 0x14, 0x15, 0x16, 0x201, 0x202})

    def test_original_registration_objectives_and_reward_bytes(self):
        quest = self.quest()
        self.assertEqual(quest["title"], "Student's Registration ")
        self.assertEqual(len(quest["steps"]), 6)
        self.assertEqual((quest["start"]["class_mask"], quest["start"]["level"]), (65, 2))
        self.assertEqual(quest["steps"][3]["talk"]["crow_id"], 196616)
        self.assertEqual((quest["rewards"]["experience"], quest["rewards"]["money"]), (200, 0))
        reward = quest["rewards"]["items"][0]
        self.assertEqual((reward["native_id"], reward["quantity"], reward["native_layout"]), (4, 20, "current"))
        self.assertEqual((reward["native_fields"]["wColor1"], reward["native_fields"]["wColor2"]), (32767, 32767))
        self.assertEqual(len(bytes.fromhex(reward["raw_hex"])), 72)
        old = self.quest("00013s.qst")["rewards"]["items"][0]
        self.assertEqual((old["native_id"], old["quantity"], len(bytes.fromhex(old["raw_hex"]))), (262252, 1, 40))
        legacy = self.quest("00740.qst")["rewards"]["items"][0]
        self.assertEqual((legacy["native_id"], legacy["quantity"], len(bytes.fromhex(legacy["raw_hex"]))), (3473473, 1, 80))
        self.assertIn("dwColor1", legacy["native_fields"])
        # Raw Korean defaults remain preserved; choosing the original ANSI
        # locale is a separate localization question, not a binary decode.
        self.assertTrue(quest["non_ascii_strings"])

    def test_registry_native_zero_case_matching_and_first_insert_policy(self):
        registry = decode_quest_registry(self.raw["quest.lst"])
        self.assertEqual(len(registry["entries"]), 722)
        self.assertEqual((registry["entries"][0]["native_id"], registry["entries"][0]["file"]), (0, "00001S.qst"))
        quest = self.quest()
        effective, missing = bind_registry([quest], registry)
        self.assertIs(effective[0], quest)
        self.assertEqual(quest["native_ids"], [0])
        self.assertEqual(len(missing), 721)
        duplicate = decode_quest_registry(b"QUEST 0 a.qst\nQUEST 0 b.qst\n")
        self.assertEqual([r["effective"] for r in duplicate["entries"]], [True, False])
        self.assertEqual(duplicate["duplicate_native_ids"], [0])
        with self.assertRaises(PieceError):
            decode_quest_registry(b"QUEST 0 ../outside.qst\n")

    def test_original_dialogue_graph_order_conditions_and_known_gap(self):
        dialogue = self.dialogue()
        self.assertEqual((dialogue["counts"]["pages"], dialogue["counts"]["cases"], dialogue["counts"]["talks"]), (36, 36, 147))
        first = dialogue["pages"][0]["cases"][0]
        self.assertEqual(first["text"], "Welcome")
        self.assertEqual((first["talks"][0]["text"], first["talks"][0]["action_number"], first["talks"][0]["global_id"]),
                         ("Item trading", 1, 0))
        start = next(t for t in first["talks"] if t["native_id"] == 66)
        self.assertEqual((start["action"], start["quest_start_ids"][0]), (3, 27))
        self.assertEqual(first["condition"]["class_mask"], 4095)
        ordered = [t["global_id"] for p in sorted(dialogue["pages"], key=lambda p: p["native_id"])
                   for case in p["cases"] for t in sorted(case["talks"], key=lambda t: t["native_id"])]
        self.assertEqual(ordered, list(range(147)))
        medic = self.dialogue("npc_3_medic_1.ntk")
        self.assertIn(dict(page_id=3, case_index=0, talk_id=1, target=12), medic["missing_page_references"])
        self.assertFalse(dialogue["native_simulation_implemented"])

    def test_uninitialized_commission_byte_is_not_enabled(self):
        cap = self.dialogue("cap.ntk")
        self.assertIsNone(cap["features"]["commission"])
        self.assertEqual(cap["invalid_feature_flags"], [dict(feature="commission", payload_offset=10, raw_value=118)])
        self.assertEqual(cap["pages"][0]["cases"][0]["talks"][0]["action_number"], 30)

    def test_truncation_trailing_unknown_versions_and_excessive_counts_rejected(self):
        for name, decode in (("00001s.qst", decode_quest), ("cap.ntk", decode_dialogue)):
            for raw in (self.raw[name][:-1], self.raw[name] + b"x"):
                with self.subTest(name=name, size=len(raw)), self.assertRaises(PieceError):
                    decode(raw, cipher=self.cipher)
        for raw in (self.mutate("00001s.qst", 0, struct.pack("<I", 0x777)),):
            with self.assertRaises(PieceError):
                decode_quest(raw, cipher=self.cipher)
        bad_version = self.raw["cap.ntk"][:132] + struct.pack("<H", 0x999) + self.raw["cap.ntk"][134:]
        for raw in (bad_version, self.mutate("cap.ntk", 21, struct.pack("<I", 65537))):
            with self.assertRaises(PieceError):
                decode_dialogue(raw, cipher=self.cipher)
        payload = self.cipher.decode("OLD", self.raw["00001s.qst"][132:])
        start = payload.index(struct.pack("<II", 3, 26))
        with self.assertRaises(PieceError):
            decode_quest(self.mutate("00001s.qst", start + 4, struct.pack("<I", 25)), cipher=self.cipher)

    def test_duplicate_dialogue_identity_rejected_and_native_zero_retained(self):
        raw = self.raw["cap.ntk"]
        plain = self.cipher.decode("NPCTALK", raw[134:])
        self.assertEqual(struct.unpack_from("<I", plain, 21)[0], 1)
        twice = plain[:21] + struct.pack("<I", 2) + plain[25:] * 2
        with self.assertRaises(PieceError):
            decode_dialogue(raw[:134] + self.cipher.encode("NPCTALK", twice), cipher=self.cipher)
        zero = decode_dialogue(self.mutate("cap.ntk", 27, struct.pack("<I", 0)), cipher=self.cipher)
        self.assertEqual(zero["pages"][0]["native_id"], 0)

    def test_cross_reference_missing_catalog_is_distinct_from_missing_target(self):
        quest, dialogue = self.quest(), self.dialogue("cap.ntk")
        registry = decode_quest_registry(b"QUEST 0 00001S.qst\n")
        # A source ID of zero must join. This is a deliberate reference
        # mutation on actual decoded data, not fabricated quest content.
        quest["steps"][0]["kill"]["crow_id"] = 0
        dialogue["pages"][0]["cases"][0]["condition"]["quest_id"] = 0
        dialogue["pages"][0]["cases"][0]["condition"]["quest_step"] = 999
        gaps = cross_references([quest], [dialogue], registry, {"crow": {0: {"native_id": 0, "name": "Little Hooligan"}}})
        self.assertTrue(any(r["kind"] == "crow" and r["native_id"] == 0 and r["status"] == "RESOLVED" for r in quest["references"]))
        self.assertTrue(any(r["kind"] == "item" and r["status"] == "CATALOG_NOT_AVAILABLE" for r in quest["references"]))
        self.assertTrue(any(r["native_id"] == 0 and r["status"] == "QUEST_STEP_OUT_OF_RANGE" for r in gaps["unresolved_targets"]))

    def test_byte_identical_source_files_keep_independent_registry_bindings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, output = Path(tmp) / "client", Path(tmp) / "generated"
            quest_dir, dialogue_dir = root / "data/glogic/quest", root / "data/glogic/npctalk"
            quest_dir.mkdir(parents=True)
            dialogue_dir.mkdir(parents=True)
            for name in ("a.qst", "b.qst"):
                (quest_dir / name).write_bytes(self.raw["00001s.qst"])
            (quest_dir / "quest.lst").write_bytes(b"QUEST 0 a.qst\nQUEST 1 b.qst\n")
            (dialogue_dir / "cap.ntk").write_bytes(self.raw["cap.ntk"])
            stage(root, output)
            entries = json.loads((output / "quest_catalog.json").read_text())["entries"]
            self.assertNotEqual(entries[0]["data"], entries[1]["data"])
            self.assertEqual([json.loads((output / row["data"]).read_text())["native_ids"] for row in entries], [[0], [1]])
            self.assertEqual((quest_dir / "a.qst").read_bytes(), self.raw["00001s.qst"])


if __name__ == "__main__":
    unittest.main()
