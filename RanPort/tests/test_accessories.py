from pathlib import Path
import tempfile
import unittest

from RanPort.Converters import attachment, skin_piece
from RanPort.Converters.bytecrypt import OriginalByteCrypt
from RanPort.Converters.pipeline import digest, classify
from RanPort.Converters.recheck import select
from RanStudio.accessories import _check
from RanStudio.roster import Index
from test_asset_phase3 import f, hdr, s, u


def link102(size_delta=0):
    aff = f(2, 3, 4, 0, 0, 0, -1, 2, -3)
    payload = s("spine") + u(17) + aff * 2 + u(1) + bytes(64)
    return (hdr("default", 0x102) + u(0) + s("badge.abf") + s("") + s("hero.x")
            + u(1, 19, 10, 0x100, len(payload) + size_delta) + payload)


def piece110(trace, fx):
    return (hdr("default", 0x110) + u(0) + s("rig.x") + s("part.x") + s("box")
            + u(0, 3, 0, 1) + trace + u(1) + fx + u(7))


class AccessoryTests(unittest.TestCase):
    def test_legacy_affine_and_enums(self):
        link = attachment.decode_abl(link102())
        self.assertEqual((link["piece"], link["strike"]), (17, 26))
        self.assertEqual(link["bone_transform"]["scale"], [1, 2, 3])
        self.assertEqual(link["peace_transform"]["signed_scale"], [-1, 2, -3])
        self.assertFalse(link["original_parity_verified"])
        for data in (link102(1), link102()[:-1], link102().replace(f(-1), f(float("nan")))):
            with self.assertRaises(skin_piece.PieceError):
                attachment.decode_abl(data)

    def test_short_legacy_link_does_not_invent_scale(self):
        raw = hdr("default", 0x100) + s("bag.abf") + s("") + s("hero.x") + s("hip") + bytes(56)
        link = attachment.decode_abl(raw)
        self.assertIn("UNVERIFIED", link["status"])
        self.assertNotIn("bone_transform", link)
        with self.assertRaises(skin_piece.PieceError):
            attachment.decode_abl(raw[:-1])

    def test_modern_link_and_rig_use_container_table(self):
        cipher = OriginalByteCrypt()
        body = u(10, 11, 17) + s("") + s("badge.abf") + s("hero.x") + s("spine") + bytes(72)
        for version, slot in ((0x200, 17), (0x201, 11)):
            raw = hdr("default", version) + cipher.encode("CONTAINER", body)
            link = attachment.decode_abl(raw)
            self.assertEqual(link["piece"], slot)
            self.assertEqual(link["strike"], 10)
        body = s("badge.x") + u(2, 0, 1) + s("badge.aps") + u(1) + s("idle.x") + f(1, 3, 4) + bytes(32)
        rig = attachment.decode_abf(hdr("default", 0x200) + cipher.encode("CONTAINER", body))
        self.assertIsNone(rig["slots"][0]["reference"])
        self.assertEqual(rig["slots"][1]["reference"], "badge.aps")
        self.assertEqual(rig["animations"][0]["bin_candidate"], "idle.bin")

    def test_old_rig_limits_and_unknown_bytes(self):
        body = hdr("default", 0x100) + u(1, 0) + s("gear.x") + u(0) + f(1) + u(0)
        self.assertEqual(attachment.decode_abf(body)["tail_bytes"], 0)
        self.assertIn("PREFIX", attachment.decode_abf(body + b"extra")["status"])
        for fields in (u(1, 2), u(4097), u(1, 1, 4000)):
            with self.assertRaises(skin_piece.PieceError):
                attachment.decode_abf(hdr("default", 0x102) + fields)

    def test_trace_and_effect_sizes(self):
        trace = s("tip") + u(0x101, 48, 4) + bytes(24) + u(1, 17) + f(1)
        fx = u(22, 0x102, 124) + bytes(124) + u(1) + f(1, 2, 3, 4) + u(0)
        part = attachment.decode_aps(piece110(trace, fx))
        self.assertEqual(part["traces"][0]["bones"], [17])
        self.assertEqual(part["effects"][0]["particles"][0]["rate"], 4)
        self.assertEqual(part["flags"], 7)
        self.assertIn("OPAQUE", part["status"])
        with self.assertRaises(skin_piece.PieceError):
            attachment.decode_aps(piece110(trace.replace(u(48), u(4000)), fx))
        with self.assertRaises(skin_piece.PieceError):
            attachment.decode_aps(piece110(trace, fx[:-4]))

    def test_missing_trailer_and_unknown_layout_never_report_complete(self):
        piece = (hdr("default", 0x116) + u(0) + s("rig.x") + s("part.x") + s("box")
                 + u(0, 0, 3, 0) + s("") + bytes(68) + u(0, 0, 7))
        self.assertIn("MISSING", attachment.decode_aps(piece)["status"])
        newer = piece.replace(u(0x116), u(0x117)) + u(0) + s("")
        self.assertIn("UNVERIFIED", attachment.decode_aps(newer)["status"])
        with self.assertRaises(skin_piece.PieceError):
            skin_piece.decode(newer)

    def test_filename_padding_preserves_raw_and_rejects_embedded_text(self):
        value = skin_piece.Cursor(s("hero.x\0")).string(padded=True)
        self.assertEqual(value["text"], "hero.x")
        self.assertTrue(value["raw_hex"].endswith("00"))
        with self.assertRaises(skin_piece.PieceError):
            skin_piece.Cursor(s("hero.x\0later")).string(padded=True)

    def test_extension_retry_preserves_family_boundary(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows = []
            for name in ("data/animation/idle.bin", "data/skinobject/slot.abl", "cVer.bin"):
                rel = Path("RAN EP7") / name
                path = Path(tmp) / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"fixture")
                rows.append(dict(source=rel.as_posix(), family=classify(rel),
                                 sha256=digest(path), state="NO_DECODER"))
            selected = select(Path(tmp), dict(total=3, files=rows), [".abl", ".bin"])
            self.assertEqual({p.name for p in selected}, {"idle.bin", "slot.abl"})

    def test_distinct_host_and_accessory_rigs(self):
        from collections import Counter
        root = Path("RAN EP7/data")
        link = attachment.decode_abl(link102())
        rig = {"status": "ABF_METADATA_DECODED", "skeleton": "badge.x",
               "slots": [{"slot": 0, "reference": "a.aps"}], "animations": []}
        piece = {"status": "APS_PREFIX_ONLY", "skeleton": {"text": "hero.x"},
                 "skin": {"text": "badge.x"}, "mesh": {"text": "Badge"}}
        fixture = {"badge.abl": link, "badge.abf": rig, "hero.x": Counter(["spine"]), "a.aps": piece}
        paths = [root / "skinobject" / n for n in fixture if n != "hero.x"]
        paths.extend([root / "skeleton/hero.x", root / "skeleton/badge.x", root / "skin/badge.mxf"])
        row = dict(source="badge.abl", dependencies=[], pieces=[], partial=[])
        _check(row, lambda p: (fixture[Path(p).name], "test"), Index(paths))
        self.assertEqual([d["state"] for d in row["dependencies"] if d["state"] != "FOUND"],
                         ["SKELETON_MISMATCH"])
        self.assertEqual(row["pieces"][0]["mesh"], "RAN EP7/data/skin/badge.mxf")
        self.assertEqual(row["partial"][0]["state"], "APS_PREFIX_ONLY")
