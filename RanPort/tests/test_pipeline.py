"""File-level coverage, pointer handling and conservative import fixtures."""
from __future__ import annotations

import json
import pathlib
import tempfile
import unittest

from RanPort.Converters.pipeline import classify, convert, inventory, verify_catalog


PNG = b"\x89PNG\r\n\x1a\n" + b"fake png payload: byte-staging only"
LFS = (b"version https://git-lfs.github.com/spec/v1\n"
       + b"oid sha256:" + b"a" * 64 + b"\nsize 4567\n")


class PipelineTests(unittest.TestCase):
    def test_classification(self):
        self.assertEqual(classify(pathlib.Path("CFG/[1].ServerSession.cfg")), "SERVER_CFG")
        self.assertEqual(classify(pathlib.Path("Database/Data.bak")), "DATABASE")
        self.assertEqual(classify(pathlib.Path("RAN EP7/data/animation/a.bin")), "ANIMATION")
        self.assertEqual(classify(pathlib.Path("RAN EP7/textures/gui/a.dds")), "TEXTURE")
        self.assertEqual(classify(pathlib.Path("RAN EP7/Hackshield/a.dll")), "LEGACY_ANTICHEAT")

    def test_pointer_and_safe_staging(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = pathlib.Path(tmp)
            root, out = base / "RanClient", base / "RanGodot" / "generated"
            tex = root / "RAN EP7" / "textures" / "gui"
            tex.mkdir(parents=True)
            (tex / "actual.png").write_bytes(PNG)
            (tex / "missing.dds").write_bytes(LFS)
            db = root / "Database"
            db.mkdir()
            (db / "seed.sql").write_bytes(b"NOT_FOR_CLIENT")
            i = inventory(root)
            self.assertEqual(i["total_files"], 3)
            self.assertEqual(i["pointer_count"], 1)
            self.assertEqual(i["lfs_declared_bytes"], 4567)
            catalog = convert(root, out)
            self.assertEqual(catalog["files_visited"], 3)
            self.assertEqual(len(catalog["assets"]), 1)
            self.assertEqual(catalog["state_counts"]["POINTER_BLOCKED"], 1)
            self.assertEqual(catalog["state_counts"]["EXCLUDED_UNVERIFIED"], 1)
            self.assertEqual((out / "assets" / "textures" / "gui" / "actual.png").read_bytes(), PNG)
            self.assertNotIn(b"NOT_FOR_CLIENT", (out / "asset_catalog.json").read_bytes())
            self.assertTrue(verify_catalog(out)["ok"])
            (out / "assets" / "textures" / "gui" / "actual.png").write_bytes(b"changed")
            self.assertFalse(verify_catalog(out)["ok"])

    def test_bounded_batch_does_not_hide_lfs_pointers(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = pathlib.Path(tmp)
            root, out = base / "RanClient", base / "out"
            tex = root / "RAN EP7" / "textures"
            tex.mkdir(parents=True)
            (tex / "00_missing.dds").write_bytes(LFS)
            (tex / "01_actual.png").write_bytes(PNG)
            (tex / "02_deferred.png").write_bytes(PNG)
            result = convert(root, out, max_conversions=1)
            self.assertEqual(result["files_visited"], 3)
            self.assertEqual(result["state_counts"]["POINTER_BLOCKED"], 1)
            self.assertEqual(result["state_counts"]["STAGED_UNVERIFIED"], 1)
            self.assertEqual(result["state_counts"]["DEFERRED_BATCH"], 1)

    def test_native_x_rest_ir_is_separate_from_skinning_and_hash_checked(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = pathlib.Path(temp)
            root, out = folder / "RanClient", folder / "RanGodot" / "generated"
            skeleton = root / "RAN EP7" / "data" / "skeleton"
            skeleton.mkdir(parents=True)
            identity = "1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1;;"
            (skeleton / "tiny.x").write_bytes(
                ("xof 0303txt 0032Frame root { FrameTransformMatrix { " +
                 identity + " } }").encode("ascii"))
            (skeleton / "not_hydrated.x").write_bytes(LFS)
            catalog = convert(root, out, allow_rig_ir=True)
            self.assertEqual(catalog["files_visited"], 2)
            self.assertEqual(len(catalog["rigs"]), 1)
            self.assertEqual(catalog["rigs"][0]["frame_count"], 1)
            self.assertFalse(catalog["rigs"][0]["parity_verified"])
            self.assertEqual(catalog["state_counts"]["POINTER_BLOCKED"], 1)
            self.assertEqual(catalog["state_counts"]["FRAME_HIERARCHY_EXTRACTED_UNVERIFIED"], 1)
            self.assertTrue(verify_catalog(out)["ok"])
            ir = out / "rigs" / "tiny.rig.json"
            ir.write_text(ir.read_text(encoding="utf-8") + " ", encoding="utf-8")
            self.assertFalse(verify_catalog(out)["ok"])

    def test_no_output_inside_legacy_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp) / "RanClient"
            root.mkdir()
            with self.assertRaisesRegex(ValueError, "inside immutable"):
                convert(root, root / "generated")


if __name__ == "__main__":
    unittest.main()
