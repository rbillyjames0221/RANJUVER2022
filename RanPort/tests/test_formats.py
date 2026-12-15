"""Format header fixtures: bounded metadata, no claim of full decoding."""
import pathlib
import struct
import tempfile
import unittest

from RanPort.Converters.formats import HeaderError, inspect_header


class FormatInspectionTests(unittest.TestCase):
    def _read(self, name: str, data: bytes):
        with tempfile.TemporaryDirectory() as root:
            p = pathlib.Path(root) / name
            p.write_bytes(data)
            return inspect_header(p)

    def test_dds_dxt_header(self):
        payload = bytearray(128)
        payload[:4] = b"DDS "
        struct.pack_into("<I", payload, 4, 124)
        struct.pack_into("<I", payload, 12, 256)
        struct.pack_into("<I", payload, 16, 512)
        struct.pack_into("<I", payload, 28, 9)
        struct.pack_into("<I", payload, 76, 32)
        payload[84:88] = b"DXT5"
        result = self._read("texture.dds", payload)
        self.assertEqual(result["fourcc"], "DXT5")
        self.assertEqual(result["height"], 256)
        self.assertEqual(result["width"], 512)

    def test_directx_x_header(self):
        result = self._read("mesh.x", b"xof 0303txt 0032\nMesh {}")
        self.assertEqual(result["encoding"], "txt")
        self.assertFalse(result["skinning_verified"])

    def test_mismatch_is_not_staged(self):
        with self.assertRaises(HeaderError):
            self._read("wrong.png", b"fake")
        with self.assertRaises(HeaderError):
            self._read("world.wld", b"DDS ")


if __name__ == "__main__":
    unittest.main()
