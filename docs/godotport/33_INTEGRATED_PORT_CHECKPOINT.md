# Integrated client port checkpoint

**December 16, 2026 · `main` · Godot 4.7.2 · offline preview 0.3.0**

The active implementation includes original player and equipment rendering,
native item/skill/world/creature catalogs, data-bound interface windows,
original school geometry and source-position creature previews. The complete
MMO port and original UI/feature parity remain unfinished. This is an offline
development build. It does not authenticate an account or authorize gameplay.

## Branch consolidation

Before this increment, `main` was
`8faef2aa23f637906fe7316659f3d33f9fc42196`. GitHub comparisons showed zero
commits ahead of main on both development branches:

| Branch | Compared head | Already contained in main |
|---|---|---|
| `godot/full-client-assets` | `b9e1b5c44e9eb68ef0e19596dc756fa1d999e656` | Yes; 18 commits behind |
| `godot/ranclient-implementation` | `e72c317b258500a402393938f517f6c6d0783e4e` | Yes; 74 commits behind |

New work continues on main. Original RanClient/RanSource assets remain unchanged.

## Implemented and measured

| Area | Implemented scope | Acceptance boundary |
|---|---|---|
| Player assembly | Existing 17 profiles, four distinct six-part assemblies, two mixable outfits, 118 profile/clip combinations | The missing `boneMesh_man.cps` still blocks `o_m8.chf`; this is not every original character |
| Equipment | Six male/female cloak, wing and weapon samples; four accessory rigs; two replacement masks; native mount transforms, skinning, attack/stay and weapon hand/back states | Native bind-reference compatibility has an explicitly unverified source-version qualification |
| Items | All 14,561 records in supplied Item.isf; native IDs, footprints, slots, requirements, prices, names, artwork and source provenance | Item-specific gameplay chunks are preserved, not all executed |
| Skills | All 832 records in supplied skill.ssf; native nine-level data, requirements, prerequisites, costs, base cooldowns and artwork | Learned skills, timing modifiers, combat effects and server decisions are not supplied by browsing |
| Interface artwork | 14,960 item/skill icons resolved from 99 original atlases; two native filename fallbacks recover 28 item icons | This is separate from the original XML control-sheet coverage |
| World registry | 120 entries, 104 enabled, all 120 referenced levels decoded; 67 unique WLD references | A catalog entry does not establish a playable scene |
| Level contents | 598 gates, 21,048 spawn schedules, 578 effect placements and one landmark decoded with exact source hashes | Gate execution, NPC scheduling and effect behavior require runtime work |
| School worlds | All six school interiors/exteriors assembled from 635 verified original sources; 1,681,474 static collision triangles and 38,443 original navigation cells | Six school scenes plus six earlier previews; complete dynamic map behavior and original visual parity remain unfinished |
| Original navigation | All 74 supplied WLD files structurally audited / 365,917 cells; 68 nonempty graphs / 331,400 cells pass strict geometry and saved-neighbor checks, plus two explicit navigation absences | Four source graphs contain vertical/reversed cells; audit-only output is rejected by runtime import and does not establish complete world conversion |
| Creature definitions | All 1,050 crow.mnsf records: 624 monsters, 402 NPCs, 14 pets and ten summons; 465 unique CHF references | Definitions and path resolution do not mean every creature model/AI has been ported |
| Creature rendering | Grocery Merchant and Little Hooligan: 3,455 weighted vertices, seven native clips, original textures | Two verified rendering samples; no vendor transactions, combat, drops or AI |
| Source actor placement | Six school layouts retain 195 selected original anchors; 173 more explicitly omitted by the 64-per-map preview cap | Source-layout inspection only; random placement, days, action chains and regeneration are not simulated |
| Quest definitions | All 882 QST files / 12 supplied versions / 2,443 steps decoded to exact EOF; 722 registry IDs | 160 files are unregistered; objectives, conditions and rewards are data, not granted progression |
| NPC dialogue | All 313 NTK files / 4,667 pages / 5,002 cases / 9,759 choices decoded to exact EOF | Original branches and action metadata preserved; native handlers and live NPC entity requests remain unimplemented |
| World loading | Asynchronous loading/progress, previous scene retained on failure, concurrent travel rejected, live-mode preview travel blocked | This is scene loading; seamless sector streaming is not implemented |
| Native networking | Plain/compressed framing, bounded TCP, LZO, original marker protocol, native login encryption/challenge/request layouts, Agent/Field handoff fixture | Local native-code/TCP evidence; no live-server certification or production authority |

