import pathlib
import struct
import unittest

from RanPort.Converters.animation_bin import decode_bin, ClipDecodeError
from RanPort.Converters.bytecrypt import OriginalByteCrypt


def example_0200() -> bytes:
    track = struct.pack("<I", 0x103)
    track += struct.pack("<I", 5) + b"root\0"  # original std::string len+1
    track += struct.pack("<I", 1)  # rotation
    track += struct.pack("<I4f", 2400, 0, 0, 0, 1)
    track += struct.pack("<I", 4)  # marker
    track += struct.pack("<I", 1) + struct.pack("<I3f", 4800, 1, 2, 3)  # position
    track += struct.pack("<I", 1)  # quatpos
    track += struct.pack("<I6fII", 1200, 1, 1, 1, 4, 5, 6, 0x7FFF7FFF, 0x7FFFFFFF)
    track += struct.pack("<I", 1)  # matrix
    track += struct.pack("<I", 4800) + b"\0" * 12 + struct.pack("<16f", *(
        1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1))
    track += struct.pack("<I", 0x103 + 4)
    track += struct.pack("<I", 1) + struct.pack("<I3f", 0, 1, 1, 1)  # scale
    raw = struct.pack("<I", 1) + track + struct.pack("<I", 0)
    encoded = OriginalByteCrypt().encode("BIN", raw)
    return b"AnimContainer".ljust(128, b"\0") + struct.pack("<I", 0x200) + encoded


class AnimationBinTests(unittest.TestCase):
    def test_real_cpp_0103_key_layout_and_bytes(self):
        raw = example_0200()
        result = decode_bin(raw, "fixture.bin")
        self.assertEqual(result["status"], "ANIMATION_KEYS_IR_DECODED_UNVERIFIED")
        self.assertEqual(result["track_count"], 1)
        self.assertEqual(result["key_count"], 5)
        track = result["groups"][0]["tracks"][0]
        self.assertEqual(track["bone_name"], "root")
        self.assertEqual(track["rotation"][0]["time_seconds"], 0.5)
        self.assertEqual(track["translation"][0]["time_seconds"], 1.0)
        self.assertEqual(track["translation"][0]["xyz_d3dx"], [1.0, 2.0, 3.0])
        self.assertEqual(track["matrix"][0]["raw_padding_12_bytes"], "00" * 12)
        self.assertFalse(result["godot_animation_player_parity_verified"])

    def test_pointer_or_corruption_is_rejected(self):
        with self.assertRaisesRegex(ClipDecodeError, "LFS_POINTER_ONLY"):
            decode_bin(b"version https://git-lfs.github.com/spec/v1\n")
        with self.assertRaises((ClipDecodeError, Exception)):
            decode_bin(example_0200()[:-11])
        wrong = b"NotAnim".ljust(128, b"\0") + struct.pack("<I", 0x200)
        self.assertEqual(decode_bin(wrong)["status"], "BLOCKED_BIN_UNSUPPORTED")


if __name__ == "__main__":
    unittest.main()


class AnonymousMatrix(unittest.TestCase):
    def test_unbound_matrix_preserved_and_never_promoted(self):
        matrix = struct.pack("<16f", *(float(i % 5 == 0) for i in range(16)))
        track = struct.pack("<III", 0x100, 0, 0) + struct.pack("<II", 0, 1)
        track += struct.pack("<I", 480) + bytes(12) + matrix + struct.pack("<I", 1) + b"\0"
        raw = b"AnimContainer".ljust(128, b"\0") + struct.pack("<II", 0x100, 1) + track
        result = decode_bin(raw)
        self.assertEqual(result["status"], "PARTIAL_BIN_UNBOUND_MATRIX_TRACK")
        self.assertEqual(result["unbound_tracks"], [{"group": "whole_body", "index": 0, "keys": 1}])
        self.assertEqual(result["groups"][0]["tracks"][0]["matrix"][0]["time_key"], 480)
        with self.assertRaisesRegex(ClipDecodeError, "INVALID_BONE_NAME"):
            decode_bin(raw[:152] + bytes(4) + raw[-5:])
