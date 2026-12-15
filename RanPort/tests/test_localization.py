"""Localization TEXT decoder: language, indexes, recovery and pointers."""
import pathlib
import tempfile
import unittest

from RanPort.Converters.localization import build_text_registry, parse_text
from RanPort.Converters.ui import UIConversionError, TEXT_RESOURCE_XML


TEXT = b"""<TEXT>
<SENTENSE Ver="1" Id="FAILED"><VALUE Lang="Common">Wrong.</VALUE>
<VALUE Lang="Common">Retry.</VALUE><VALUE Lang="Filipino">Mali.</VALUE></SENTENSE>
<WORD Ver="1" Id="CLASS"><VALUE Lang="Common" Index="0">Brawler</VALUE>
<VALUE Lang="Common" Index="1">Archer</VALUE></WORD></TEXT>"""


class TextTests(unittest.TestCase):
    def test_preserves_every_value_index_version(self):
        value = parse_text(TEXT, "gameextext.xml")
        self.assertEqual(value["state"], "DECODED_UNVERIFIED")
        self.assertEqual(len(value["records"]), 2)
        self.assertEqual(value["records"][0]["version"], "1")
        self.assertEqual([v["value"] for v in value["records"][0]["values"]],
                         ["Wrong.", "Retry.", "Mali."])
        self.assertEqual([v["index"] for v in value["records"][1]["values"]],
                         ["0", "1"])

    def test_bad_xml_wrapper_recovers_with_warning(self):
        result = parse_text(TEXT.replace(b"</TEXT>", b"<FAIL></TEXT>"), "gameword.xml")
        self.assertEqual(len(result["records"]), 2)
        self.assertEqual(result["state"], "DECODED_RECOVERED_UNVERIFIED")
        self.assertTrue(result["warnings"])

    def test_missing_record_blocks(self):
        result = parse_text(TEXT.replace(b"</WORD>", b""), "gameword.xml")
        self.assertEqual(result["state"], "PARTIAL_DECODED_BLOCKED")
        self.assertTrue(result["blockers"])

    def test_five_files_and_locale(self):
        with tempfile.TemporaryDirectory() as d:
            folder = pathlib.Path(d)
            for name in TEXT_RESOURCE_XML:
                (folder / name).write_bytes(TEXT)
            result = build_text_registry(folder, "Filipino")
            self.assertEqual(result["source_count"], 5)
            self.assertEqual(result["record_count"], 10)
            self.assertEqual(result["effective"]["FAILED"][0]["value"], "Mali.")
            self.assertEqual(result["effective"]["CLASS"][0]["value"], "Brawler")
            self.assertEqual(len(result["duplicate_records"]), 8)

    def test_lfs_pointer_not_a_text_record(self):
        with self.assertRaisesRegex(UIConversionError, "POINTER_ONLY"):
            parse_text(b"version https://git-lfs.github.com/spec/v1\n", "a.xml")


if __name__ == "__main__":
    unittest.main()
