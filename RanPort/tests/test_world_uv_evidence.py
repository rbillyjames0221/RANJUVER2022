"""UV repair is allowed only when sampling coordinates cannot change the image."""
import hashlib
import json
import math
from pathlib import Path
import struct
import shutil
import tempfile
import unittest

from PIL import Image

from RanPort.Converters.bytecrypt import OriginalByteCrypt
from RanPort.Converters.character_build import Hydrator, invoke
from RanPort.Converters.skin_piece import PieceError
from RanPort.Converters.texture_material import read_glb, stage_texture
from RanPort.Converters.world_build import build
from RanPort.Converters.world_geometry import collision_blob, decode_wld0, inspect_wld0_materials, to_glb


def u(*values):
    return struct.pack("<" + "I" * len(values), *values)


def f(*values):
    return struct.pack("<" + "f" * len(values), *values)


def string(value):
    raw = value.encode("ascii") + b"\0"
    return u(len(raw)) + raw


def block(raw):
    return u(len(raw)) + raw


class Identity:
    def decode(self, _mode, data):
        return data


def fixture(texture="", invalid_channel=0, nan_position=False, encoded=False):
    uv_count = 2 if invalid_channel == 1 else 1
    vertices = b""
    for index, position in enumerate(((0, 0, 0), (10, 0, 0), (0, 0, 10))):
        if index == 0 and nan_position:
            position = (float("nan"), 0, 0)
        vertices += f(*position) + u(0xffffffff)
        for channel in range(uv_count):
            vertices += u(0x7fa12345, 0xff800000) if index == 0 and channel == invalid_channel else f(index / 2, channel)
    geometry = u(1, 0x10001, 0x42 | (uv_count << 8), 3, 1, 1) + vertices + struct.pack("<3H", 0, 1, 2) + u(0)
    node = u(1) + f(10, 1, 10, 0, 0, 0) + block(geometry) + u(0, 0)
    aabb = u(0x100) + block(f(10, 1, 10, 0, 0, 0) + u(1) + node)
    material = string("native material") + u(0x102) + block(string(texture) + u(0, 0)) + u(1) + aabb
    payload = u(1) + material + u(0, 0, 0, 0)
    if encoded:
        payload = OriginalByteCrypt().encode("WLD", payload)
    return b"default".ljust(128, b"\0") + u(0, 0x200) + block(f(10, 1, 10, 0, 0, 0)) + payload


def staged(root, name, rgba=(13, 27, 111, 128), different=None):
    source = root / name
    image = Image.new("RGBA", (4, 4), rgba)
    if different is not None:
        image.putpixel((3, 3), different)
    image.save(source)
    return stage_texture(source, root / (name + ".staged.png"))


def first_uv(glb, channel=0):
    model, binary = read_glb(glb)
    index = model["meshes"][0]["primitives"][0]["attributes"][f"TEXCOORD_{channel}"]
    accessor = model["accessors"][index]
    view = model["bufferViews"][accessor["bufferView"]]
    return struct.unpack_from("<2f", binary, view.get("byteOffset", 0) + accessor.get("byteOffset", 0))


