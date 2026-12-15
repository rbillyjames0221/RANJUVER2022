from pathlib import Path
import tempfile
import unittest

from RanPort.Converters.texture_material import TextureError, TextureResolver, uniform_image_evidence


class TextureResolution(unittest.TestCase):
    def test_case_paths_fallback_and_ambiguity(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            a = root / "textures/world/A.dds"
            a.parent.mkdir(parents=True)
            a.write_bytes(b"original")
            b = root / "data/textures/gui/A.dds"
            b.parent.mkdir(parents=True)
            b.write_bytes(b"duplicate")
            packed = root / "textures/world/B.mtf"
            packed.write_bytes(b"packed")
            resolver = TextureResolver(root)
            self.assertEqual(resolver.resolve("WORLD\\a.DDS"), a)
            self.assertEqual(resolver.resolve("b.dds"), packed)
            with self.assertRaisesRegex(TextureError, "ambiguous"):
                resolver.resolve("a.dds")
            for bad in ("", "../a.dds", "/world/a.dds", "world//a.dds", "C:/a.dds", "a\0.dds"):
                with self.subTest(reference=bad), self.assertRaises(TextureError):
                    resolver.resolve(bad)

    def test_input_symlink_replacement_cannot_escape(self):
        with tempfile.TemporaryDirectory() as folder, tempfile.TemporaryDirectory() as outside:
            root = Path(folder)
            path = root / "textures/a.dds"
            path.parent.mkdir()
            path.write_bytes(b"original")
            secret = Path(outside) / "a.dds"
            secret.write_bytes(b"outside")
            resolver = TextureResolver(root)
            path.unlink()
            path.symlink_to(secret)
            with self.assertRaisesRegex(TextureError, "escaped"):
                resolver.resolve("a.dds")

    def test_duplicate_equivalence_requires_exact_original_bytes(self):
        import hashlib
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            a, b = root / "textures/map/a.dds", root / "textures/lobby/a.dds"
            for path in (a, b):
                path.parent.mkdir(parents=True)
                path.write_bytes(b"same original")
            resolver = TextureResolver(root, identical_duplicates=True)
            self.assertIn(resolver.resolve("a.dds"), (a, b))
            self.assertEqual(resolver.equivalent_sources["a.dds"]["sha256"], hashlib.sha256(a.read_bytes()).hexdigest())
            b.write_bytes(b"different original")
            with self.assertRaisesRegex(TextureError, "ambiguous"):
                resolver.resolve("a.dds")
            oid = hashlib.sha256(a.read_bytes()).hexdigest()
            b.write_text(f"version https://git-lfs.github.com/spec/v1\noid sha256:{oid}\nsize {a.stat().st_size}\n")
            self.assertIn(resolver.resolve("a.dds"), (a, b))

    def test_native_packed_texture_precedes_plain_image(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            plain, packed = root / "textures/a.dds", root / "textures/a.mtf"
            plain.parent.mkdir()
            plain.write_bytes(b"plain")
            packed.write_bytes(b"packed")
            resolver = TextureResolver(root)
            self.assertEqual(resolver.resolve("A.DDS"), packed)
            self.assertEqual(resolver.candidates("A.DDS"), [packed])

    def test_uniform_source_evidence_includes_alpha(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "texture.png"
            Image.new("RGBA", (64, 64), (0, 0, 0, 255)).save(path)
            proof = uniform_image_evidence(path)
            self.assertEqual(proof["dimensions"], [64, 64])
            self.assertEqual(proof["rgba"], [0, 0, 0, 255])
            im = Image.new("RGBA", (64, 64), (0, 0, 0, 255))
            im.putpixel((5, 9), (0, 0, 0, 0))
            im.save(path)
            with self.assertRaisesRegex(TextureError, "not uniform"):
                uniform_image_evidence(path)

    def test_native_substring_fallback_keeps_ambiguity(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / "textures/gui/yogasummer_2019.dds"
            path.parent.mkdir(parents=True)
            path.write_bytes(b"native referenced image")
            resolver = TextureResolver(root)
            self.assertEqual(resolver.resolve("summer_2019.dds"), path)
            self.assertEqual(resolver.fallback_sources["summer_2019.dds"]["fragment"], "summer_2019")
            other = path.with_name("summer_2019_alternate.dds")
            other.write_bytes(b"different pixels")
            with self.assertRaisesRegex(TextureError, "ambiguous"):
                TextureResolver(root).resolve("summer_2019.dds")


if __name__ == "__main__":
    unittest.main()
