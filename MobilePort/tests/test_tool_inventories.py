"""Small deterministic tests for static classification and editor scanner."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load " + str(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ledger = load_module("mobile_ledger", ROOT / "tools/generate_mobile_ledger.py")
editors = load_module("editor_ledger", ROOT / "tools/generate_editor_ledger.py")


class ClassificationTests(unittest.TestCase):
    def test_server_is_server_only(self):
        self.assertEqual("SERVER_ONLY_NOT_SHIPPED",
                         ledger.classify({"root": "SOURCE", "family": "ServerField"}))
        self.assertEqual("SERVER_ONLY_NOT_SHIPPED",
                         ledger.classify({"root": "CLIENT", "family": "DATABASE"}))

    def test_legacy_client_excluded(self):
        self.assertEqual("RETIRED_NOT_SHIPPED",
                         ledger.classify({"root": "CLIENT", "family": "LEGACY_WINDOWS_RUNTIME"}))

    def test_editors_are_studio_only(self):
        self.assertEqual("STUDIO_ONLY_REIMPLEMENT",
                         ledger.classify({"root": "SOURCE", "family": "EditorMobNpc"}))
        self.assertEqual("STUDIO_ONLY",
                         ledger.classify({"root": "CLIENT", "family": "EDITOR_ART"}))

    def test_client_requires_conversion(self):
        self.assertEqual("MOBILE_CONVERSION_REQUIRED",
                         ledger.classify({"root": "CLIENT", "family": "VFX"}))
        self.assertEqual("UNVERIFIED",
                         ledger.new_mobile_row({"path": "x.egp", "root": "CLIENT",
                                                 "family": "VFX"})["android_status"])


class EditorScanTests(unittest.TestCase):
    def test_module_tool_mapping(self):
        self.assertEqual("Mob and NPC", editors.module_tool("EditorMobNpc"))
        self.assertIn("CharEffect", editors.module_tool("DxEffect"))

    def test_scan_cpp_message_map(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            module = root / "EditorMobNpc"
            module.mkdir()
            (module / "resource.h").write_text(
                "#define IDC_DO_THING 301\n#define IDD_DIALOG 201\n", encoding="utf-8")
            (module / "EditorMobNpc.rc").write_text(
                "IDD_DIALOG DIALOG 0,0,40,40\nIDC_DO_THING PUSHBUTTON 0,0,30,30\n",
                encoding="utf-8")
            (module / "Handler.cpp").write_text(
                "ON_BN_CLICKED(IDC_DO_THING, &Editor::OnAction)\n"
                "switch(x) { case IDC_DO_THING: break; }\n", encoding="utf-8")
            defs, values, refs, handlers = editors.module_sources(module)
            self.assertIn("IDC_DO_THING", defs)
            self.assertEqual("301", values["IDC_DO_THING"])
            self.assertIn("IDC_DO_THING", refs)
            self.assertEqual(2, len(handlers["IDC_DO_THING"]))


if __name__ == "__main__":
    unittest.main()
