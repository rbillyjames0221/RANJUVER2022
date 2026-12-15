# RanGodot — Godot 4.7.2 offline client preview

The current implementation renders original RanClient characters, selected
animated equipment and converted fields, with original data and interface
artwork. It also contains a source-backed native transport/session subset.
**The complete MMO port, original UI/feature parity and production release are
still unfinished.** Original RanClient/RanSource content and authoritative
servers remain unchanged.

Start with the [integrated checkpoint](../docs/godotport/33_INTEGRATED_PORT_CHECKPOINT.md)
for current scope, branch evidence, reproduction and remaining acceptance gates.
Earlier [player preview evidence](../docs/godotport/28_PLAYER_AND_WORLD_PREVIEW.md)
and [full asset audit](../docs/godotport/29_ACCESSORY_AUDIT.md) are historical
checkpoints, not current completion percentages.

## Current runtime

| Area | Implemented scope | Detailed evidence |
| --- | --- | --- |
| Players | 17 original profiles, four distinct six-part assemblies, two mixable school outfits and native animation clips | [Player baseline](../docs/godotport/28_PLAYER_AND_WORLD_PREVIEW.md) |
| Equipment | Six cloak, wing and weapon links, independent animation, source body masks, hand/back placement and synchronized field/wardrobe previews | [Animated equipment](../docs/godotport/30_ANIMATED_EQUIPMENT.md) |
| Items and skills | All 14,561 supplied item records and 832 skill definitions; 14,960 resolved icons from 99 original atlas sheets | [Native data and UI](../docs/godotport/31_NATIVE_DATA_UI.md) |
| Interface behavior | Inventory footprints and native wearer slots, character statistics/appearance, skills, search/paging, tooltips and revision-checked drag/drop; one validated model drives windows and original gauges | [UI contracts and tests](../docs/godotport/31_NATIVE_DATA_UI.md) |
| Worlds | Asynchronous preview travel, six school scenes with 38,443 original navigation cells and source collision, plus a read-only browser for all 120 native maps, gates and schedule counts | [Original world navigation](../docs/godotport/35_ORIGINAL_WORLD_NAVIGATION.md) |
| NPCs and monsters | All 1,050 supplied crow definitions; Grocery Merchant and Little Hooligan render with original skins/textures/clips; bounded source-layout anchors | [Creature evidence](../docs/godotport/32_NATIVE_CROW_CATALOG.md) |
| Quests and dialogue | Search all 882 source quest definitions and 313 NPC graphs; inspect original objectives/rewards and manually preview original page links; clicking an installed NPC opens its source dialogue | [Original narrative data](../docs/godotport/34_NATIVE_QUEST_DIALOGUE.md), [UI behavior](../docs/godotport/31_NATIVE_DATA_UI.md#original-quest-and-dialogue-preview) |
| Networking | Native framing, LZO, credential transform, handshake/roster/Field request layouts and real local TCP fixtures; production authority stays locked | [Protocol contracts](../RanPort/Protocol/README.md) |

Catalog records never grant owned inventory or learned skills. Item/skill/stat
commands require an explicitly supported session capability and wait for accepted
state. Source creature anchors do not run AI, vendor transactions, combat, drops
or spawn scheduling. Dialogue and quest content browsing never accepts a quest,
evaluates conditions, executes a shop action or grants a reward. A listed map is available for preview only when its
converted scene is installed and its conversion gates pass. Full exterior/world
behavior and original movement-controller parity remain separate acceptance work.

## Controls and diagnostic views

- WASD or arrow keys: local movement. Right-drag: orbit. Mouse wheel: zoom.
- C: character statistics and appearance. I: Bag, Browse items and Try on.
- K: skills, original skill catalog and local animation shortcuts. Keys 1–0
  activate assigned local poses or supported learned-skill requests.
- M: navigation map, installed preview travel and the original world catalog.
  Gate details are read-only. R toggles walk/run; Escape closes a window.
- Quests in the menu: search source quests and NPC dialogues. Click an installed
  NPC to inspect its original dialogue, select a choice to inspect its metadata,
  then use **Preview linked page** to follow a source text link offline.
- Menu: the other client windows, local lighting, settings and diagnostics.
- F8: original XML rectangle/UV inspector for 36 source layouts. This preserves
  layout metadata; the remaining original event handlers still need porting.
- F9: optional native X rest-hierarchy markers when the corresponding source rig
  JSON is installed. Generate this diagnostic with `--allow-rig-ir` on the
  bounded RanPort conversion command after hydrating its original skeleton.

The Settings panel retains an explicit-address, read-only TCP probe. Programmatic
native session APIs and their local fixtures are documented separately in
RanPort/Protocol; a complete production login/lobby interface is not implemented.

## Build from source

Run from the repository root with Python 3.12+, Git LFS, Assimp (CLI or supported
shared library) and Godot **4.7.2 standard**. Each `--work` directory must be new
and outside the original client and generated output.

```sh
python -m pip install -r RanPort/requirements.txt
python -m RanPort.cli convert --client-root RanClient --out RanGodot/generated --max-conversions 10
python -m RanPort.cli verify --out RanGodot/generated
python -m RanPort.Converters.player_preview --work /tmp/ran-players --fetch
python -m RanPort.Converters.accessory_preview --work /tmp/ran-accessories --fetch
python -m RanPort.Converters.game_catalog --fetch
python -m RanPort.Converters.world_catalog --registry 'RanClient/RAN EP7/data/glogic/mapslist.mst' --out RanGodot/generated/world_catalog.json --fetch
python -m RanPort.Converters.crow_catalog --fetch
python -m RanPort.Converters.crow_preview --work /tmp/ran-crows --fetch
python -m RanPort.Converters.campus_preview --work /tmp/ran-campuses --fetch --exteriors
python -m RanPort.Converters.narrative_catalog --fetch
python RanPort/Protocol/native_fixture.py
godot --headless --editor --path RanGodot --import --quit
godot --path RanGodot
```

The campus command above includes three original first-floor interiors and
three school exteriors; omitting `--exteriors` builds the interiors only.
Build the narrative catalog after campuses so cross-reference evidence records
the final world catalog. Only scenes with accepted textured geometry, collision and
navigation enter the playable roster. The installed scene count comes from
`generated/roster.json`; it must not be inferred from the 120-entry map catalog.

The generated directory is deliberately ignored by Git. Runtime inputs include
`asset_catalog.json`, `ui_registry.json`, `text_registry.json`, `roster.json`,
`items.json`, `skills.json`, `accessories.json`, `world_catalog.json` and the crow
catalog/preview/placement files. `quest_catalog.json` and `dialogue_catalog.json`
are compact indexes; individual `narrative/quests/*.json` and
`narrative/dialogues/*.json` are loaded on selection. Detailed item/skill source evidence is retained
under `generated/catalog_audit/`; compact runtime rows keep UI fields. Selected
builders verify source LFS hashes and lengths and stage copies without changing
the original client pointers.

Without the selected scene builders, the project keeps its calibration
world/avatar and displays missing catalogs as unavailable. The bounded registry
pipeline is enough for source-only import/UI/protocol smoke tests; it does not
install the rendered human/creature/world corpus.

## Verification and packages

The [lightweight scene-check workflow](../.github/workflows/ran-godot-scene-check.yml)
runs with the bounded ten-asset staging output. It checks actual main-scene boot,
seven HUD panels, original XML layout geometry, compression, native receive
fixtures, UI state and local TCP sessions without requiring the large catalogs.

The [integrated preview workflow](../.github/workflows/ran-godot-preview.yml)
builds selected original assets, runs the data-bound UI/character/equipment/world
checks, captures real frames and packages desktop/Android previews. It pins
Godot 4.7.2 and matching export templates with SHA-256 verification. For local
checks after building the corresponding assets:

```sh
godot --headless --path RanGodot --script res://scripts/test_ui_smoke.gd
godot --headless --path RanGodot --script res://scripts/test_data_bound_ui.gd
godot --headless --path RanGodot --script res://scripts/test_player_ui.gd
godot --headless --path RanGodot --script res://scripts/test_accessory_integration.gd
godot --headless --path RanGodot --script res://scripts/test_world_catalog_ui.gd
godot --headless --path RanGodot --script res://scripts/test_native_protocol.gd
godot --headless --path RanGodot --script res://scripts/test_native_narrative.gd
godot --headless --path RanGodot --script res://scripts/test_crow_pick.gd
```

Rendering tests require an actual display, such as Xvfb with Mesa. Successful
headless parsing does not substitute for their image checks. Godot can also exit
zero after a script error, so inspect error output and require each test's pass
marker.

Android uses a disposable debug key and package ID
`com.ranjuver.godot.playerpreview`; a differently signed debug build may need a
separate installation. Extract desktop packages before launching their
executables. Windows play tests, Android/iOS hardware validation, original-client
golden comparisons, complete online gameplay and production signing remain
release gates. The earlier [checkpoint-28 build run](https://github.com/rbillyjames0221/RANJUVER2022/actions/runs/49491185437)
is historical evidence rather than the current integrated build.
