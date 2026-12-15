# Native data-bound client UI

Checkpoint: 2026-12-16. These windows extend the offline Godot client with original catalogs, original atlas artwork and validated presentation state. They do not establish complete original UI behavior or a live game session.

## Shipped behavior

| Window | Implemented behavior | Source contract |
| --- | --- | --- |
| Inventory / Bag | Six columns, ten visible rows per page, locked rows, footprint selection, page-seam clipping, stack labels, tooltips, twelve wearer controls and revision-checked drag/drop | `GLInventory.h`, `InventoryPage.cpp`, `InventoryPageWear.cpp`, `GLItemDef.h` |
| Inventory / Browse items | Search names, descriptions and IDs; category filters; sixty results per page; original icons; item dimensions, requirements and native prices | `Item.isf`, `ItemStrtable.txt`, `SITEMBASIC`, `SSUIT`, `SDRUG` |
| Inventory / Try on | Real rendered character; profile and clothing selection; rotation; compatible original accessories; remove accessory | Existing roster conversion and `AccessoryRig` |
| Character / Statistics | Server-state values, available attribute points, native plus-button artwork and request-only allocation | `CharacterWindow.cpp`, `CharacterWindowMsg.cpp` |
| Character / Appearance | Separate animated preview with the selected garments and accessory masks preserved | The same original rig and converted accessory data as the field character |
| Skills | Four category pages, learned state, level limits, hidden-until-learned filtering, requirements, request-only learning and casting | `SkillWindow.cpp`, `SkillPage.cpp`, `SkillSlot.cpp`, `GLogixExPC.cpp` |
| Skills / Browse skills | Search all original definitions, original icon crops, level selection, base cooldown, costs, learning points and prerequisites | `skill.ssf`, `SkillStrTable.txt`, `SSKILLBASIC`, `CDATA_LVL`, `SLEARN` |
| Skills / Animations | Existing local poses, assignment by click or drag, keyboard shortcuts, swapping and clearing quick slots | Original converted animation clips; local preview controls |
| Map | Asynchronous map loading, loading progress, disabled travel controls during a load, and previous-world preservation on failure | `main.travel_world()`; offline world conversion |
| Map / World catalog | 120 original map entries; name, WLD filename and ID search; installed/enabled filters; native gate destinations, spawn schedule counts and configured rules | `generated/world_catalog.json`; original map-list and LEV readers |
| Quests / Original quests | Search 882 original definitions, including unregistered sources; inspect original story text, requirements, steps, objective references and reward data | Original `quest.lst`, QST readers and `QuestWindow.cpp`; [decoder evidence](34_NATIVE_QUEST_DIALOGUE.md) |
| Quests / NPC dialogues | Search 313 source graphs and inspect original NPC IDs, counts and stored features; open a valid graph in offline preview | Original NTK readers and `NpcDialogueSet.cpp` |
| NPC dialogue | Click an installed original NPC, inspect original text/choices, browse source cases and follow explicit page-preview links with bounded history; native action icons | `DialogueWindow.cpp`, `NpcDialogue.cpp`, `NpcTalk.cpp`; conditions/actions stay read-only |

The full item database contains 14,561 records. The UI excludes its single non-item header (`native_id=0`, `width=0`, `height=0`), leaving **14,560 browsable items**. The skill browser includes **832 definitions**. Skill ID zero is legitimate and is retained. Catalog records never create owned items or learned skills.

## Runtime catalogs and artwork

`generated/items.json` and `generated/skills.json` contain the compact runtime metadata. The converter preserves complete decoded metadata, hashes, effect references and unimplemented chunks separately in `generated/catalog_audit/*.json.gz`. Runtime rows keep native IDs, names, descriptions, requirements and original atlas regions. Item rows also keep suitability, prices and stack metadata; skill rows keep per-level data and learning requirements.

`ui_art.gd` accepts icon sheets only beneath `res://generated/`, checks crop bounds, and caches sheet textures. Item and skill atlas coordinates follow `SkillFunc.h`: 35-pixel cells normalized against a 512 × 256 reference texture. Missing artwork remains missing. It is not substituted with invented item art.

GUI source resolution follows `TextureContainer::GetTextureFilePath`: encrypted MTF first, the requested filename second, then the original `CFileFindTree::FindPathNameNoExtension` rule. That fallback removes the last extension and searches the indexed filenames for the remaining text. The converter permits the fallback only when one distinct filename matches. Duplicate copies must have matching original SHA-256 and byte length (or the corresponding LFS identity); different-content ambiguity is rejected. Atlas audit records retain the requested name, lookup method, selected source and equivalent-source evidence.

