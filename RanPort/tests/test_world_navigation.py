"""Test real tiled Recast baking and NavigationServer behavior, not count stubs."""
from pathlib import Path
import base64
import json
import shutil
import tempfile
import unittest
import zlib

from RanPort.Converters.character_build import invoke
from RanPort.Converters.world_navigation import decode_navigation


class WorldNavigationTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("godot"), "Godot required for native navigation integration")
    def test_seams_obstacles_clearance_stacked_floors_and_sparse_height_bounds(self):
        scripts = Path(__file__).resolve().parents[1] / "Converters"
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            (project / "project.godot").write_text('config_version=5\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
            shutil.copyfile(scripts / "import_native_world.gd", project / "import_native_world.gd")
            fixture=json.loads((Path(__file__).parent / "fixtures/original_navigation.json").read_text())
            native=decode_navigation(zlib.decompress(base64.b64decode(fixture["data"])),fixture["source_path"])
            original=project / "original-navigation.json"
            original.write_text(json.dumps(native,allow_nan=False),encoding="utf-8")
            log = invoke(shutil.which("godot"), project, scripts / "test_world_navigation.gd", [original], "WORLD_NAVIGATION_PASS")
            self.assertNotIn("ERROR:", log)


if __name__ == "__main__":
    unittest.main()
