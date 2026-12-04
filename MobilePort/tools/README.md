# Original source coverage developer commands

python MobilePort/tools/generate_mobile_ledger.py
python MobilePort/tools/generate_mobile_ledger.py --validate-only
python MobilePort/tools/generate_editor_ledger.py
python -m unittest discover -s MobilePort/tests -v

Generated CSV/JSON reports are ignored by Git by default and have zero verified Android/iOS fields. The mobile ledger reads the 71 CSV shards under docs/godotport/generated/manifest and asserts the 59,351 baseline. Never edit the original checked-in shards to fake parity. The editor ledger reads actual RanSource Editor*.rc, resource.h and C++ message maps; it records candidates and unverified action handlers, not a running editor. Its completeness is limited by code scanning and must be reconciled against real original application menus, dialog initialization and runtime actions.

Full mobile editing architecture and mandatory original effect/character editor mapping: docs/sld3-bgfx-android/07_UNIFIED_EDITING_STUDIO.md.
