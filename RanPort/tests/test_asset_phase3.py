import hashlib
import io
import struct
import tempfile
import unittest
from pathlib import Path

from RanPort.Converters.character_config import decode_chf
from RanPort.Converters.egp import decode_egp
from RanPort.Converters.skin_piece import PieceError
from RanPort.Converters.texture_material import unpack_image, native_alpha, embed_override, TextureError, glb_bytes,read_glb
from RanPort.Converters.world_geometry import decode_wld0,to_glb
from RanPort.Converters.asset_batch import run


def u(*x):return struct.pack("<"+"I"*len(x),*x)
def f(*x):return struct.pack("<"+"f"*len(x),*x)
def s(x):
    x=x.encode()+b"\0";return u(len(x))+x
def hdr(name,version,fileid=0):return name.encode().ljust(128,b"\0")+u(fileid,version)
def blk(x):return u(len(x))+x


class Identity:
    def decode(self,mode,data):return data


def world_fixture():
    v=f(0,0,0,0,1,0)+u(0xffffffff)+f(0,0)+f(1,0,0,0,1,0)+u(0xffffffff)+f(1,0)+f(0,0,1,0,1,0)+u(0xffffffff)+f(0,1)
    geometry=u(1,0x10001,0x152,3,1,1)+v+struct.pack("<3H",0,1,2)+u(0)
    node=u(1)+f(1,1,1,0,0,0)+blk(geometry)+u(0,0)
    aabb=u(0x100)+blk(f(1,1,1,0,0,0)+u(1)+node)
    material=s("map.dds")+u(0x102)+blk(s("map.dds")+u(0,0))+u(1)+aabb
    return hdr("default",0x200)+blk(f(1,1,1,0,0,0))+u(1)+material+u(0,0,0,0)


class Phase3Tests(unittest.TestCase):
    def test_modern_chf(self):
        raw=hdr("default",0x200)+s("rig.x")+u(3,1)+s("one.cps")+u(0,1)+s("weapon.abl")+u(1)+s("attack.x")+f(1,20,7,1,2,3,-1,0,-3)+u(0)
        x=decode_chf(raw,cipher=Identity())
        self.assertEqual(x["status"],"CHF_COMPOSITION_DECODED")
        self.assertEqual(x["slots"][2]["reference"],"weapon.abl")
        self.assertEqual(x["animations"][0]["bin_candidate"],"attack.bin")
        self.assertEqual(x["height"],20)
    def test_chf_invalid_bool(self):
        with self.assertRaisesRegex(PieceError,"BOOL"):
            decode_chf(hdr("default",0x200)+s("rig.x")+u(1,9),cipher=Identity())
    def test_mtf(self):
        raw=b"BM"+bytes(range(256))
        encoded=raw.translate(bytes(((v^0x32)-8)&255 for v in range(256)))
        self.assertEqual(unpack_image(u(0x100,len(raw),2)+encoded,".mtf"),(raw,".bmp"))
        with self.assertRaises(TextureError):unpack_image(u(0x100,5,2)+encoded,".mtf")
    def test_dds_alpha(self):
        raw=bytearray(128);raw[:8]=b"DDS "+u(124);raw[84:88]=b"DXT1"
        self.assertEqual(native_alpha(raw,".dds","x_a1.dds"),"MASK")
        self.assertEqual(native_alpha(raw,".dds","x.dds"),"OPAQUE")
        raw[84:88]=b"DXT5"
        self.assertEqual(native_alpha(raw,".dds","x.dds"),"BLEND")
    def test_embed_override_isolated(self):
        model={"asset":{"version":"2.0"},"buffers":[{"byteLength":4}],"meshes":[{"primitives":[{"attributes":{"TEXCOORD_0":0},"material":0},{"attributes":{"TEXCOORD_0":0},"material":0}]}],"materials":[{"name":"shared"}]}
        data=bytearray(4);png=b"\x89PNG\r\n\x1a\n"+b"fixture"
        rec={"png_sha256":hashlib.sha256(png).hexdigest(),"source_sha256":"original","native_alpha_mode":"MASK"}
        embed_override(model,data,0,0,png,rec)
        m,b=read_glb(glb_bytes(model,data))
        self.assertEqual(m["meshes"][0]["primitives"][1]["material"],0)
        self.assertEqual(m["materials"][1]["alphaMode"],"MASK")
        self.assertEqual(m["images"][0]["mimeType"],"image/png")
    def test_world_geometry(self):
        meshes,report=decode_wld0(world_fixture(),cipher=Identity())
        self.assertEqual(report["vertices"],3)
        self.assertEqual(report["triangles"],1)
        self.assertEqual(meshes[0]["indices"],[0,2,1])
        self.assertEqual(meshes[0]["positions"][2],(0,0,-1))
        m,b=read_glb(to_glb(meshes,report))
        self.assertEqual(len(m["meshes"]),1)
    def test_world_truncation(self):
        with self.assertRaises(PieceError):decode_wld0(world_fixture()[:-20],cipher=Identity())
    def test_egp_point_light(self):
        prop=f(*([1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1]))+u(0)+f(0,4)+u(0)+f(*([1]*16))
        raw=hdr("EFF_PROPGROUP",0x200,2)+u(0)+f(*([0]*9))+u(1,19,0x101)+blk(prop)+struct.pack("<HH",100,101)+f(0,0)+u(0,0,0,0)+b"tail"
        x=decode_egp(raw,cipher=Identity())
        self.assertTrue(x["root"]["preview_supported"])
        self.assertEqual(x["root"]["lifetime"],4)
        self.assertEqual(x["tail_bytes"],4)
    def test_batch_pointer_and_deferred(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"src";root.mkdir()
            (root/"one.chf").write_bytes(b"version https://git-lfs.github.com/spec/v1\n")
            (root/"two.cps").write_bytes(b"test")
            result=run(root,Path(d)/"out",{"one.chf"},1,1024)
            self.assertEqual(result["states"],{"LFS_POINTER_BLOCKED":1,"DEFERRED":1})


if __name__=="__main__":unittest.main()
