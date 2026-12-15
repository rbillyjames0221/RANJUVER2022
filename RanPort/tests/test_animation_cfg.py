"""Exact original .cfg structure, including legacy 0x107 and encoded 0x200."""
import pathlib
import struct
import unittest

from RanPort.Converters.animation_cfg import decode_cfg, CfgDecodeError, timeline
from RanPort.Converters.bytecrypt import OriginalByteCrypt

REPO = pathlib.Path(__file__).resolve().parents[2]
DIR = REPO / "RanClient" / "RAN EP7" / "data" / "animation"


def sound_raw(file_name: str, play_count: int = 1) -> bytes:
    names = [file_name.encode("ascii").ljust(32, b"\0")] + [b"\0" * 32] * 9
    loops = [0] * 10
    frames = [128] + [65535] * 10
    return (struct.pack("<i", play_count) + b"".join(names) +
            struct.pack("<10i", *loops) + struct.pack("<11H", *frames) + b"\0\0")


def sample_107(effects: int = 0) -> bytes:
    name = b"test_attack.x".ljust(128, b"\0")
    bone = b"test_skeleton.x".ljust(128, b"\0")
    core = struct.pack("<7I", 16, 0, 4000, 4000, 160, 4, 0)
    divs = struct.pack("<H8H", 0, *([0] * 8))
    strikes = struct.pack("<H", 1) + struct.pack("<III", 4, 2, 2080) * 9
    # _0107 serializes sound before dynamic DxEffAni list then bone scales.
    payload = name + bone + core + divs + strikes + sound_raw("a.wav")
    payload += struct.pack("<I", effects)
    payload += struct.pack("<I", 0) if not effects else b"opaque_class_payload"
    return b"SANIMCONINFO".ljust(128, b"\0") + struct.pack("<I", 0x0107) + payload


def sample_200() -> bytes:
    name = b"new_attack.x".ljust(128, b"\0")
    bone = b"new_skeleton.x".ljust(128, b"\0")
    core = struct.pack("<7I", 16, 160, 0, 4000, 4000, 4, 0)
    strikes = struct.pack("<H", 0) + struct.pack("<III", 4, 2, 0) * 9
    divs = struct.pack("<H8H", 0, *([0] * 8))
    decoded = name + bone + core + strikes + divs + struct.pack("<II", 0, 0) + sound_raw("new.wav")
    crypt = OriginalByteCrypt()
    return b"SANIMCONINFO".ljust(128, b"\0") + struct.pack("<I", 0x0200) + crypt.encode("CFG", decoded)


class AnimationCFGTests(unittest.TestCase):
    def test_decode_source_aligned_107(self):
        raw = sample_107()
        self.assertEqual(len(raw), 940)
        result = decode_cfg(raw, "test.cfg")
        self.assertEqual(result["status"], "CFG_METADATA_DECODED_NO_ANIMATION")
        self.assertEqual(result["core"]["references"]["clip_bin_candidate"], "test_attack.bin")
        self.assertEqual(result["core"]["end_key"], 4000)
        self.assertEqual(result["core"]["unit_time_raw"], 160)
        self.assertEqual(result["core"]["strikes"][0]["frame_key"], 2080)
        self.assertEqual(result["sound"]["sound_events"][0]["file"], "a.wav")
        self.assertEqual(result["bone_scale"], [])
        self.assertEqual(result["source_bytes"], 940)
        self.assertFalse(result["animation_clip_converted"])

    def test_dynamic_effect_payload_is_not_misparsed(self):
        result = decode_cfg(sample_107(3), "effect.cfg")
        self.assertEqual(result["status"], "PARTIAL_CFG_METADATA_EFFECTS_BLOCKED")
        self.assertEqual(result["effect_count"], 3)
        self.assertNotIn("bone_scale", result)
        self.assertGreater(result["opaque_tail_bytes"], 0)

    def test_version_200_uses_actual_cpp_bytecrypt(self):
        result = decode_cfg(sample_200(), "encoded.cfg")
        self.assertEqual(result["status"], "CFG_METADATA_DECODED_NO_ANIMATION")
        self.assertEqual(result["core"]["clip_name"], "new_attack.x")
        self.assertEqual(result["sound"]["sound_events"][0]["file"], "new.wav")
        self.assertEqual(result["effect_count"], 0)
        self.assertEqual(len(result["bytecrypt_source_sha256"]), 64)

    def test_wrong_header_and_truncation(self):
        bad = b"UNKNOWN".ljust(128, b"\0") + struct.pack("<I", 0x0107) + b"foobar"
        self.assertTrue(decode_cfg(bad)["status"].startswith("BLOCKED"))
        with self.assertRaises(CfgDecodeError):
            decode_cfg(sample_107()[:-1])
        with self.assertRaises(CfgDecodeError):
            decode_cfg(b"version https://git-lfs.github.com/spec/v1")

    def test_original_real_repo_examples(self):
        # These are native tracked 940/4300-byte files, not synthetic fixtures.
        for name, effects in [
            ("101_5f_enemy_boss_attack.cfg", 0),
            ("101_5f_enemy_boss_wait.cfg", 0),
            ("101_5f_enemy_boss_attack3.cfg", 7),
        ]:
            with self.subTest(name=name):
                original = (DIR / name).read_bytes()
                decoded = decode_cfg(original, name)
                self.assertEqual(decoded["file_type"], "SANIMCONINFO")
                self.assertEqual(decoded["version"], 0x0107)
                self.assertEqual(decoded["effect_count"], effects)
                self.assertEqual(decoded["core"]["unit_time_raw"], 160)
                if effects:
                    self.assertEqual(decoded["status"], "CFG_METADATA_DECODED_NO_ANIMATION")
                    self.assertEqual(len(decoded["effects"]), 7)
                    self.assertTrue(all(e["kind"] == "single" for e in decoded["effects"]))
                    keys = [e["tick"] for e in timeline(decoded)["events"]]
                    self.assertEqual(keys, sorted(keys))
                    self.assertEqual(decoded["sound"]["count"], 9)
                else:
                    self.assertEqual(decoded["status"], "CFG_METADATA_DECODED_NO_ANIMATION")


if __name__ == "__main__":
    unittest.main()
