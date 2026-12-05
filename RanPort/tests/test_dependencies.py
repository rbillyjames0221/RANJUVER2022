"""External Assimp GLB image sidecar lookup and explicit conservative blockers."""
import pathlib
import tempfile
import unittest

from RanPort.Converters.dependencies import image_index, stage_image_dependencies


def tga() -> bytes:
    # Uncompressed 1x1 truecolor TGA header + BGR pixel.
    blob = bytearray(18)
    blob[2] = 2
    blob[12:14] = (1).to_bytes(2, "little")
    blob[14:16] = (1).to_bytes(2, "little")
    blob[16] = 24
    return bytes(blob) + b"\x00\xff\x00"


class DependencyTests(unittest.TestCase):
    def test_hydrated_sidecar_in_output_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            src = root / "RanClient" / "RAN EP7" / "textures" / "effect" / "skill" / "sfx_003.tga"
            src.parent.mkdir(parents=True)
            src.write_bytes(tga())
            out = root / "RanGodot" / "generated"
            scene = out / "assets" / "data" / "object" / "01_plane.glb"
            result = stage_image_dependencies(["sfx_003.tga"], scene, out,
                                               image_index([src]), root / "RanClient")
            self.assertEqual(result[0]["status"], "STAGED_UNVERIFIED")
            self.assertEqual((scene.parent / "sfx_003.tga").read_bytes(), tga())

    def test_missing_pointer_ambiguity_and_traversal_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            source_root = root / "RanClient"
            s1 = source_root / "RAN EP7" / "textures" / "a" / "tex.tga"
            s2 = source_root / "RAN EP7" / "textures" / "b" / "tex.tga"
            s1.parent.mkdir(parents=True)
            s2.parent.mkdir(parents=True)
            s1.write_bytes(tga())
            s2.write_bytes(tga())
            p = source_root / "RAN EP7" / "textures" / "pointer.tga"
            p.write_bytes(b"version https://git-lfs.github.com/spec/v1\n")
            out = root / "out"
            target = out / "assets" / "model.glb"
            result = stage_image_dependencies(["tex.tga", "../malicious.tga", "pointer.tga"],
                                                target, out,
                                                image_index([s1, s2, p]), source_root)
            self.assertEqual(result[0]["reason"], "AMBIGUOUS_TEXTURE_BASENAME")
            self.assertEqual(result[1]["reason"], "UNSAFE_OR_UNSUPPORTED_IMAGE_URI")
            self.assertEqual(result[2]["reason"], "POINTER_BLOCKED")
            self.assertFalse((out / "malicious.tga").exists())


if __name__ == "__main__":
    unittest.main()
