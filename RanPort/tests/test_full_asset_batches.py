import hashlib
import pathlib
import tempfile
import unittest

from RanPort.Converters.full_asset_batches import BatchError, make_plan, validate_batch


def lfs_payload(data: bytes) -> bytes:
    return (b"version https://git-lfs.github.com/spec/v1\n"
            + b"oid sha256:" + hashlib.sha256(data).hexdigest().encode() + b"\n"
            + b"size " + str(len(data)).encode() + b"\n")


class BatchPlannerTests(unittest.TestCase):
    def test_all_input_paths_get_explicit_disposition_even_when_filtered(self):
        with tempfile.TemporaryDirectory() as temp:
            client = pathlib.Path(temp) / "RanClient"
            textures = client / "RAN EP7" / "textures"
            textures.mkdir(parents=True)
            for i in range(4):
                (textures / ("%02d.dds" % i)).write_bytes(lfs_payload(b"x" * (5 + i)))
            (textures / "real.png").write_bytes(b"png")
            (client / "Database").mkdir()
            (client / "Database" / "other.bak").write_bytes(b"private")
            data = make_plan(client, max_batch_bytes=12, max_batch_files=2)
            self.assertEqual(data["full_client_total_files"], 6)
            self.assertEqual(data["planned_lfs_objects"], 4)
            self.assertEqual(data["batch_count"], 3)
            self.assertEqual(sum(x["file_count"] for x in data["batches"]), 4)
            self.assertEqual(data["state_counts"]["PRESENT_SOURCE_BYTES_UNVERIFIED"], 1)
            self.assertEqual(data["state_counts"]["EXCLUDED_NOT_PLAYER_ASSET"], 1)
            self.assertFalse(validate_batch(client, data["batches"][0])["ok"])
            selected = make_plan(client, max_batch_bytes=10, families={"WORLD"})
            self.assertEqual(selected["planned_lfs_objects"], 0)
            self.assertEqual(selected["state_counts"]["NOT_SELECTED_FAMILY"], 5)

    def test_declared_sha256_verified_after_hydration_with_corruption_detection(self):
        with tempfile.TemporaryDirectory() as temp:
            client = pathlib.Path(temp) / "RanClient"
            textures = client / "RAN EP7" / "textures"
            textures.mkdir(parents=True)
            original = b"123456"
            source = textures / "source.dds"
            source.write_bytes(lfs_payload(original))
            plan = make_plan(client, max_batch_bytes=8)
            batch = plan["batches"][0]
            self.assertFalse(validate_batch(client, batch)["ok"])
            source.write_bytes(original)
            self.assertTrue(validate_batch(client, batch)["ok"])
            source.write_bytes(b"bad")
            self.assertFalse(validate_batch(client, batch)["ok"])

    def test_malformed_budget_and_oversize_are_blockers(self):
        with tempfile.TemporaryDirectory() as temp:
            client = pathlib.Path(temp) / "RanClient"
            textures = client / "RAN EP7" / "textures"
            textures.mkdir(parents=True)
            (textures / "too_big.dds").write_bytes(lfs_payload(b"0" * 50))
            plan = make_plan(client, max_batch_bytes=10)
            self.assertEqual(plan["planned_lfs_objects"], 0)
            self.assertEqual(plan["state_counts"]["BLOCKED_SINGLE_OBJECT_EXCEEDS_BATCH_LIMIT"], 1)
            with self.assertRaises(BatchError):
                make_plan(client, max_batch_bytes=0)


if __name__ == "__main__":
    unittest.main()
