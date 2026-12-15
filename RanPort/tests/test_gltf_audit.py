"""Valid and invalid minimal GLB fixtures."""
from __future__ import annotations

import json
import pathlib
import struct
import tempfile
import unittest

from RanPort.Converters.gltf_audit import inspect_glb, GLBError


def glb(document: dict, add_bin: bytes = b"") -> bytes:
    metadata = json.dumps(document).encode("utf-8")
    metadata += b" " * ((-len(metadata)) % 4)
    json_chunk = struct.pack("<I4s", len(metadata), b"JSON") + metadata
    binary_chunk = b""
    if add_bin:
        payload = add_bin + b"\0" * ((-len(add_bin)) % 4)
        binary_chunk = struct.pack("<I4s", len(payload), b"BIN\0") + payload
    length = 12 + len(json_chunk) + len(binary_chunk)
    return struct.pack("<4sII", b"glTF", 2, length) + json_chunk + binary_chunk


class GLBTests(unittest.TestCase):
    def inspect(self, data: bytes):
        with tempfile.TemporaryDirectory() as root:
            path = pathlib.Path(root) / "mesh.glb"
            path.write_bytes(data)
            return inspect_glb(path)

    def test_minimal_valid(self):
        meta = self.inspect(glb({
            "asset": {"version": "2.0"},
            "meshes": [{"primitives": [{"attributes": {}}]}],
            "nodes": [{"mesh": 0}],
        }))
        self.assertEqual(meta["mesh_count"], 1)
        self.assertEqual(meta["node_count"], 1)
        self.assertEqual(meta["skin_count"], 0)
        self.assertIn("bone_weights", meta["not_verified"])

    def test_invalid_length(self):
        raw = glb({"asset": {"version": "2.0"}})
        with self.assertRaises(GLBError):
            self.inspect(raw + b"unexpected")

    def test_reject_unbacked_payload(self):
        with self.assertRaises(GLBError):
            self.inspect(glb({"asset": {"version": "2.0"},
                              "buffers": [{"byteLength": 32}]}))


if __name__ == "__main__":
    unittest.main()
