"""Small byte-level parser fixtures; full asset parity is a separate gate."""
from __future__ import annotations

import pathlib
import tempfile
import unittest

from RanPort.Converters.ui import (
    UIConversionError, build_ui_registry, decode_xml, encode_xml, parse_layout, recover_layout
)


XML = b"""<?xml version="1.0" encoding="utf-8"?>
<INTERFACE>
// Original style comment
<CONTROL Local="Common" Id="HP_GAUGE">
 <WINDOW_POS X="1" Y="2" W="120" H="16" />
 <TEXTURE SizeX="256" SizeY="128">health.dds</TEXTURE>
 <TEXTURE_POS X="64" Y="0" W="120" H="16" />
</CONTROL>
<CONTROL Local="Filipino" Id="HP_GAUGE">
 <WINDOW_POS X="3" Y="4" W="120" H="16" />
</CONTROL>
</INTERFACE>"""


class UIConverterTests(unittest.TestCase):
    def test_byte_codec_wraparound_and_inverse(self):
        raw = bytes(range(256))
        self.assertEqual(decode_xml(encode_xml(raw)), raw)
        self.assertEqual(encode_xml(decode_xml(raw)), raw)

    def test_nor_and_encoded(self):
        normal = parse_layout(XML, encoded=False, source="normal.xml")
        encrypted = parse_layout(encode_xml(XML), encoded=True, source="normal.xml")
        self.assertEqual(normal, encrypted)
        self.assertEqual(normal[0]["id"], "HP_GAUGE")
        self.assertAlmostEqual(normal[0]["uv"]["u0"], 64.25 / 256)
        self.assertAlmostEqual(normal[0]["uv"]["v0"], 0.25 / 128)
        self.assertAlmostEqual(normal[0]["uv"]["du"], 120 / 256)

    def test_broken_root_recovers_but_reports_warning(self):
        malformed = XML.replace(b"</INTERFACE>", b"<NONSENSE></INTERFACE>")
        rows, warnings, blockers = recover_layout(malformed, encoded=False, source="broken.xml")
        self.assertEqual(len(rows), 2)
        self.assertTrue(warnings)
        self.assertFalse(blockers)

    def test_pointer_rejected(self):
        with self.assertRaisesRegex(UIConversionError, "POINTER_ONLY"):
            parse_layout(b"version https://git-lfs.github.com/spec/v1\n", encoded=False, source="z.xml")

    def test_list_case_and_locale_override(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "XMLList.ini").write_text(
                "[XML_LIST]\nNOR=Normal.xml\nENC=ENCRYPTED.XML\n",
                encoding="utf-8"
            )
            (root / "normal.xml").write_bytes(XML)
            (root / "encrypted.xml").write_bytes(encode_xml(XML))
            data = build_ui_registry(root, locale="Filipino")
            self.assertEqual(data["layout_count"], 2)
            self.assertEqual(data["control_count"], 4)
            self.assertEqual(data["effective_controls"]["HP_GAUGE"]["position"]["x"], 3)
            self.assertFalse(data["blockers"])


if __name__ == "__main__":
    unittest.main()
