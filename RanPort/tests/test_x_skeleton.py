"""Regression coverage for native uncompressed DirectX X frame-hierarchy import."""
import json
import pathlib
import struct
import tempfile
import unittest

from RanPort.Converters.x_skeleton import RigDecodeError, decode_rig, convert_file


def xtext(body: str) -> bytes:
    return b"xof 0303txt 0032" + body.encode("ascii")


ID = "1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1;;"
MOVED = "1,0,0,0, 0,1,0,0, 0,0,1,0, 4,5,6,1;;"


def xbin(tokens: list[bytes]) -> bytes:
    return b"xof 0303bin 0032" + b"".join(tokens)


def name(value: str) -> bytes:
    raw = value.encode()
    return struct.pack("<HI", 1, len(raw)) + raw


def symbol(code: int) -> bytes:
    return struct.pack("<H", code)


def float_list(values: list[float]) -> bytes:
    return struct.pack("<HI", 7, len(values)) + struct.pack("<%df" % len(values), *values)


class XHierarchyTests(unittest.TestCase):
    def test_text_rig_children_reflection_and_ignored_mesh(self):
        data = xtext(
            "template Custom { <1234-ABCD> DWORD ignored; } "
            "Frame Root { FrameTransformMatrix { " + ID + " } "
            "Mesh Ignored { 3;0;0;0;,1;0;0;,0;1;0;;1;3;0,1,2;; } "
            "Frame Hand { FrameTransformMatrix { " + MOVED + " } } }")
        rig = decode_rig(data, source="example.x", unit_scale=0.01)
        self.assertEqual(rig["frame_count"], 2)
        self.assertEqual([row["parent"] for row in rig["frames"]], [-1, 0])
        self.assertEqual(rig["frames"][1]["rest"]["origin"], [0.04, 0.05, -0.06])
        self.assertEqual(rig["frames"][0]["rest"]["basis_columns"],
                         [[1.0, 0.0, -0.0], [0.0, 1.0, -0.0], [-0.0, -0.0, 1.0]])
        self.assertTrue(rig["frames"][1]["matrix_declared"])
        self.assertIn("Mesh", rig["skipped_objects"])

    def test_binary_rig_and_list_expansion(self):
        values = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 2, 3, -4, 1]
        data = xbin([
            name("Frame"), name("Pelvis"), symbol(10),
            name("FrameTransformMatrix"), symbol(10), float_list(values),
            symbol(11), symbol(11),
        ])
        rig = decode_rig(data, source="r.x")
        self.assertEqual(rig["encoding"], "bin")
        self.assertEqual(rig["frame_count"], 1)
        self.assertEqual(rig["frames"][0]["rest"]["origin"], [2, 3, 4])

    def test_reject_lfs_and_unknown_encodings(self):
        with self.assertRaisesRegex(RigDecodeError, "LFS_POINTER"):
            decode_rig(b"version https://git-lfs.github.com/spec/v1\n", source="a.x")
        with self.assertRaisesRegex(RigDecodeError, "COMPRESSED_OR_UNKNOWN"):
            decode_rig(b"xof 0303bzip0032" + b"x", source="a.x")

    def test_duplicate_and_non_affine_are_blocked(self):
        with self.assertRaisesRegex(RigDecodeError, "DUPLICATE_FRAME"):
            decode_rig(xtext("Frame A {} Frame A {}"), source="a.x")
        bad = "1,0,0,2, 0,1,0,0, 0,0,1,0, 0,0,0,1;;"
        with self.assertRaisesRegex(RigDecodeError, "NON_AFFINE"):
            decode_rig(xtext("Frame A { FrameTransformMatrix {" + bad + "} }"), source="a.x")

    def test_truncated_binary_array_fails_closed(self):
        data = b"xof 0303bin 0032" + name("Frame") + name("A") + symbol(10) + (
            name("FrameTransformMatrix") + symbol(10) + struct.pack("<HI", 7, 1000))
        with self.assertRaisesRegex(RigDecodeError, "UNSAFE_NUMERIC_ARRAY"):
            decode_rig(data, source="a.x")

    def test_actual_written_ir_provenance(self):
        with tempfile.TemporaryDirectory() as temp:
            root = pathlib.Path(temp)
            source, out = root / "sample.x", root / "rigs" / "sample.rig.json"
            source.write_bytes(xtext("Frame Root { FrameTransformMatrix {" + ID + "} }"))
            record = convert_file(source, out)
            self.assertEqual(record["state"], "FRAME_HIERARCHY_EXTRACTED_UNVERIFIED")
            model = json.loads(out.read_text())
            self.assertEqual(model["frame_count"], 1)
            self.assertFalse("parity_verified" in model)
            self.assertEqual(model["source_sha256"], record["source_sha256"])


if __name__ == "__main__":
    unittest.main()
