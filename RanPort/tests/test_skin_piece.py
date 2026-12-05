import struct
import tempfile
from pathlib import Path
import unittest
from RanPort.Converters.skin_piece import decode, resolve, PieceError


def u(*a): return struct.pack('<'+'I'*len(a),*a)
def s(a): return u(len(a)+1)+a+b'\0'
def fixture(version=0x0116, material_version=0x0200):
    material=u(1,500)+s(b'test.dds')
    return u(version,7)+s(b'rig.x')+s(b'model.x')+s(b'Mesh')+(u(99) if 0x0112<=version<=0x0116 else b'')+u(1,material_version,len(material))+material+u(3,4)+b'tail'


class PieceTests(unittest.TestCase):
    def test_legacy(self):
        r=decode(fixture()); self.assertEqual(r['skin']['text'],'model.x'); self.assertEqual(r['legacy_0112_marker'],99); self.assertTrue(r['materials'][0]['alpha_texture_flag']); self.assertEqual(r['opaque_tail_hex'],'7461696c'); self.assertAlmostEqual(r['materials'][0]['zbias_native'],.005)
    def test_modern_cipher_dispatch(self):
        class Cipher:
            def decode(self,mode,data):
                assert mode=='PIECE'
                return bytes(x^0xaa for x in data)
        raw=fixture(0x0201); r=decode(raw[:4]+bytes(x^0xaa for x in raw[4:]),cipher=Cipher()); self.assertEqual(r['mesh']['text'],'Mesh'); self.assertNotIn('legacy_0112_marker',r)
    def test_unknown_material(self):
        r=decode(fixture(material_version=0x9999)); self.assertEqual(r['materials'][0]['status'],'BLOCKED_UNKNOWN_MATERIAL'); self.assertEqual(r['piece_type_native'],3)
    def test_truncated(self):
        with self.assertRaises(PieceError): decode(fixture()[:20])
    def test_pointer(self):
        with self.assertRaisesRegex(PieceError,'LFS'): decode(b'version https://git-lfs.github.com/spec/v1')
    def test_lookup(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'skin').mkdir(); (root/'skin'/'Model.X').touch(); self.assertEqual(resolve(root,'model.x','skin').name,'Model.X')
            with self.assertRaises(PieceError): resolve(root,'../model.x','skin')
            (root/'skin'/'other').mkdir(); (root/'skin'/'other'/'MODEL.X').touch()
            with self.assertRaisesRegex(PieceError,'ambiguous'): resolve(root,'model.x','skin')


if __name__=='__main__': unittest.main()
