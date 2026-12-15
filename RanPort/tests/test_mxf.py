import struct
import subprocess
import tempfile
import unittest
from pathlib import Path
from RanPort.Converters.mxf import decode_x, MXFError
from RanPort.Converters.export_skin_piece import export_mesh
from test_skin_audit import fixture


def wrap(x):
    return struct.pack('<III', 0x100, len(x), 0)+x.translate(bytes(((v^0x48)-4)&255 for v in range(256)))


class MXFTests(unittest.TestCase):
    def test_roundtrip_every_byte(self):
        x=b'xof 0303bin 0032'+bytes(range(256))
        self.assertEqual(decode_x(wrap(x), '.mxf'),x)
    def test_plain(self):
        x=b'xof 0303txt 0032'
        self.assertEqual(decode_x(x,'.X'),x)
    def test_bad_size(self):
        with self.assertRaisesRegex(MXFError,'size'): decode_x(wrap(b'xof 0303txt 0032')[:-1],'.mxf')
    def test_bad_version(self):
        with self.assertRaisesRegex(MXFError,'version'): decode_x(struct.pack('<III',0x101,0,0),'.mxf')
    def test_non_x(self):
        with self.assertRaisesRegex(MXFError,'DirectX'): decode_x(wrap(b'garbage'),'.mxf')
    def test_mxf_export_stages_decoded_x_and_preserves_original(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); source=root/'mesh.mxf'; target=root/'out.glb'; x=b'xof 0303txt 0032'; raw=wrap(x); source.write_bytes(raw)
            def runner(args, **kwargs):
                self.assertEqual(Path(args[2]).suffix,'.x'); self.assertEqual(Path(args[2]).read_bytes(),x)
                Path(args[3]).write_bytes(fixture()); return subprocess.CompletedProcess(args,0,'','')
            report=export_mesh(source,target,{'root'},tool='assimp',runner=runner)
            self.assertNotEqual(report['source_sha256'],report['decoded_x_sha256']); self.assertEqual(source.read_bytes(),raw)
