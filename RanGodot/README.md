# RanGodot — Godot 4.7.2 client preview (NOT game parity)

This separate Godot project is being built from RanClient assets and RanSource
semantics according to docs/godotport. The original DX9 mini client is not
embedded, and original servers/SQL have not been modified.

## Offline preview builds

The [player preview](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/49491185437)
includes 17 original player profiles, two interchangeable school outfits, six
fields and original animation sounds. See the [controls and build guide](../docs/godotport/28_PLAYER_AND_WORLD_PREVIEW.md)
for the exact scope and tests. Android uses a disposable debug key and the
separate package ID `com.ranjuver.godot.playerpreview`. Extract the desktop ZIP
before running RanGodot.exe on Windows or marking RanGodot.x86_64 executable
on Linux. Windows and Android still need device tests.

Use WASD or the arrows to move. Right-drag to orbit and use the wheel to zoom.
C and I open character and equipment views. M switches fields. K assigns visual
actions to 1 through 0. Use Menu for lighting and diagnostics. Accounts, actual
skills, inventory ownership and quests require the server.

## Start the executable pilot

From the repo root, follow the [player build steps](../docs/godotport/28_PLAYER_AND_WORLD_PREVIEW.md#reproduce) to install the generated scenes.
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
or placeholder avatar. The packaged preview projects navigation polygons
on the map. Local movement and clothing changes never update an account.
Legacy localization is available through AssetCatalog.legacy_text.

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
to assemble the selected players and worlds and create platform packages.
The job uses Godot 4.7.2 and matching templates, with SHA-256 checks on both downloads.
A fresh disposable Android signing key is generated for each run. Another debug
build can require a separate install. Keep production signing keys out of the repository.

See [the audit and remaining work](../docs/godotport/27_CORPUS_AND_OFFLINE_PREVIEW.md)
for the tested scope, original source gaps, and release requirements.
