from pathlib import Path
import subprocess
import tempfile
import unittest
from RanPort.Converters.export_skin_piece import export_mesh
from RanPort.Converters.skin_piece import PieceError
from RanPort.Converters.skin_audit import SkinError
from test_skin_audit import fixture


class ExportTests(unittest.TestCase):
    def test_publish_verified_preview(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); source=root/'mesh.x'; target=root/'out.glb'; source.write_bytes(b'xof 0303txt 0032')
            def runner(args, **kwargs):
                Path(args[3]).write_bytes(fixture()); return subprocess.CompletedProcess(args,0,'','')
            r=export_mesh(source,target,{'root'},tool='assimp',runner=runner)
            self.assertEqual(target.read_bytes(),fixture()); self.assertEqual(r['matching_joint_count'],1); self.assertFalse(r['original_parity_verified'])
    def test_joint_mismatch_no_output(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); source=root/'mesh.x'; target=root/'out.glb'; source.write_bytes(b'xof 0303txt 0032')
            def runner(args, **kwargs):
                Path(args[3]).write_bytes(fixture()); return subprocess.CompletedProcess(args,0,'','')
            with self.assertRaisesRegex(PieceError,'absent'): export_mesh(source,target,{'other'},tool='assimp',runner=runner)
            self.assertFalse(target.exists())
    def test_bad_glb_no_output(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); source=root/'mesh.x'; target=root/'out.glb'; source.write_bytes(b'xof 0303txt 0032')
            def runner(args, **kwargs):
                Path(args[3]).write_bytes(fixture(joint=9)); return subprocess.CompletedProcess(args,0,'','')
            with self.assertRaises(SkinError): export_mesh(source,target,{'root'},tool='assimp',runner=runner)
            self.assertFalse(target.exists())
    def test_pointer_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); source=root/'mesh.x'; target=root/'out.glb'; source.write_bytes(b'version https://git-lfs.github.com/spec/v1')
            with self.assertRaises(PieceError): export_mesh(source,target,{'root'},tool='assimp')
            self.assertFalse(target.exists())


if __name__=='__main__': unittest.main()
