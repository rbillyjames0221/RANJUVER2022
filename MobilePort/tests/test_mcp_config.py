"""Regression coverage for Python virtual environments in generated configs."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest


SPEC = importlib.util.spec_from_file_location(
    "ran_mcp_config", Path(__file__).resolve().parents[1] / "tools/configure_mcp.py")
assert SPEC and SPEC.loader
config = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(config)


class VirtualEnvironmentConfigTests(unittest.TestCase):
    def test_venv_symlink_path_is_preserved(self):
        with tempfile.TemporaryDirectory(prefix="ran mcp ") as directory:
            root = Path(directory)
            server = root / "MobilePort/mcp/server.py"
            server.parent.mkdir(parents=True)
            server.touch()
            interpreter = root / ".venv/bin/python"
            interpreter.parent.mkdir(parents=True)
            try:
                interpreter.symlink_to(sys.executable)
            except OSError as error:
                self.skipTest(f"Host does not permit executable symlinks: {error}")
            generated = json.loads(config.make_config("cursor", root, interpreter))
            entry = generated["mcpServers"]["ran-android-native"]
            self.assertEqual(str(interpreter), entry["command"])
            self.assertEqual(str(server.resolve()), entry["args"][0])
            self.assertNotEqual(str(interpreter.resolve()), entry["command"])


if __name__ == "__main__":
    unittest.main()
