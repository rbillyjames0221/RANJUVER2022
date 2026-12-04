"""Synthetic fragmentation and bounds; not a server-level interoperability test."""
import struct
import unittest
from RanPort.Protocol.framing import Framer, FrameError, check_compression_envelope


def frame(opcode: int, body: bytes = b"") -> bytes:
    return struct.pack("<II", 8 + len(body), opcode) + body


class FramingTests(unittest.TestCase):
    def test_split_and_coalesce(self):
        f = Framer()
        raw = frame(160) + frame(161) + frame(170, b"\x00\x00\x00\x00" + frame(110))
        self.assertEqual(f.feed(raw[:3]), [])
        first = f.feed(raw[3:9])
        self.assertEqual([x.opcode for x in first], [160])
        rest = f.feed(raw[9:])
        self.assertEqual([x.opcode for x in rest], [161, 170])
        self.assertEqual(f.total_frames, 3)
        self.assertEqual(f.buffered_bytes, 0)
        self.assertEqual(check_compression_envelope(rest[-1])["state"],
                         "BLOCKED_LZO_OR_COMBINED_READER_UNVERIFIED")

    def test_bounded(self):
        f = Framer()
        with self.assertRaises(FrameError):
            f.feed(struct.pack("<II", 0, 99))
        with self.assertRaises(FrameError):
            f.feed(struct.pack("<II", 6145, 99))
        with self.assertRaises(FrameError):
            f.feed(b"x" * 16385)

    def test_do_not_log_sensitive_bodies(self):
        x = Framer().feed(frame(120, b"SECRET_CREDENTIAL"))[0]
        self.assertEqual(x.byte_length, 25)
        self.assertNotIn("SECRET_CREDENTIAL", repr(x))
        self.assertNotIn("SECRET_CREDENTIAL", str(x.safe_metadata()))


if __name__ == "__main__":
    unittest.main()