This source-backed rule resolves `oem001.dds.dds` to `oem001.dds` for three items, and `summer_2019.dds` to `yogasummer_2019.dds` for twenty-five items. Regeneration now supplies **14,138 item icons and 822 skill icons**, using **99 unique atlas sheets**. All twenty-eight newly resolved item crops were checked against the original records. `game_catalog_report.json` records both aliases explicitly.

Original atlas crops are used inside responsive Godot windows. This is not a pixel-for-pixel recreation of every original window, font, position or interaction.

## Presentation-state boundary

`GameState.ui_state` is the single shared `ui_state.gd` presentation model. GameState loads its catalogs once, validates a proposed update atomically, and then emits gauge/statistics and `ui_snapshot_received(data, revision)` observer signals. HUD windows reference the already accepted shared model; they do not apply the signal a second time. `GameState.stats` returns a copy of that model's values. The explicit `GameState.apply_preview_ui_snapshot()` test path is restricted to offline mode; a live bridge has its separate protocol/session gate.

Snapshot sections are optional. At the model boundary, a supplied section replaces that section; omitted sections remain unchanged. GameState merges native scalar-stat patches with the previously accepted statistics before submitting that complete section, so a new SP packet preserves the accepted maximum SP. Validation of all sections finishes before any state is committed. Failed or stale snapshots leave the previous state, gauges and input revision intact. Input dictionaries and returned data are copied deeply. Native server ticks and UI adapter ordinals have separate input clocks and publish through one monotonically increasing presentation revision.

| Section | Shape |
| --- | --- |
| `inventory` | Array of `{instance_id: String, native_id: uint32, x: int, y: int, count: int, width?: int, height?: int}` |
| `equipment` | Array of `{instance_id: String, native_id: uint32, slot: int, count?: int}` |
| `skills` | Array of `{native_id: uint32, level: int, max_level?: int, category?: 0..3, learned?: bool, hidden_until_learned?: bool}` |
| `stats` | Dictionary of character values, such as `level`, `money`, vitals, `pow`, `dex`, `spi`, `str`, `sta`, `stat_points`, `skill_points`, class/school masks and requirements-related values |
| `unlocked_rows` | Integer from zero through thirty |

`GLInventory.h` defines a maximum **6 × 30** inventory and **four default unlocked rows**. The native UI contains five page buttons, but its actual row capacity supports three ten-row pages. The last two buttons are disabled. Items may span a page boundary; the UI clips the continuing footprint instead of changing its native position. Duplicate instance identities, collisions, invalid dimensions, fractional positions, locked-row overflow and contradictory equipment mappings are rejected.

Wearer controls use the native `IMAGE2EMSLOT` sequence:

```text
0, 7, 1, 6, 8, 3, 2, 10, 5, 4, 9, 13
```

These are `EMSLOT` values, not widget indices. Other native equipment locations are represented by the state model but do not yet have complete original wearer widgets. The separate accessory try-on selector is an offline appearance feature.

### Skill level numbering

The UI contract uses level **one** for a newly learned skill and zero for an unlearned skill. Native `SCHARSKILL.wLevel` is zero-based: `LEARN_SKILL` constructs `SCHARSKILL(skill_id, 0)`. A future native player-state decoder must translate learned levels by adding one.

Native `SLEARN_LVL.dwSKILL_LVL` prerequisites are also zero-based. The browser displays one more than that field, and validation compares against the corresponding UI level. A prerequisite ID of zero must not be treated as missing.

Learning checks use the next level's skill-point cost, character level, required stats, class mask, alignment and prerequisite. Passive skills (`EMROLE_PASSIVE=1`) can be inspected and learned but cannot be dragged into a cast slot or dispatched as active skills. Hidden-until-learned behavior derives from the source definition unless explicitly supplied in the snapshot.

The displayed cooldown is the **base cooldown in seconds**. The original runtime additionally uses `GLOGICEX::SKILLDELAY`, character/skill level, status effects and message timing. The browser does not claim to reproduce that effective cooldown.

## Commands and ownership

`set_command_sink(callable, supported_actions)` is an explicit integration point. No live sink is installed by the shipped HUD. An action must have a supported sink and a valid snapshot before it can be dispatched. Requests include the snapshot revision and use copied payloads.

