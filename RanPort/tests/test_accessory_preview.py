import math
import struct
import unittest

from RanPort.Converters.accessory_preview import bind_reference, mask_piece_slot
from RanPort.Converters.native_skin_offsets import offsets
from RanPort.Converters.skin_frames import token
from RanPort.Converters.skin_piece import PieceError


IDENTITY = [float(i % 5 == 0) for i in range(16)]


def reference_fixture():
    host = IDENTITY.copy()
    host[13] = 14.0
    inverse = IDENTITY.copy()
    inverse[13] = -14.0
    return dict(version=0x102, legacy_matrix_marker=1, bone="Spine", legacy_matrix=inverse), {
        "frames": [dict(name="Spine", parent=-1, rest={"original_d3dx_row_major": host})]}


def skin_fixture(matrix):
    def ints(values):
        return struct.pack("<HI%dI" % len(values), 6, len(values), *values)
    def floats(values):
        return struct.pack("<HI%df" % len(values), 7, len(values), *values)
    return (b"xof 0303bin 0032" + token("Mesh") + token("Shirt") + b"\x0a\0"
            + ints([3]) + floats([0, 0, 0, 1, 0, 0, 0, 1, 0]) + ints([1, 3, 0, 1, 2])
            + token("SkinWeights") + b"\x0a\0" + struct.pack("<HI", 2, 5) + b"Spine"
            + b"\x14\0" + ints([3, 0, 1, 2]) + floats([1.0, 1.0, 1.0, *matrix]) + b"\x0b\0\x0b\0")


class AccessoryPreviewTests(unittest.TestCase):
    def test_legacy_reference_is_proved_and_preserved(self):
        link, rig = reference_fixture()
        link["legacy_matrix"][14] = 0.21
        result = bind_reference(link, rig)
        self.assertEqual(result["matrix"]["original_d3dx_row_major"], link["legacy_matrix"])
        self.assertEqual(result["matrix"]["origin"], [0.0, -14.0, -0.21])
        self.assertAlmostEqual(result["translation_error"], 0.21)
        self.assertEqual(result["status"], "LEGACY_BIND_REFERENCE_COMPATIBILITY_UNVERIFIED")

    def test_wrong_translation_rotation_and_host_are_rejected(self):
        for kind in ("translation", "rotation", "bone", "nonfinite"):
            link, rig = reference_fixture()
            if kind == "translation":
                link["legacy_matrix"][12] = 0.251
            elif kind == "rotation":
                link["legacy_matrix"][1] = 0.001
            elif kind == "bone":
                link["bone"] = "Wrong"
            else:
                link["legacy_matrix"][14] = math.nan
            with self.assertRaises(ValueError):
                bind_reference(link, rig)

    def test_normal_bone_local_link_does_not_use_trailer(self):
        link, rig = reference_fixture()
        link["legacy_matrix_marker"] = 0
        link["legacy_matrix"][12] = 999.0
        self.assertIsNone(bind_reference(link, rig))

    def test_original_mask_offsets_are_not_canonicalized(self):
        native = IDENTITY.copy()
        native[0] = 1.0682867
        native[12:15] = [0.674669, 0.000795, 0.211589]
        result = offsets(skin_fixture(native), "Shirt")["Spine"]
        self.assertAlmostEqual(result["basis_columns"][0][0], native[0])
        self.assertAlmostEqual(result["origin"][0], native[12])
        self.assertAlmostEqual(result["origin"][2], -native[14])
        self.assertNotEqual(result["original_d3dx_row_major"], IDENTITY)

    def test_truncated_skin_offsets_are_rejected(self):
        with self.assertRaises(PieceError):
            offsets(skin_fixture(IDENTITY[:-1]), "Shirt")

    def test_versioned_mask_slots_follow_native_conversion(self):
        for version, original, expected in [(0x113, 10, 17), (0x114, 10, 10),
                (0x116, 11, 17), (0x200, 11, 17), (0x201, 11, 11), (0x201, 99, 26)]:
            self.assertEqual(mask_piece_slot(dict(version=version, piece_type_native=original)), expected)


if __name__ == "__main__":
    unittest.main()
