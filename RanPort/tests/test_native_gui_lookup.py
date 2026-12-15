"""Native TextureManager/CFileFind filename rules, including real item aliases."""
from collections import Counter
import hashlib
from pathlib import Path
import subprocess
import tempfile
import unittest

from RanPort.Converters.corpus import source_for
from RanPort.Converters.game_catalog import gui_source
from RanPort.Converters.game_data import decode_items


REPO = Path(__file__).resolve().parents[2]
CLIENT = REPO / "RanClient/RAN EP7"
ALIASES = {
    "oem001.dds.dds": (Path("textures/gui/oem001.dds"), 3),
    "summer_2019.dds": (Path("textures/gui/yogasummer_2019.dds"), 25),
}


def put(root, name, data=b"native image"):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


class NativeGUILookup(unittest.TestCase):
    def test_mtf_precedes_plain_exact_name_across_supported_roots(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            put(root, "textures/gui/icon.dds", b"plain")
            packed = put(root, "data/textures/gui/ICON.MTF", b"packed")
            proof = {}
            self.assertEqual(gui_source(root, "Icon.dds", provenance=proof), packed.relative_to(root))
            self.assertEqual(proof["method"], "NATIVE_MTF_PRIORITY")
            self.assertEqual(proof["matched_filename"], "icon.mtf")

    def test_exact_name_precedes_native_substring_fallback(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            exact = put(root, "textures/gui/ICON.dds")
            put(root, "textures/gui/old_icon.dds")
            proof = {}
            self.assertEqual(gui_source(root, "icon.DDS", provenance=proof), exact.relative_to(root))
            self.assertEqual(proof["method"], "EXACT_FILENAME")
            self.assertIsNone(gui_source(root, "icon"))

    def test_native_last_extension_strip_and_substring_are_not_stem_guessing(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for reference, (relative, _count) in ALIASES.items():
                put(root, relative)
                proof = {}
                self.assertEqual(gui_source(root, reference.upper(), provenance=proof), relative)
                self.assertEqual(proof["method"], "NATIVE_FILENAME_SUBSTRING_FALLBACK")
                self.assertEqual(proof["selected"], relative.as_posix())
                self.assertEqual(proof["candidates"], [relative.as_posix()])

    def test_ambiguous_filename_fallback_never_uses_directory_order(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            put(root, "textures/gui/one_icon.dds")
            put(root, "textures/gui/two_icon.dds")
            with self.assertRaisesRegex(ValueError, "Ambiguous native GUI filename fallback"):
                gui_source(root, "icon.png")

    def test_duplicate_paths_need_identical_bytes_or_lfs_identity(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            data = b"one original image"
            a = put(root, "textures/gui/icon.dds", data)
            b = put(root, "data/textures/gui/ICON.dds", data)
            proof = {}
            self.assertIn(gui_source(root, "icon.dds", provenance=proof), (a.relative_to(root), b.relative_to(root)))
            self.assertEqual(proof["equivalent_sources"], {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)})
            self.assertEqual(len(proof["candidates"]), 2)
            b.write_text("version https://git-lfs.github.com/spec/v1\noid sha256:"
                         + hashlib.sha256(data).hexdigest() + f"\nsize {len(data)}\n")
            self.assertIsNotNone(gui_source(root, "icon.dds"))
            b.write_bytes(b"different source image")
            with self.assertRaisesRegex(ValueError, "Ambiguous native GUI atlas"):
                gui_source(root, "icon.dds")

    def test_ambiguous_packed_image_cannot_fall_back_to_plain_file(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            put(root, "textures/gui/icon.dds")
            put(root, "textures/gui/icon.mtf", b"packed first")
            put(root, "data/textures/gui/icon.mtf", b"packed second")
            with self.assertRaisesRegex(ValueError, "Ambiguous native GUI atlas"):
                gui_source(root, "icon.dds")

    def test_path_and_symlink_inputs_are_not_native_filenames(self):
        with tempfile.TemporaryDirectory() as folder, tempfile.TemporaryDirectory() as outside:
            root = Path(folder)
            source = put(root, "textures/gui/icon.dds")
            source.unlink()
            secret = put(Path(outside), "icon.dds")
            source.symlink_to(secret)
            self.assertIsNone(gui_source(root, "icon.dds"))
            for bad in ("", ".", "..", "../icon.dds", "gui/icon.dds", "gui\\icon.dds",
                        "/icon.dds", "C:icon.dds", "icon*.dds", "icon\0.dds"):
                with self.subTest(reference=bad):
                    self.assertIsNone(gui_source(root, bad))

    def test_original_repository_contains_both_source_proven_aliases(self):
        for reference, (relative, _count) in ALIASES.items():
            with self.subTest(reference=reference):
                proof = {}
                self.assertEqual(gui_source(CLIENT, reference, provenance=proof), relative)
                self.assertEqual(proof["method"], "NATIVE_FILENAME_SUBSTRING_FALLBACK")

    def test_original_28_affected_records_when_lfs_object_is_available(self):
        common = Path(subprocess.check_output(["git", "rev-parse", "--git-common-dir"], cwd=REPO, text=True).strip())
        if not common.is_absolute():
            common = REPO / common
        source, _sha, _pointer = source_for(CLIENT, Path("data/glogic/Item.isf"), None, common / "lfs/objects")
        if source is None:
            self.skipTest("Original Item.isf LFS object is not installed")
        rows = decode_items(source.read_bytes())["items"]
        affected = Counter(row["inventory_file"] for row in rows if row["inventory_file"] in ALIASES)
        self.assertEqual(affected, Counter({name: count for name, (_path, count) in ALIASES.items()}))
        self.assertEqual(sum(affected.values()), 28)


if __name__ == "__main__":
    unittest.main()