Supported model requests are `move_item`, `equip_item`, `unequip_item`, `use_item`, `split_item`, `sort_inventory`, `allocate_stat`, `learn_skill` and `use_skill`. The split validation exists in the model; a full original stack-split dialog is still needed. Item checks include slot suitability, footprint/capacity, level, stat requirements, native class/school masks, alignment, activity/contribution and account-specific restrictions when present. Unknown item types cannot become wearable merely because they appear in the catalog.

Selection and browsing are available offline. Owned-item actions, stat allocation, skill learning and skill casting do not mutate local inventory, points, equipment or learned state. They wait for the game session's subsequent accepted state. Drag payloads include both the UI-model identity and the revision, so a drag from another model or an obsolete snapshot is rejected.

Local animation shortcuts are saved in `user://quick_slots.cfg`. Learned-skill shortcuts are local UI bindings and are cleared if the corresponding learned state disappears. Original server-synchronized quick-slot persistence has not been implemented.

On an offline/login session reset, owned state and command capabilities are cleared. The original catalogs remain available for browsing. An offline reset seeds only the validated local preview defaults at presentation revision zero and updates the original gauges; login clears those preview values. Neither reset grants inventory or learned skills.

## Verification

Run from the repository root after generating/importing the original assets:

```sh
python -m unittest RanPort.tests.test_native_gui_lookup
godot --headless --path RanGodot --script res://scripts/test_ui_state.gd
godot --headless --path RanGodot --script res://scripts/test_data_bound_ui.gd
godot --headless --path RanGodot --script res://scripts/test_player_ui.gd
godot --headless --path RanGodot --script res://scripts/test_ui_smoke.gd
godot --headless --path RanGodot --script res://scripts/test_world_catalog_ui.gd
godot --headless --path RanGodot --script res://scripts/test_native_narrative.gd
```

Observed pass markers are `RAN_UI_STATE_OK`, `DATA_BOUND_UI_PASS`, `PLAYER_UI_PASS` and `RAN_UI_SMOKE_OK`. Tests cover atomic rejection, native grid limits, page seams, shared item identities, request-only state changes, passive skills, per-level learning prerequisites, real catalog/icon loading, quick-slot drag/drop, asynchronous travel and modal bounds/readability at **1280 × 720**, **960 × 540** and **390 × 844**. The shared-state regression checks actual SP gauge values on acceptance, rejection, valid retry and offline reset, plus canonical native experience keys and CP. Invalid numeric gauge values are rejected before publication. The header follows OFFLINE, LOGIN, LOBBY, WORLD and RECONNECT instead of retaining an offline caption. The protocol regression separately checks native loopback frames against this accepted presentation state.

`test_data_bound_render.gd` requires an actual rendering display and saves seven PNG captures, including desktop and portrait map catalogs. It returns code 77 on the headless display driver instead of reporting a fake rendering pass. It was run with Xvfb and Mesa llvmpipe; inventory and skill browsers, the complete red-costume character preview and narrow layouts were visually inspected. An initial autowrapped-label sizing defect and a masked-garment preview defect were found through these captures and fixed.

## Original map catalog

`world_catalog.gd` creates a compact read-only view of the original 120 map entries. It retains native names and IDs, the original enabled flag, WLD references, reported effective rules, decoded schedule counts and gate summaries. Large arrays of gate spawn coordinates stay in the source catalog; UI rows retain their counts. The browser builds at most forty map entries per page and rejects invalid IDs, duplicate map IDs and malformed rule/gate metadata atomically.

An installed preview must resolve to exactly one current `main.maps` entry. An explicit `preview_scene` is preferred; otherwise source WLD/WLD0 basenames are compared without case sensitivity. The corresponding `res://generated/*.tscn` must actually exist. Missing, unsafe or ambiguous scenes remain unavailable. `used=false`, an online stage or an active world load disables the native-browser travel action. A click rechecks these conditions before calling the existing offline `_travel(index)` path.

Both **map ID zero** and **gate ID zero** are retained. An exit with `target_map_id=0` resolves to the actual original map name. An entrance-only gate's placeholder target zero is not shown as an outgoing connection. Disabled destinations remain labeled. Selecting a gate only displays metadata; it cannot perform a server transition or move the actor to unvalidated spawn coordinates. A schedule count describes source schedules, not instantiated or playable NPCs. Unknown, undecoded counts are shown as unavailable rather than as zero.

`WORLD_CATALOG_UI_PASS` verifies all 120 original entries, bounded pagination, ID-zero handling, gate destination resolution, scene existence and ambiguous-scene rejection, disabled-map gating, stale loading/live-stage gating and the absence of travel side effects from gate inspection.