### Interface behavior

Inventory uses the native six-column/30-row maximum grid, four initially unlocked
rows, native equipment slots and original item footprints. Snapshots validate
overlap, capacity, identity and revisions before changing the presentation model.
Character, inventory, skills and world windows use original data and artwork.
Search and paging bound the number of controls created. Desktop and portrait
layouts are exercised at 1280×720, 960×540 and 390×844.
Portrait movement controls stay clear of the original-art menu and quickbar;
actual GUI press/release checks cover all four arrows and desktop restoration.

Catalogs do not grant possessions. Inventory moves, equip/unequip, use/split,
stat allocation and skill operations create requests only when an explicitly
configured session capability accepts them. No production command sink is
installed. Learned skill levels are one-based in the UI; native levels and native
prerequisite levels are zero-based. Passive skills cannot occupy active quick slots.

GameState owns the shared validated UIState. Accepted stat patches preserve
absent maxima and update both the panels and original HP/MP/SP gauges. Invalid,
stale and unverified input cannot partially update a gauge. Resetting to offline
restores the explicitly labeled preview defaults and clears owned state/capabilities.

The world browser lists all 120 source entries with installed/not-installed/
source-disabled status. Gate information is read-only. A converted static scene
can be opened for offline inspection; its availability is not server admission.

The quest and dialogue browser lazily loads all 882 quest definitions and 313
dialogue graphs, with bounded lists and detail caching. Selecting the original
merchant in a school opens its original entry page. Saved page links, manual
case inspection and Back navigation work; conditions, quest actions, shops and
rewards remain descriptive. The selection area is separate from player collision,
world geometry occludes it, and leaving offline mode disables it immediately.
All 1,195 detail documents pass UI validation. Original mixed-locale bytes remain
preserved; the correct legacy text codepage is not yet verified for every string.

### Geometry, textures and navigation

The six school scenes use original WLD0 meshes, source collision faces and original
textures. Source NPC anchors in all three first floors are verified against the
original floor collision. The converter rejects unknown geometry blocks,
unconsumed node tails, unresolved textures and missing navigation before installing
a campus into the playable roster.

Several native school surfaces contain nonfinite UV bits. The reader preserves
those exact bits. Export can canonicalize them only for an untextured material
or after proving that every decoded RGBA pixel of the hydrated original texture
is identical and that the staged PNG matches it. Arbitrary textured nonfinite
coordinates continue to fail. Distinct duplicate `black.dds` files are accepted
only after proving the same constant RGBA output; this establishes base-image
equivalence, not mip-chain or original-renderer parity.

Texture lookup now indexes the immutable input tree once per conversion, follows
native MTF precedence and records native filename-substring fallbacks. Differing
ambiguous candidates remain blocked. Identical duplicates retain source identities.

All six school scenes use the original saved navigation cells and neighbor links.
Where a source has no original navigation, the separate collision-derived fallback
uses bounded sparse tiles with a common voxel grid, overlap for border baking and
checked topology. Neither navigation path establishes original server authority.
See each `campus_report.json` and `world-report.json` for exact scene, geometry and
navigation outcomes; only passing scenes enter roster.json.

### Equipment compatibility qualification

The supplied cloak links retain a matrix trailer which the supplied C++ 0102
loader discards. The conversion applies it only where it verifies the original
inverse host-rest relationship within the documented tolerances. Those entries
carry `LEGACY_BIND_REFERENCE_COMPATIBILITY_UNVERIFIED`. Numeric deformation,
actual renders and field/wardrobe lifetime tests pass, but this mismatch prevents
an original-runtime parity claim. See [the equipment evidence](30_ANIMATED_EQUIPMENT.md).

### Native protocol evidence

The fixture compiler uses the original minTea implementation and 19 extracted
native message structures. Godot compares generated packets and encryption
results against that native output and exercises fragmented, compressed and
malformed messages over local TCP. Agent and Field sockets coexist through
the tested handoff. Redirect data alone does not open a new endpoint.

