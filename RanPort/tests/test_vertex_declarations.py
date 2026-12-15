import math
import struct
import unittest

from RanPort.Converters.skin_frames import token
from RanPort.Converters.skin_piece import PieceError
from RanPort.Converters.vertex_declarations import expand_decldata
from RanPort.Converters.x_skeleton import _tokens_binary


def uints(values):
    return struct.pack("<HI%dI" % len(values), 6, len(values), *values)


def floats(values):
    return struct.pack("<HI%df" % len(values), 7, len(values), *values)


def fixture(order=("normal", "color", "uv"), bad_count=False, bad_float=False):
    values = {"normal": [(0.0, 0.0, 1.0)] * 3,
              "color": [(1.0, 0.25, 0.0, 1.0), (0.0, 1.0, 0.5, 0.75), (0.1, 0.2, 1.0, 0.5)],
              "uv": [(0.0, 0.0), (0.5, 1.0), (1.0, 0.25)]}
    descriptors = {"normal": (2, 0, 3, 0), "color": (3, 0, 10, 0), "uv": (1, 0, 5, 0)}
    vertices = [v for i in range(3) for field in order for v in values[field][i]]
    if bad_float:
        vertices[-1] = math.inf
    payload = list(struct.unpack("<%dI" % len(vertices), struct.pack("<%df" % len(vertices), *vertices)))
    words = [len(order), *(v for field in order for v in descriptors[field]),
             len(payload) + int(bad_count), *payload]
    mesh = (token("Mesh") + token("Cloth") + b"\x0a\0" + uints([3])
            + floats([0, 0, 0, 1, 0, 0, 0, 1, 0]) + uints([1, 3, 0, 1, 2])
            + token("DeclData") + b"\x0a\0" + uints(words) + b"\x0b\0\x0b\0")
    return b"xof 0303bin 0032" + mesh, values


def block_numbers(raw, name):
    tokens = _tokens_binary(raw[16:], 4)
    start = tokens.index(("name", name)) + 2
    end = tokens.index(("symbol", "}"), start)
    return [v for k, v in tokens[start:end] if k == "number"]


class DeclarationTests(unittest.TestCase):
    def test_native_color_normals_and_uv_survive_in_any_order(self):
        for order in [("normal", "color", "uv"), ("uv", "normal", "color")]:
            raw, values = fixture(order)
            converted, report = expand_decldata(raw, "Cloth")
            self.assertEqual(report[0]["vertices"], 3)
            self.assertEqual(report[0]["source_words"], 27)
            self.assertNotIn(token("DeclData"), converted)
            self.assertEqual(block_numbers(converted, "MeshNormals"),
                             [3, *[v for item in values["normal"] for v in item], 1, 3, 0, 1, 2])
            self.assertEqual(block_numbers(converted, "MeshTextureCoords"),
                             [3, *[v for item in values["uv"] for v in item]])
            colors = block_numbers(converted, "MeshVertexColors")
            self.assertEqual(colors[0], 3)
            for i in range(3):
                self.assertEqual(colors[1 + i * 5], i)
                for actual, expected in zip(colors[2 + i * 5:6 + i * 5], values["color"][i]):
                    self.assertAlmostEqual(actual, expected)
            self.assertEqual(expand_decldata(converted, "Cloth"), (converted, []))

    def test_two_element_declaration_remains_supported(self):
        raw, _ = fixture(("normal", "uv"))
        converted, report = expand_decldata(raw, "Cloth")
        self.assertEqual(report[0]["source_words"], 15)
        self.assertNotIn(token("MeshVertexColors"), converted)

    def test_malformed_length_and_nonfinite_attributes_are_rejected(self):
        for kwargs in ({"bad_count": True}, {"bad_float": True}):
            with self.assertRaises(PieceError):
                expand_decldata(fixture(**kwargs)[0], "Cloth")

    def test_duplicate_semantics_are_rejected(self):
        with self.assertRaisesRegex(PieceError, "Duplicate"):
            expand_decldata(fixture(("normal", "normal", "uv"))[0], "Cloth")

    def test_unknown_semantic_stays_unmodified(self):
        raw, _ = fixture()
        # NORMAL usage 3 -> TANGENT usage 6 is deliberately unimplemented.
        changed = raw.replace(struct.pack("<5I", 3, 2, 0, 3, 0), struct.pack("<5I", 3, 2, 0, 6, 0))
        self.assertNotEqual(raw, changed)
        self.assertEqual(expand_decldata(changed, "Cloth"), (changed, []))


if __name__ == "__main__":
    unittest.main()
