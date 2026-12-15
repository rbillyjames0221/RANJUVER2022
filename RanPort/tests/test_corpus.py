from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import struct
import unittest

from RanPort.Converters import animation_cfg, character_config, corpus, world_geometry
from RanPort.Converters.skin_piece import PieceError
from RanPort.tests.test_animation_cfg import sample_107
from RanPort.tests.test_asset_phase3 import u, f, s, hdr
from RanPort.tests.test_full_asset_batches import lfs_payload


class CorpusTests(unittest.TestCase):
    def test_missing_bad_and_verified_cache_and_repair(self):
        with TemporaryDirectory() as tmp:
            d = Path(tmp)
            root, out, objects = d / "input", d / "out", d / "objects"
            source = root / "RAN EP7/data/animation/test.cfg"
            source.parent.mkdir(parents=True)
            raw = sample_107()
            source.write_bytes(lfs_payload(raw))
            oid = hashlib.sha256(raw).hexdigest()
            cache = objects / oid[:2] / oid[2:4] / oid
            cache.parent.mkdir(parents=True)

            def run():
                corpus.run(root, out, objects=objects)
                return json.loads((out / "corpus.json").read_bytes())["files"][0]

            self.assertEqual(run()["state"], "LFS_MISSING")
            cache.write_bytes(bytes(len(raw)))
            self.assertEqual(run()["state"], "FAILED")
            cache.write_bytes(raw)
            row = run()
            self.assertTrue(row["verified_lfs"])
            file = out / row["folder"] / "data.json"
            old = file.stat().st_mtime_ns
            self.assertEqual(run(), row)
            self.assertEqual(file.stat().st_mtime_ns, old)
            file.write_bytes(b"corrupt")
            self.assertEqual(run(), row)
            self.assertEqual(corpus.digest(file), row["outputs"]["data.json"])
            self.assertEqual(source.read_bytes(), lfs_payload(raw))

    def test_exclusions_and_path_boundaries(self):
        with TemporaryDirectory() as tmp:
            d = Path(tmp)
            root = d / "client"
            (root / "Database").mkdir(parents=True)
            (root / "Database/hidden.cfg").write_bytes(sample_107())
            self.assertEqual(corpus.run(root, d / "out")["states"], {"EXCLUDED": 1})
            with self.assertRaises(ValueError):
                corpus.run(root, root / "generated")

    def test_effect_types_and_corrupt_repeated_type(self):
        prefix = sample_107(2)[:-len(b"opaque_class_payload")]
        raw = prefix + u(1, 1, 0x100, 28, 1, 16, 80, 3, 130, 1, 0xffffff)
        raw += u(3, 3, 0x100, 32) + b"face.dds".ljust(32, b"\0") + u(0)
        cfg = animation_cfg.decode_cfg(raw)
        self.assertEqual(cfg["effects"][1]["texture"], "face.dds")
        self.assertEqual([(e["kind"], e["tick"]) for e in animation_cfg.timeline(cfg)["events"]],
                         [("sound", 128), ("strike", 2080), ("effect", 2560), ("effect_end", 12800)])
        broken = prefix + u(1, 2) + raw[len(prefix)+8:]
        self.assertEqual(animation_cfg.decode_cfg(broken)["status"], "PARTIAL_CFG_METADATA_EFFECTS_BLOCKED")

    def test_character_bounds_scales_and_unknown_tail(self):
        raw = hdr("default", 0x108) + u(0) + s("rig.x") + u(0)
        raw += f(1, 0) + u(1) + f(20, 7) + u(1) + f(1, 2, 3) + s("head") + u(0, 1, 0, 0)
        cfg = character_config.decode_chf(raw)
        self.assertEqual(cfg["bone_scales"][0], {"name": "head", "scale": [1, 2, 3]})
        self.assertFalse(cfg["world_object"])
        self.assertEqual(character_config.decode_chf(raw + b"raw")["tail_hex"], "726177")

    def test_collision_tree_and_out_of_range(self):
        node = f(1, 1, 1, 0, 0, 0)
        child = node + u(0, 0, 0)
        raw = node + u(0xffffffff, 1) + child + u(0)
        self.assertEqual(world_geometry.collision_tree(character_config.Reader(raw), 1), ([0], 2, 72))
        for bad in (raw[:-1], node + u(1, 0, 0), node + u(0, 5, 0)):
            with self.assertRaises(PieceError):
                world_geometry.collision_tree(character_config.Reader(bad), 1)
        mesh = dict(positions=[(0,0,0), (1,0,0), (0,1,0)], indices=[2,1,0], collision_faces=[0])
        self.assertEqual(struct.unpack("<4sII9f", world_geometry.collision_blob([mesh])),
                         (b"RCOL", 1, 1, 0,1,0, 1,0,0, 0,0,0))
