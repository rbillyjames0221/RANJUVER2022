"""Safety/consistency fixtures for developer-only content packs."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("dev_pack", ROOT / "tools/dev_pack.py")
assert spec and spec.loader
pack = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pack)


class DevPackTests(unittest.TestCase):
    def test_build_and_verify(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = root / "converted"
            output = root / "artifacts"
            (data / "map").mkdir(parents=True)
            (data / "map" / "school.json").write_text(
                '{"schema":"ran-mobile-data"}', encoding="utf-8")
            (data / "map" / "school.png").write_bytes(b"fixture-not-an-image")
            a = pack.build_pack(data, output, "school-test")
            self.assertEqual("UNSIGNED_DEV_ONLY_RELEASE_BLOCKED", a["status"])
            self.assertEqual(2, pack.verify_pack(output / a["pack"]["filename"],
                                                   output / (a["pack"]["sha256"] + ".json")))
            b = pack.build_pack(data, output, "school-test")
            self.assertEqual(a["pack"]["sha256"], b["pack"]["sha256"])

    def test_refuses_original_executables(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "converted"
            src.mkdir()
            (src / "client.dll").write_bytes(b"PE")
            with self.assertRaises(ValueError):
                pack.input_files(src)

    def test_refuses_lfs_pointer(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "converted"
            src.mkdir()
            (src / "mesh.glb").write_bytes(
                b"version https://git-lfs.github.com/spec/v1\n"
                b"oid sha256:does-not-matter\nsize 999\n")
            with self.assertRaises(ValueError):
                pack.input_files(src)

    def test_refuses_nested_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "converted"
            src.mkdir()
            (src / "record.json").write_text("{}")
            with self.assertRaises(ValueError):
                pack.build_pack(src, src / "packs", "test")


if __name__ == "__main__":
    unittest.main()
