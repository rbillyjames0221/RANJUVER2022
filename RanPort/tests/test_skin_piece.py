import struct
import tempfile
from pathlib import Path
import unittest
from RanPort.Converters.skin_piece import decode, resolve, PieceError


def u(*a): return struct.pack('<'+'I'*len(a),*a)
def s(a): return u(len(a)+1)+a+b'\0'
def fixture(version=0x0116, material_version=0x0200):
    material=u(1,500)+s(b'test.dds')
    header=b'default'.ljust(128,b'\0')+u(0,version)
    if version <= 0x0107:
        body=u(7)+s(b'model.x')+s(b'rig.x')+u(3)+(u(4) if version>=0x0106 else b'')+s(b'Mesh')
    else:
        body=u(7)+s(b'rig.x')+s(b'model.x')+s(b'Mesh')+(u(99) if 0x0112<=version<=0x0116 else b'')
    if version>=0x0104:
        body+=u(1,material_version,len(material))+material
    if version>=0x0108:
        body+=u(3,4)
    return header+body+b'tail'



class PieceTests(unittest.TestCase):
    def test_legacy(self):
        r=decode(fixture()); self.assertEqual(r['skin']['text'],'model.x'); self.assertEqual(r['legacy_0112_marker'],99); self.assertTrue(r['materials'][0]['alpha_texture_flag']); self.assertEqual(r['opaque_tail_hex'],'7461696c'); self.assertAlmostEqual(r['materials'][0]['zbias_native'],.005)
    def test_modern_cipher_dispatch(self):
        class Cipher:
            def decode(self,mode,data):
                assert mode=='PIECE'
                return bytes(x^0xaa for x in data)
        raw=fixture(0x0201); r=decode(raw[:136]+bytes(x^0xaa for x in raw[136:]),cipher=Cipher()); self.assertEqual(r['mesh']['text'],'Mesh'); self.assertNotIn('legacy_0112_marker',r)
    def test_unknown_material(self):
        r=decode(fixture(material_version=0x9999)); self.assertEqual(r['materials'][0]['status'],'BLOCKED_UNKNOWN_MATERIAL'); self.assertEqual(r['piece_type_native'],3)
    def test_truncated(self):
        with self.assertRaises(PieceError): decode(fixture()[:20])
    def test_pointer(self):
        with self.assertRaisesRegex(PieceError,'LFS'): decode(b'version https://git-lfs.github.com/spec/v1')
    def test_all_native_versions(self):
        for version in (0x0101,0x0102,0x0103,0x0104,0x0105,0x0106,0x0107,0x0108,0x0109,0x0110,0x0112,0x0113,0x0114,0x0115,0x0116):
            with self.subTest(version=version):
                r=decode(fixture(version)); self.assertEqual(r['skeleton']['text'],'rig.x'); self.assertEqual(r['skin']['text'],'model.x'); self.assertEqual(r['mesh']['text'],'Mesh'); self.assertEqual(r['piece_type_native'],3); self.assertEqual(r['weapon_back_native'],4 if version>=0x0106 else None); self.assertEqual(len(r['materials']),1 if version>=0x0104 else 0)
    def test_header_missing(self):
        with self.assertRaisesRegex(PieceError,'header'): decode(fixture()[132:])
    def test_header_file_id(self):
        raw=fixture(); r=decode(raw[:128]+u(17)+raw[132:]); self.assertEqual(r['file_id'],17)
    def test_truncated_body(self):
        with self.assertRaisesRegex(PieceError,'Truncated'): decode(fixture()[:144])
    def test_lookup(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'skin').mkdir(); (root/'skin'/'Model.X').touch(); self.assertEqual(resolve(root,'model.x','skin').name,'Model.X')
            with self.assertRaises(PieceError): resolve(root,'../model.x','skin')
            (root/'skin'/'other').mkdir(); (root/'skin'/'other'/'MODEL.X').touch()
            with self.assertRaisesRegex(PieceError,'ambiguous'): resolve(root,'model.x','skin')


if __name__=='__main__': unittest.main()
