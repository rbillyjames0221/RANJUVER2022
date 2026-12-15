import struct
import unittest

from RanPort.Converters.world_metadata import (
    decode_mmp, decode_wld, world_grid_index, WorldDecodeError)
from RanPort.Converters.bytecrypt import OriginalByteCrypt


def sample_mmp() -> bytes:
    return (b"MINIMAPNAME test.dds\nMAPSIZE_X 30 200\nMAPSIZE_Y 50 -300\n"
            b"TEXTURE_SIZE 2048 1024\nTEXTURE_POS 256 128 512 256\n")


def sample_wld() -> bytes:
    body = struct.pack("<I", 5) + b"test_world".ljust(128, b"\0")
    body += struct.pack("<II4I", 0x0101, 16, 12, 24, 36, 48)
    body += b"opaque-octree-and-objects"
    return b"LAND.MAN".ljust(128, b"\0") + struct.pack("<I", 0x200) + OriginalByteCrypt().encode("WLD", body)


class WorldMetadataTests(unittest.TestCase):
    def test_original_mmp_normalized_uv_and_grid_math(self):
        result = decode_mmp(sample_mmp(), "test.mmp")
        self.assertEqual(result["status"], "MINIMAP_AXES_EXTRACTED_UNVERIFIED")
        self.assertEqual(result["texture_uv"], [0.125, 0.125, 0.25, 0.25])
        self.assertEqual(result["map_grid_size"], [30, 50])
        self.assertEqual(world_grid_index(249.9, 200), 0)
        self.assertEqual(world_grid_index(250.0, 200), 1)
        self.assertEqual(world_grid_index(100, 200), -2)
        self.assertEqual(world_grid_index(175, 200), 0)

    def test_original_wld_header_and_section_markers(self):
        result = decode_wld(sample_wld(), "test.wld")
        self.assertEqual(result["status"], "WLD_HEADER_EXTRACTED_WORLD_GEOMETRY_BLOCKED")
        self.assertEqual(result["map_id_u32"], 5)
        self.assertEqual(result["map_name"], "test_world")
        self.assertEqual(result["section_marks"]["weather"], 24)
        self.assertFalse(result["parity_verified"])
        self.assertGreater(result["opaque_world_payload_bytes"], 0)

    def test_fail_closed_for_bad_minimap_or_non_hydrated_world(self):
        self.assertEqual(decode_mmp(b"MINIMAPNAME abc.dds")["status"],
                         "BLOCKED_MMP_MISSING_TAGS")
        with self.assertRaises(WorldDecodeError):
            decode_mmp(b"version https://git-lfs.github.com/spec/v1\n")
        with self.assertRaises(WorldDecodeError):
            decode_wld(b"version https://git-lfs.github.com/spec/v1\n")
        with self.assertRaises(WorldDecodeError):
            decode_mmp(sample_mmp().replace(b"2048", b"0"))
        invalid = b"WRONG".ljust(128, b"\0") + struct.pack("<I", 0x200)
        self.assertEqual(decode_wld(invalid)["status"], "BLOCKED_WLD_VERSION_OR_MAGIC")


if __name__ == "__main__":
    unittest.main()