class WorldUVEvidenceTests(unittest.TestCase):
    def test_untextured_source_uv_bits_preserved_and_only_export_canonicalized(self):
        raw = fixture()
        meshes, report = decode_wld0(raw, Identity())
        glb = to_glb(meshes, report)
        self.assertEqual(first_uv(glb), (0, 0))
        self.assertTrue(math.isnan(meshes[0]["uv"][0][0]))
        self.assertEqual(report["invalid_uv_count"], 1)
        self.assertEqual(report["referenced_invalid_uv_count"], 1)
        row = report["uv_repairs"][0]
        self.assertEqual(row["raw_u32"], [0x7fa12345, 0xff800000])
        self.assertEqual(row["raw_hex"], "4523a17f000080ff")
        self.assertEqual((row["material"], row["mesh"], row["vertex"], row["channel"]), (0, 0, 0, 0))
        self.assertEqual(row["reason"], "untextured_material")
        self.assertEqual(report["source_sha256"], hashlib.sha256(raw).hexdigest())

    def test_textured_uv_requires_content_proof_at_export_boundary(self):
        raw = fixture("black.png")
        with self.assertRaisesRegex(PieceError, "verified uniform RGBA"):
            decode_wld0(raw, Identity())
        inspection = inspect_wld0_materials(raw, Identity())
        self.assertTrue(inspection["uv_validation_deferred"])
        self.assertEqual(inspection["materials"][0]["texture"], "black.png")
        meshes, report = decode_wld0(raw, Identity(), defer_uv_validation=True)
        with self.assertRaisesRegex(PieceError, "verified uniform RGBA"):
            to_glb(meshes, report)
        with self.assertRaisesRegex(PieceError, "Missing original-image evidence"):
            to_glb(meshes, report, texture_records={0: {"all_rgba_pixels_equal": True}})

    def test_arbitrarily_named_uniform_rgba_source_proves_repair(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            record = staged(root, "not-a-color-name.png")
            meshes, report = decode_wld0(fixture("not-a-color-name.png"), Identity(), defer_uv_validation=True)
            glb = to_glb(meshes, report, texture_records={0: record})
            proof = report["uniform_texture_evidence"]["0"]
            self.assertEqual(first_uv(glb), (0, 0))
            self.assertEqual(proof["rgba"], [13, 27, 111, 128])
            self.assertEqual(proof["source_sha256"], record["source_sha256"])
            self.assertEqual(proof["png_sha256"], record["png_sha256"])
            self.assertFalse(report["uv_validation_deferred"])
            self.assertEqual(report["uv_repairs"][0]["reason"], "verified_uniform_rgba_texture")

    def test_filename_and_rgb_uniformity_cannot_hide_pixel_or_alpha_variation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for index, changed in enumerate(((255, 255, 255, 255), (0, 0, 0, 254))):
                name = f"black{index}.png"
                record = staged(root, name, (0, 0, 0, 255), changed)
                meshes, report = decode_wld0(fixture(name), Identity(), defer_uv_validation=True)
                with self.assertRaisesRegex(PieceError, "nonuniform RGBA"):
                    to_glb(meshes, report, texture_records={0: record})

    def test_source_or_png_substitution_cannot_reuse_uniform_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            record = staged(root, "original.png")
            meshes, report = decode_wld0(fixture("original.png"), Identity(), defer_uv_validation=True)
            record["source_sha256"] = "0" * 64
            with self.assertRaisesRegex(PieceError, "SHA256 mismatch"):
                to_glb(meshes, report, texture_records={0: record})
            record["source_sha256"] = hashlib.sha256(Path(record["source"]).read_bytes()).hexdigest()
            Image.new("RGBA", (4, 4), (0, 0, 0, 255)).save(record["png"])
            record["png_sha256"] = hashlib.sha256(Path(record["png"]).read_bytes()).hexdigest()
            with self.assertRaisesRegex(PieceError, "differs from original decoded RGBA"):
                to_glb(meshes, report, texture_records={0: record})

    def test_nonfinite_positions_still_fail_even_when_uv_validation_deferred(self):
        with self.assertRaisesRegex(PieceError, "Nonfinite"):
            decode_wld0(fixture(nan_position=True), Identity(), defer_uv_validation=True)

    def test_second_uv_channel_uses_same_evidence_and_retains_finite_first_channel(self):
        meshes, report = decode_wld0(fixture(invalid_channel=1), Identity())
        glb = to_glb(meshes, report)
        self.assertEqual(first_uv(glb, 0), (0, 0))
        self.assertEqual(first_uv(glb, 1), (0, 0))
        self.assertEqual(report["uv_repairs"][0]["channel"], 1)

    def test_world_build_hydrates_and_proves_texture_before_glb_export(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            runtime = root / "client"
            (runtime / "data/map").mkdir(parents=True)
            (runtime / "textures").mkdir()
            source = runtime / "data/map/fixture.wld0"
            source.write_bytes(fixture("solid.png", encoded=True))
            Image.new("RGBA", (8, 8), (18, 36, 54, 255)).save(runtime / "textures/solid.png")
            result = build(runtime, source, root / "built", Hydrator(runtime))
            self.assertFalse(result["texture_blockers"])
            self.assertEqual(result["uv_repair_count"], 1)
            self.assertEqual(result["uniform_texture_evidence"]["0"]["rgba"], [18, 36, 54, 255])
            model, _binary = read_glb((root / "built/world.glb").read_bytes())
            self.assertIn("baseColorTexture", model["materials"][0]["pbrMetallicRoughness"])
            self.assertEqual(len(result["source_objects"]), 2)

    @unittest.skipUnless(shutil.which("godot"), "Godot required for native navigation budget integration")
    def test_oversized_collision_bakes_bounded_tiles_into_one_region(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "generated").mkdir()
            (root / "project.godot").write_text('config_version=5\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
            meshes, report = decode_wld0(fixture(), Identity())
            meshes[0]["positions"] = [(0, 0, 0), (10000, 0, 0), (0, 0, -10000)]
            meshes[0]["indices"] = [0, 1, 2]  # Upward glTF face; importer converts to Godot winding.
            meshes[0]["collision_faces"] = [0]
            glb, collider = root / "fixture.glb", root / "fixture.rcol"
            glb.write_bytes(to_glb(meshes, report))
            collider.write_bytes(collision_blob(meshes))
            script = Path(__file__).resolve().parents[1] / "Converters/import_native_world.gd"
            log = invoke(shutil.which("godot"), root, script,
                         [glb, "res://generated/world.tscn", collider], "NATIVE_WORLD_IMPORT_PASS")
            lines = [line for line in log.splitlines() if line.startswith("NATIVE_WORLD_NAVIGATION ")]
            self.assertEqual(len(lines), 1)
            navigation = json.loads(lines[0].removeprefix("NATIVE_WORLD_NAVIGATION "))
            self.assertEqual(navigation["state"], "BAKED")
            self.assertEqual(navigation["method"], "BOUNDED_TILES_WELDED_ONE_REGION")
            self.assertEqual(navigation["source_area"], 1000000)
            self.assertGreater(navigation["polygons"], 0)
            self.assertGreater(navigation["tile_count"], 1)
            self.assertGreater(navigation["seam_connections"], 0)
            self.assertLess(navigation["maximum_tile_cell_columns"], 300000)
            self.assertTrue((root / "generated/world.tscn").is_file())


if __name__ == "__main__":
    unittest.main()