Fixture success never changes `protocol_verified` to true. Actual login, the
complete initial character/inventory/skill state, live field admission and native
acknowledgements still need an isolated original-server test. A server field
redirect contains no map ID; a gate acknowledgement has a distinct layout. The
decoder preserves that difference. See [protocol contracts](../../RanPort/Protocol/README.md).

## Source-content gaps

The current creature-to-level join resolves 18,775 schedules. Another 2,273
schedules refer to 29 native creature IDs absent from the supplied crow database.
Fifty-two creature names lack localization, and 38 referenced item-drop files are
missing. The manifest preserves these gaps. Adding substitute definitions would
change the supplied game data and cannot establish parity.

Registered quest definitions contain six unresolved native references: three
entrance quests target absent map 254 and three target absent crow 2883584.
The latter's objective text says Little Hooligan, but that does not authorize
substitution with the different, present crow ID zero. Across the complete
dialogue corpus, 11 choices reference missing pages, eight quest-step uses exceed
the actual step count, and five commission flags have invalid source bytes.
The catalog records each discrepancy. See [quest/dialogue evidence](34_NATIVE_QUEST_DIALOGUE.md).

Original navigation now replaces the collision-derived approximation for all
six school scenes. The original client resolves actor height using navigation
cell planes; the Godot importer preserves those exact planes as a separate walk
surface while keeping the WLD0 static collision unchanged. Mystic Peak's small
static-floor gap is retained in the coverage report and crossed using its saved
native walk cells. See [navigation evidence and limits](35_ORIGINAL_WORLD_NAVIGATION.md).

The previous complete asset audit remains a historical baseline:

| Audit outcome | Paths |
|---|---:|
| At least one output, including partial metadata | 51,898 |
| No registered decoder at that audit | 2,778 |
| Decoder/export failure | 546 |
| Intentionally excluded | 728 |
| Total | 55,950 |

That run verified 48,417 in-scope LFS paths / 46,301 distinct objects. Current
selected-source builds verify their own dependencies again. This increment adds
decoders and recovers selected failures; it does not relabel all historical rows
as newly converted or inflate metadata coverage into a full-port percentage.

## Reproduce the integrated preview

Use a clean pointer checkout, Git LFS, Python 3.12, Assimp (CLI or shared library)
and Godot 4.7.2. Each work directory must be new and outside both client input
and generated output. These commands preserve the original trees.

```sh
python -m pip install -r RanPort/requirements.txt
python -m unittest discover -s RanPort/tests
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

The [preview workflow](../../.github/workflows/ran-godot-preview.yml) runs converter
tests, native protocol oracles, executable Godot tests, rendered captures and
desktop/Android exports. Its validation artifact records source hashes, reports,
logs and exact package SHA-256 values. Its package evidence identifies the source
commit. Windows executable inspection and Android package/signature checks are
separate from physical-device gameplay tests. iOS is not validated by this job.

## Remaining full-port work

| Workstream | Required acceptance evidence |
|---|---|
| Complete assets and character assembly | All current format variants/dependencies, full roster/costumes, remaining skin bind errors, effects and original material/render comparisons |
| Complete worlds | Every required map, dynamic objects, terrain behavior, original gates/entry, navigation parity, water, weather, day/night and streaming |
| Original UI behavior | Full login/lobby, inventory acknowledgements, chat/party, shop/trade, crafting, quest/dialogue and every remaining native handler; all source control/art exceptions accounted for |
| Online client | Real isolated Login/Agent/Field handoff, complete initial state and authoritative updates; reconnect, errors and regional/build layout coverage |
| Gameplay | NPC/monster AI, combat/skills/effects, drops, quests, rewards, economy and persistence against authoritative server outcomes |
| Content tooling | RanStudio editing/validation/save-load/GM parity, beyond current audit/report browsing |
| Release | Original-client golden captures/replays, Windows play tests, Android/iOS hardware tests, memory/frame-time budgets, production packaging/signing |

The next online validation needs a matching isolated server build, explicit
endpoint/profile details and a disposable test account. Missing source definitions
need the matching original content revision. Physical-device and original-client
golden evidence cannot be inferred from software-rendered Linux captures.