The final headless data-bound UI integration run peaked at **503,140 KiB RSS** (approximately 491 MiB) for the whole test process, including the original world, characters, catalogs and panels. This is not a catalog-only measurement, a GPU-memory measurement, or device performance certification.

## Original quest and dialogue preview

`narrative_catalog.gd` loads the two compact source indexes when the user first
opens narrative content. `narrative_browser.gd` searches source names, text,
filenames and native IDs, and creates at most forty list rows per page. Selecting
a quest loads only its original detail file; the overview and step selector show
source text, resolved objective names, start metadata and original rewards.
These are definitions, not a fabricated active-quest log. Native quest **0** is
“Student's Registration”; its six original steps and Bread ×20 / experience 200
reward data are exercised in the integration test. The 160 unregistered QST
files remain visibly unregistered.

`hud.open_native_dialogue(native_id)` resolves a **catalog crow ID**, validates
the installed NTK graph and opens `native_dialogue_panel.gd` only in OFFLINE.
The actual clicked-merchant hook lives in `main.inspect_crow_at()`: original
mesh bounds are pickable without player collision, world geometry occludes the
ray, and a missing/invalid graph returns false. Catalog crow IDs are not live
spawned-entity IDs and are never converted into network requests here.

The initial page is exactly the original **page 1**, even if page 0 exists.
Each source case can be selected manually. The browser does not evaluate player
conditions, infer the winning native case, or treat the serialized
`enabled_native` value as eligibility. Selecting a choice only shows its
original text, action number, conditions and references. **Preview linked page**
follows a stored link without executing its action. Actions 1/3/4 expose their
direct page target; basic action 15 exposes its original random candidates up
to the first `UINT_MAX`, leaving candidate selection manual. Other actions have
no fabricated target. Missing pages are disabled, quest references can open
the definition browser, and navigation history holds at most 64 entries.

The Grocery Merchant (`196616`) opens “Welcome” from `NPC_1_Shop1.ntk`; its
“Listen to the conversation” link previews original page 9, “What are you
looking for?”. Item trading, quest start/step, commissions and rewards do not
execute. Moving out of OFFLINE closes the clicked-NPC preview, and every
navigation/action entry point checks the stage again. Catalog-only windows
remain readable and their stage captions update with the session.

The reader caps each index/detail JSON at 4 MiB, indexes at 4,096 definitions,
quests at 256 steps, dialogue graphs at 512 pages, each page at 128 cases, each
case at 256 choices, and each graph at 32,768 choices. Nested structure and text
have additional bounds. Only canonical hash-named paths beneath
`res://generated/narrative/quests/` or `dialogues/` are accepted. Duplicate native
assignments, mismatched source identities and links inconsistent with source
action metadata are rejected. The detail cache holds three documents and
callers receive copies. All source strings use plain text controls with BBCode
disabled. Original mixed-locale encoding is still unverified; visible mojibake
is preserved rather than replaced with invented translations.

`NATIVE_NARRATIVE_PASS` checks malformed paths/counts/text, byte limits, native
ID zero, page-zero links, entry page 1, unknown/market actions, missing pages,
conditions, history bounds, source references and absence of player-state
changes. With the installed corpus it validates **all 882 quest and 313 dialogue
detail files**, then exercises the actual HUD and merchant graph. Without the
corpus it runs fixtures only; `-- --fixtures-only` explicitly selects that mode.
`test_narrative_render.gd` produces seven real raster captures of original
overview/step/merchant content at 1280×720, 960×540 and 390×844. The new windows
reflow for portrait and were visually inspected; this is not original-runtime
pixel parity. `CROW_PICK_PASS` separately covers the actual merchant click,
world occlusion and collider lifetime.

## Remaining work

Full native inventory/player initialization, authoritative item and skill acknowledgements, equipment transactions, cursor-held items and complete quick-slot protocol synchronization still require verified server integration. The current catalog's type metadata does not implement all item behaviors. Effective combat cooldowns, target validation, skill effects and resource consumption remain part of gameplay integration.

Original quest progression, dialogue condition evaluation/actions, chat/party, guild, shops, trade, storage, crafting and the many specialized native windows still need their handlers, state models and server contracts. The current twelve-slot wearer view does not establish every extended-class or accessory UI behavior. Pixel comparison against original-runtime screenshots, complete localization/font behavior, touch interaction review and physical Android/iOS performance tests remain outstanding. This checkpoint is usable for offline inspection and regression testing; it is not evidence of 100% UI or feature parity.
