"""Original WLD fixture, body-relative seeks, native neighbor topology and bounds."""
import base64
import contextlib
import hashlib
import io
import json
from pathlib import Path
import shutil
import struct
import tempfile
import unittest
import zlib

from RanPort.Converters.bytecrypt import OriginalByteCrypt
from RanPort.Converters.world_navigation import (
    CELL_BYTES, NavigationDecodeError, audit_navigation, cell_geometry, decode_navigation, decode_world, main,
)


class NativeNavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads((Path(__file__).parent / "fixtures/original_navigation.json").read_text())
        cls.original = zlib.decompress(base64.b64decode(cls.fixture["data"]))
        cls.start = 138578 + 132
        cls.vertices = 11364
        cls.cells = 4205
        cls.cell_start = cls.start + 8 + cls.vertices * 12 + 4
        cls.link_start = cls.cell_start + CELL_BYTES * cls.cells
        cls.nonwalkable_fixture = json.loads((Path(__file__).parent / "fixtures/original_navigation_nonwalkable.json").read_text())
        cls.nonwalkable = zlib.decompress(base64.b64decode(cls.nonwalkable_fixture["data"]))

    def test_original_exact_bytes_cells_and_saved_graph(self):
        self.assertEqual(hashlib.sha256(self.original).hexdigest(), self.fixture["source_sha256"])
        self.assertEqual(len(self.original), self.fixture["source_bytes"])
        result = decode_navigation(self.original, self.fixture["source_path"])
        self.assertEqual(result["status"], "NATIVE_WORLD_NAVIGATION_DECODED")
        self.assertEqual(result["section_file_offset"], self.start)
        self.assertEqual(result["section_end_file_offset"], 1155178)
        self.assertEqual(result["section_sha256"], self.fixture["expected_section_sha256"])
        self.assertEqual(json.loads(json.dumps(result["topology"])), self.fixture["expected_topology"])
        self.assertEqual(result["cell_ids"], list(range(self.cells)))
        self.assertEqual(sum(link >= 0 for row in result["links"] for link in row), 9772)
        self.assertEqual(result["topology"]["connected_components"], 1)
        self.assertFalse(result["original_runtime_parity_verified"])

    def test_original_0200_bytecrypt_keeps_the_same_decoded_navigation(self):
        # Serializer mode changes at 0x0200; do not decrypt the fixed header.
        encoded = (self.original[:128] + struct.pack("<I", 0x0200)
                   + OriginalByteCrypt().encode("WLD", self.original[132:]))
        result = decode_navigation(encoded)
        self.assertEqual(result["section_sha256"], self.fixture["expected_section_sha256"])
        self.assertEqual(result["topology"]["cell_count"], self.cells)

    def test_corpus_retains_metadata_and_separate_incomplete_world_boundary(self):
        from RanPort.Converters.corpus import DECODERS
        self.assertIs(DECODERS[("WORLD", ".wld")], decode_world)
        result = decode_world(self.original)
        self.assertEqual(result["navigation"]["topology"]["cell_count"], self.cells)
        self.assertEqual(result["section_marks"]["navi"], self.start - 132)
        self.assertIn("REMAINDER_BLOCKED", result["status"])
        changed = bytearray(self.original)
        struct.pack_into("<I", changed, self.start, 9)
        self.assertIn("NAVIGATION_BLOCKED", decode_world(bytes(changed))["status"])
        changed[:8] = b"NOT.WLD!"
        self.assertEqual(decode_world(bytes(changed))["status"], "BLOCKED_WLD_VERSION_OR_MAGIC")

    def assert_bad_u32(self, offset, value, message):
        changed = bytearray(self.original)
        struct.pack_into("<I", changed, offset, value)
        with self.assertRaisesRegex(NavigationDecodeError, message):
            decode_navigation(bytes(changed))

    def test_bounded_mark_counts_presence_and_foreign_indices(self):
        self.assert_bad_u32(132 + 140, len(self.original), "SECTION_MARK_OUT_OF_BOUNDS")
        self.assert_bad_u32(self.start, 2, "PRESENCE_BOOL_INVALID")
        self.assert_bad_u32(self.start + 4, 0xffffffff, "VERTEX_COUNT_OUT_OF_BOUNDS")
        self.assert_bad_u32(self.cell_start - 4, 0xffffffff, "CELL_COUNT_OUT_OF_BOUNDS")
        self.assert_bad_u32(self.cell_start, 1, "CELL_ID_NOT_NATIVE_ARRAY_INDEX")
        self.assert_bad_u32(self.cell_start + 4, self.vertices, "TRIANGLE_INDEX_INVALID")
        self.assert_bad_u32(self.link_start, 2, "LINK_BOOL_INVALID")

    def test_native_edges_and_links_cannot_silently_change(self):
        changed = bytearray(self.original)
        struct.pack_into("<f", changed, self.cell_start + 16, 123456.0)
        with self.assertRaisesRegex(NavigationDecodeError, "SAVED_EDGE_VERTEX_MISMATCH"):
            decode_navigation(bytes(changed))
        # Corrupt an existing neighbor to another in-range cell, preserving the
        # byte framing. A bounds-only parser would accidentally accept this.
        cursor = self.link_start
        for _ in range(3):
            present = struct.unpack_from("<I", self.original, cursor)[0]
            cursor += 4
            if present:
                prior = struct.unpack_from("<I", self.original, cursor)[0]
                self.assert_bad_u32(cursor, 2 if prior != 2 else 3, "SAVED_LINK_GEOMETRY_MISMATCH")
                break
        else:
            self.fail("The checked original first cell should have a neighbor")

    def test_nonfinite_geometry_and_truncated_sections_fail(self):
        self.assert_bad_u32(self.start + 8, 0x7fc00000, "NONFINITE_VERTEX")
        for end in (0, 131, 287, self.start + 3, self.cell_start - 1,
                    self.link_start - 1, 1155177):
            with self.subTest(end=end), self.assertRaises(ValueError):
                decode_navigation(self.original[:end])

    def test_absent_navigation_has_no_invented_cells(self):
        changed = bytearray(self.original)
        struct.pack_into("<I", changed, self.start, 0)
        result = decode_navigation(bytes(changed))
        self.assertEqual(result["status"], "NATIVE_WORLD_NAVIGATION_ABSENT")
        self.assertEqual(result["section_bytes"], 4)
        self.assertEqual(result["triangles"], [])
        audit = audit_navigation(bytes(changed))
        self.assertFalse(audit["present"])
        self.assertEqual(audit["status"], "NATIVE_WORLD_NAVIGATION_AUDIT_ONLY")
        self.assertTrue(audit["strict_runtime_validation_passed"])
        self.assertFalse(audit["runtime_navigation_eligible"])
        self.assertEqual(zlib.decompress(base64.b64decode(audit["native_payload"]["data"])), b"\0" * 4)

    def test_original_reversed_and_vertical_cells_are_not_zero_area(self):
        fixture = json.loads((Path(__file__).parent / "fixtures/native_navigation_blocked_cells.json").read_text())
        self.assertEqual(len(fixture["records"]), 6)
        for sample in fixture["records"]:
            with self.subTest(source=sample["source"], cell=sample["cell_index"]):
                record = base64.b64decode(sample["record_base64"])
                self.assertEqual(len(record), CELL_BYTES)
                self.assertEqual(hashlib.sha256(record).hexdigest(), sample["record_sha256"])
                native_id, *triangle = struct.unpack_from("<4I", record)
                self.assertEqual(native_id, sample["cell_index"])
                self.assertEqual(triangle, [v["index"] for v in sample["vertices"]])
                points = [struct.unpack("<3f", base64.b64decode(v["raw_base64"])) for v in sample["vertices"]]
                geometry = cell_geometry(points)
                self.assertEqual(geometry["classification"], sample["expected_classification"])
                self.assertAlmostEqual(geometry["area_3d"], sample["expected_area3d"])
                self.assertGreater(geometry["area_3d"], 0.0)
                saved_normal_y = struct.unpack_from("<f", record, 104)[0]
                if geometry["classification"] == "VERTICAL_HEIGHTFIELD":
                    self.assertEqual(saved_normal_y, 0.0)
                else:
                    self.assertLess(saved_normal_y, 0.0)

    def test_degenerate_runtime_cell_reports_exact_indices_and_source_offset(self):
        changed = bytearray(self.original)
        triangle = struct.unpack_from("<3I", changed, self.cell_start + 4)
        # Different indices but genuinely collinear 3D points. This is distinct
        # from the vertical, positive-area triangles in the source fixtures.
        for i, vertex in enumerate(triangle):
            struct.pack_into("<3f", changed, self.start + 8 + vertex * 12, float(i), 0.0, 0.0)
        with self.assertRaises(NavigationDecodeError) as captured:
            decode_navigation(bytes(changed))
        error = captured.exception
        self.assertEqual(error.code, "NAVI_ZERO_AREA_3D")
        self.assertEqual(error.diagnostics["cell_index"], 0)
        self.assertEqual(error.diagnostics["record_file_offset"], self.cell_start)
        self.assertEqual(error.diagnostics["triangle"], list(triangle))
        self.assertEqual(error.diagnostics["area_3d"], 0.0)
        self.assertFalse(error.diagnostics["original_loader_rejects_orientation"])
        self.assertFalse(error.diagnostics["runtime_navigation_eligible"])

    def test_next_wld_mark_is_not_navigation_payload_eof(self):
        result = decode_navigation(self.original)
        gap = result["next_mark_body_offset"] + 132 - result["section_end_file_offset"]
        self.assertEqual(gap, result["unparsed_bytes_before_next_mark"])
        self.assertGreater(gap, 0)
        self.assertIn("NavigationMesh", result["section_scope"])

    def test_audit_preserves_entire_original_nonwalkable_graph_and_bytes(self):
        fixture = self.nonwalkable_fixture
        self.assertEqual(hashlib.sha256(self.nonwalkable).hexdigest(), fixture["source_sha256"])
        self.assertEqual(len(self.nonwalkable), fixture["source_bytes"])
        with self.assertRaises(NavigationDecodeError) as strict:
            decode_navigation(self.nonwalkable, fixture["source_path"])
        self.assertEqual(strict.exception.code, "NAVI_REVERSED_HEIGHTFIELD_WINDING")
        self.assertEqual(strict.exception.diagnostics["cell_index"], 13)
        result = audit_navigation(self.nonwalkable, fixture["source_path"])
        self.assertEqual(result["status"], "NATIVE_WORLD_NAVIGATION_AUDIT_ONLY")
        self.assertFalse(result["runtime_navigation_eligible"])
        self.assertFalse(result["strict_runtime_validation_passed"])
        self.assertEqual(result["cell_classifications"], {"UPWARD_HEIGHTFIELD": 263,
            "VERTICAL_HEIGHTFIELD": 40, "REVERSED_HEIGHTFIELD_WINDING": 7})
        self.assertEqual(len(result["orientation_issues"]), 47)
        self.assertEqual(len(result["vertices"]), 930)
        self.assertEqual(result["cell_ids"], list(range(310)))
        self.assertEqual(len(result["triangles"]), 310)
        self.assertEqual(len(result["links"]), 310)
        self.assertTrue(result["topology"]["geometric_edges_match_all_saved_links"])
        self.assertEqual(result["topology"]["connected_components"], 1)
        payload = zlib.decompress(base64.b64decode(result["native_payload"]["data"]))
        self.assertEqual(payload, self.nonwalkable[result["section_file_offset"]:result["section_end_file_offset"]])
        self.assertEqual(hashlib.sha256(payload).hexdigest(), result["section_sha256"])
        json.dumps(result, allow_nan=False)

    def test_audit_does_not_relax_structural_bounds_or_mutate_good_graph(self):
        strict = decode_navigation(self.original)
        audit = audit_navigation(self.original)
        for key in ("vertices", "triangles", "cell_ids", "links", "topology", "section_sha256"):
            self.assertEqual(audit[key], strict[key])
        self.assertEqual(audit["orientation_issue_count"], 0)
        self.assertTrue(audit["strict_runtime_validation_passed"])
        self.assertFalse(audit["runtime_navigation_eligible"])
        for offset, value, code in ((self.link_start, 2, "LINK_BOOL_INVALID"),
                                    (self.cell_start + 4, self.vertices, "TRIANGLE_INDEX_INVALID"),
                                    (self.start + 8, 0x7fc00000, "NONFINITE_VERTEX")):
            changed = bytearray(self.original)
            struct.pack_into("<I", changed, offset, value)
            with self.subTest(code=code), self.assertRaisesRegex(NavigationDecodeError, code):
                audit_navigation(bytes(changed))

    @unittest.skipUnless(shutil.which("godot"), "Godot required for audit/runtime boundary")
    def test_real_runtime_importer_rejects_even_structurally_valid_audit_output(self):
        from RanPort.Converters.character_build import invoke
        scripts = Path(__file__).resolve().parents[1] / "Converters"
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            (project / "project.godot").write_text('config_version=5\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
            shutil.copyfile(scripts / "import_native_world.gd", project / "import_native_world.gd")
            for name, raw in (("valid", self.original), ("nonwalkable", self.nonwalkable)):
                (project / (name + ".json")).write_text(json.dumps(audit_navigation(raw), allow_nan=False))
            script = project / "audit_boundary.gd"
            script.write_text('''extends SceneTree
const Importer = preload("res://import_native_world.gd")
func _initialize() -> void:
    for filename in ["valid", "nonwalkable"]:
        var data: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://" + filename + ".json"))
        var result: Dictionary = Importer.import_native_navigation(data)
        if result.report.state != "INVALID_NATIVE_NAVIGATION" or result.mesh.get_polygon_count() != 0:
            push_error("Audit output crossed the runtime import boundary")
            quit(1)
            return
    print("NATIVE_NAVIGATION_AUDIT_BOUNDARY_PASS")
    quit(0)
''')
            log = invoke(shutil.which("godot"), project, script, [], "NATIVE_NAVIGATION_AUDIT_BOUNDARY_PASS")
            self.assertNotIn("ERROR:", log)

    def test_direct_cli_cannot_overwrite_original_input(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "original.wld"
            source.write_bytes(self.original)
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as captured:
                main(["--source", str(source), "--out", str(source), "--audit"])
            self.assertEqual(captured.exception.code, 2)
            self.assertEqual(source.read_bytes(), self.original)


if __name__ == "__main__":
    unittest.main()
