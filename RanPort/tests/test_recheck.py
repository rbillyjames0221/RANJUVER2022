import struct
import tempfile
import unittest
from pathlib import Path
from RanPort.Converters.recheck import select
from RanPort.Converters.pipeline import digest
from RanPort.Converters.skin_frames import is_rigid_binary, complete_frames, inverse_bind, token
from RanPort.Converters.skin_piece import PieceError
from RanPort.Converters.texture_material import unpack_image
from RanPort.Converters.world_geometry import decode_wld0
from RanStudio.roster import Index
from test_asset_phase3 import blk, s, u, Identity, world_fixture


class RecoveryTests(unittest.TestCase):
    def test_legacy_world_texture_name(self):
        raw = world_fixture().replace(u(0x102)+blk(s("map.dds")+u(0,0)), u(0x100)+blk(s("map.dds")))
        meshes, report = decode_wld0(raw, Identity())
        self.assertEqual(len(meshes), 1)
        self.assertEqual(report["materials"][0]["texture"], "map.dds")

    def test_flat_bind_only_for_missing_declared_joints(self):
        bind = [1,0,0,0,0,1,0,0,0,0,1,0,4,5,6,1]
        for a,b in zip(inverse_bind(bind)[12:15],[-4,-5,-6]): self.assertAlmostEqual(a,b)
        raw = b"xof 0303bin 0032" + token("SkinWeights") + b"\x0a\0"
        raw += struct.pack("<HI",2,4)+b"root"+struct.pack("<HHIII",20,6,2,1,0)
        raw += struct.pack("<HI17fH",7,17,1,*bind,11)
        result, names = complete_frames(raw, {"root"})
        self.assertEqual(names, ["root"])
        self.assertEqual(complete_frames(result), (result, []))
        with self.assertRaises(PieceError):
            complete_frames(raw, {"other"})
        with self.assertRaises(PieceError):
            inverse_bind([0]*16)

    def test_decldata_preserves_normals_uv_and_unweighted_status(self):
        raw = b"xof 0303bin 0032" + token("Mesh") + b"\x0a\x00"
        raw += struct.pack("<HI",3,3) + struct.pack("<HI9f",7,9,0,0,0,1,0,0,0,1,0)
        raw += struct.pack("<HI5I",6,5,1,3,0,1,2)
        raw += token("DeclData") + b"\x0a\x00"
        raw += struct.pack("<HI10I",6,25,2,2,0,3,0,1,0,5,0,15)
        raw += struct.pack("<15f",*(0,1,0,.5,.25)*3) + b"\x0b\0\x0b\0"
        updated, names = complete_frames(raw)
        self.assertEqual(names, [])
        self.assertTrue(is_rigid_binary(updated))
        self.assertFalse(is_rigid_binary(updated + token("SkinWeights")))
        self.assertIn(token("MeshNormals"),updated)
        self.assertIn(token("MeshTextureCoords"),updated)
        self.assertIn(struct.pack("<6f", *(.5,.25)*3),updated)

    def test_declared_dds_can_contain_png(self):
        self.assertEqual(unpack_image(b"\x89PNG\r\n\x1a\n", ".dds")[1], ".png")

    def test_changed_input_invalidates_old_observations(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"RAN EP7/data/skin/skin.x"
            p.parent.mkdir(parents=True)
            p.write_bytes(b"original")
            prior = {"total":1, "files":[dict(family="SKIN", state="FAILED", sha256=digest(p),
                    source=p.relative_to(d).as_posix())]}
            self.assertEqual(select(Path(d),prior),[p.relative_to(d)])
            p.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                select(Path(d),prior)

    def test_roster_refuses_ambiguous_names_and_traversal(self):
        root = Path("RAN EP7/data/skinobject")
        index = Index([root/"gear.cps", root/"area/Gear.cps"])
        self.assertEqual(index.resolve("Slot","SKINOBJECT","gear.cps")["state"],"AMBIGUOUS")
        self.assertEqual(index.resolve("Slot","SKINOBJECT","area/gear.cps")["state"],"FOUND")
        self.assertEqual(index.resolve("Slot","SKINOBJECT","../gear.cps")["state"],"INVALID")
