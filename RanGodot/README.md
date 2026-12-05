# RanGodot — Godot 4.7.2 client preview (NOT game parity)

This separate Godot project is being built from RanClient assets and RanSource
semantics according to docs/godotport. The original DX9 mini client is not
embedded, and original servers/SQL have not been modified.

## Start the executable pilot

From the repo root, first run the RanPort commands in RanPort/README.md.
Then open RanGodot/project.godot with Godot 4.7.2 (standard) and launch F6/F5.
For automated syntax/import/smoke:

    godot --headless --editor --path RanGodot --import --quit
    godot --headless --path RanGodot --quit-after 10

The original-source diagnostic views are available in the preview:
- F8: inspector listing all 36 source XML layouts and their original CONTROL
  rectangle/UV metadata. This is not equivalent to the old interactive UI.
- F9: optional visible 29-frame native X skeleton rest-position markers
  when real Git LFS b_3lvl_f.x has been hydrated and converted using:
  python -m RanPort.cli convert --client-root RanClient --out RanGodot/generated --allow-rig-ir
  These are source bone/rest positions, not skinned/animated gameplay.
  The optional original rig JSON is generated/rigs/b_3lvl_f.rig.json.

The preview shows a clearly artificial grid, non-authoritative actor, WASD or
touch buttons, mouse/right-drag or touchscreen world-drag orbit, portrait HUD scaling, HP/MP/SP HUD, calibration minimap, skill bar,
inventory placeholders, quests, party, settings and UI-control/asset registry
inspectors. Legacy localization is available through AssetCatalog.legacy_text.

The Settings panel exposes a **read-only TCP test-server probe** with an
explicit address/port. It can split bounded NET_MSG_GENERIC frames but CANNOT
authenticate, select a character, enter a real RAN map, handle LZO envelopes or
control server characters. Do not confuse TCP connection with game login.

## Asset folder

RanGodot/generated is deliberately ignored by Git to avoid committing
multi-gigabyte assets, game backups or unvalidated generated files.
AssetCatalog expects generated/asset_catalog.json, ui_registry.json and
text_registry.json. All imported material/texture/animation/gameplay
references remain unverified until original-client golden fixtures pass.

## Platform commitments

The same Godot scene project targets desktop and a future Android port. Only
the initial Linux headless import/boot has a successful CI evidence record so
far; Windows, Android, iOS, macOS, live servers and original-asset parity are
not verified. See docs/godotport/14_BUILD_TEST_CI_AND_RELEASE.md.
