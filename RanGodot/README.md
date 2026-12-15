# RanGodot — Godot 4.7.2 client preview (NOT game parity)

This separate Godot project is being built from RanClient assets and RanSource
semantics according to docs/godotport. The original DX9 mini client is not
embedded, and original servers/SQL have not been modified.

## Offline preview builds

The [verified build](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/49482236253)
contains the original waiting room, an animated mob_egg test avatar and the preview HUD.
Android is debug-signed for ARM64 and x86-64. Extract the desktop ZIP before starting
RanGodot.exe on Windows. On Linux, mark RanGodot.x86_64 executable after extracting.
The Windows and Android packages still need on-device testing.

Use WASD, the arrow keys, touch controls or click a reachable floor point.
Right-drag to orbit. The test spawn comes from the generated navigation mesh.
The F8 inspector shows the original layout geometry. Gameplay and accounts remain offline.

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

When generated/world.tscn is available with source collision and baked navigation,
the scene loads that world. A generated/character.tscn with a compatible whole-body
idle clip replaces the capsule. Otherwise the client keeps its calibration grid
or placeholder avatar. The preview supports WASD or
touch buttons, mouse/right-drag or touchscreen world-drag orbit, portrait HUD scaling, HP/MP/SP HUD, calibration minimap, skill bar,
inventory placeholders, quests, party, settings and UI-control/asset registry
inspectors. Legacy localization is available through AssetCatalog.legacy_text.

The Settings panel exposes a **read-only TCP test-server probe** with an
explicit address/port. It validates bounded NET_MSG_GENERIC headers and
plain or LZO1X batches. No credentials or gameplay packets are sent.
Server authentication, character selection and field entry remain unverified.

## Asset folder

RanGodot/generated is deliberately ignored by Git to avoid committing
multi-gigabyte assets, game backups or unvalidated generated files.
AssetCatalog expects generated/asset_catalog.json, ui_registry.json and
text_registry.json. All imported material/texture/animation/gameplay
references remain unverified until original-client golden fixtures pass.

## Rebuild and test

Run the [offline preview workflow](../.github/workflows/ran-godot-preview.yml)
to generate the two scenes from verified source files and create platform packages.
The job uses Godot 4.7.2 and matching templates, with SHA-256 checks on both downloads.
A fresh disposable Android signing key is generated for each run. Another debug
build can require a separate install. Keep production signing keys out of the repository.

See [the audit and remaining work](../docs/godotport/27_CORPUS_AND_OFFLINE_PREVIEW.md)
for the tested scope, original source gaps, and release requirements.
