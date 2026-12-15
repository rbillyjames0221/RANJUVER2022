# RanPort — original-client converters and native protocol evidence

RanPort implements source-aligned readers, selected scene builders, reproducible
asset staging and native protocol fixtures for the Godot client. Original
RanClient/RanSource inputs remain unchanged. **A decoded catalog or rendered
sample does not establish a complete MMO port or live-server compatibility.**

Start with the [integrated checkpoint](../docs/godotport/33_INTEGRATED_PORT_CHECKPOINT.md),
[Godot runtime guide](../RanGodot/README.md) and the
[full dossier index](../docs/godotport/README.md). The complete asset audits in
[checkpoint 27](../docs/godotport/27_CORPUS_AND_OFFLINE_PREVIEW.md) and
[checkpoint 29](../docs/godotport/29_ACCESSORY_AUDIT.md) remain historical measured
baselines. Their output totals include partial metadata and must not be read as
a current full-port percentage.

## Current implementation entry points

| Module or tool | Current implemented scope | Evidence |
| --- | --- | --- |
| `RanPort.cli` | Full path inventory, original XML controls/localization, bounded safe staging and explicit blocked/deferred rows | [Pipeline baseline](../docs/godotport/05_ASSET_PIPELINE.md) |
| `Converters.corpus` | Resumable source-family dispatch against original pointers and a verified LFS object cache; per-file outputs and failures | [Corpus runbook](../docs/godotport/27_CORPUS_AND_OFFLINE_PREVIEW.md) |
| `Converters.player_preview` | Original CHF/CPS human assemblies, native CFG/BIN clips, selected clothing, textures, six baseline fields and UI artwork | [Player checkpoint](../docs/godotport/28_PLAYER_AND_WORLD_PREVIEW.md) |
| `Converters.accessory_preview` | Six original cloak/wing/weapon links, independent rigs/clips, source body masks and native mount transforms | [Animated equipment](../docs/godotport/30_ANIMATED_EQUIPMENT.md) |
| `Converters.game_catalog` | All 14,561 supplied item records and 832 skills, original names/requirements/prices, compact runtime metadata and 14,960 resolved icons | [Data/UI contracts](../docs/godotport/31_NATIVE_DATA_UI.md) |
| `Converters.world_catalog` | 120 original map-list entries and their LEV records, native flags, gates, spawn schedules, effect placements and source hashes | [World format contracts](Converters/WORLD_CATALOG.md) |
| `Converters.world_navigation` / `Converters.world_build` / `Converters.campus_preview` | Bounded original WLD navigation cells and neighbor links; six school scenes with verified textures, preserved source collision and 38,443 original walk cells | [World navigation evidence](../docs/godotport/35_ORIGINAL_WORLD_NAVIGATION.md), [UV evidence](Converters/WORLD_UV_EVIDENCE.md) |
| `Converters.crow_catalog` / `Converters.crow_preview` | Complete 1,050-record crow database, native reference/level joins, two original animated render samples and bounded source-position anchors | [Creature catalog and samples](../docs/godotport/32_NATIVE_CROW_CATALOG.md) |
| `Converters.quest_data` / `Converters.dialogue_data` / `Converters.narrative_catalog` | Exact-EOF decoding of all 882 supplied quests and 313 NPC graphs, 722 registry IDs, original text/objectives/rewards/conditions and 9,759 source choices | [Quest and dialogue evidence](../docs/godotport/34_NATIVE_QUEST_DIALOGUE.md) |
| `Protocol/native_fixture.py` and Godot `legacy_*.gd` | Original C++ crypto/request oracle, bounded TCP, plain/LZO framing, native handshake/roster/Field fixtures and guarded UI reduction | [Native transport/session contracts](Protocol/README.md) |

The scene builders do not mark an entire asset family complete because a sample
renders. Item-specific behavior, complete learned/player state, NPC AI, dialogue
and quest runtime, economy and authoritative gameplay still need their native
handlers and server contracts. Exterior/world navigation acceptance is recorded
per scene; it must not be inferred from metadata or source collision alone.

## Requirements

- Python 3.12+ and the pinned Python packages in `RanPort/requirements.txt`.
- A full Git checkout and Git LFS for selected original asset dependencies.
- Godot **4.7.2 standard** for native scene import, navigation and runtime checks.
- Assimp CLI or the supported shared-library path for DirectX X mesh conversion.
  Optional older CLI experiments using `--allow-dds` also need ImageMagick.
- `g++` or `clang++` for the native protocol oracle; an actual display such as
  Xvfb/Mesa for graphical capture tests.

Run commands from the repository root. Keep generated output outside original
client/source trees. Work directories supplied to selected scene builders must
be new and separate from both source input and generated output.

## Bounded registry and source-only checks

```sh
python -m pip install -r RanPort/requirements.txt
python -m unittest discover -s RanPort/tests -v
python -m RanPort.cli scan --client-root RanClient --expected-files 55950 --out RanPort/output/scan.json
python -m RanPort.cli ui --source 'RanClient/RAN EP7/data/gui' --out RanGodot/generated/ui_registry.json --expected-controls 6891
python -m RanPort.cli text --source 'RanClient/RAN EP7/data/gui' --out RanGodot/generated/text_registry.json --expected-records 2353
python -m RanPort.cli convert --client-root RanClient --out RanGodot/generated --max-conversions 10
python -m RanPort.cli verify --out RanGodot/generated
python RanPort/Protocol/native_fixture.py
godot --headless --editor --path RanGodot --import --quit
godot --headless --path RanGodot --script res://scripts/test_ui_smoke.gd
godot --headless --path RanGodot --script res://scripts/test_native_protocol.gd
```

The expected counts refer to the original repository baseline. The bounded
conversion still accounts for every encountered path; unprocessed eligible
files receive explicit `DEFERRED_BATCH` records. It generates the real control
and text registries without requiring the complete character/world/game-data
corpus. The [lightweight scene-check workflow](../.github/workflows/ran-godot-scene-check.yml)
uses this mode. Missing runtime catalogs remain unavailable; they are not
replaced by invented inventory, skills or NPC state.

## Selected original content builds

The [runtime build recipe](../RanGodot/README.md#build-from-source) and
[checkpoint 33](../docs/godotport/33_INTEGRATED_PORT_CHECKPOINT.md#reproduce-the-integrated-preview)
list the ordered integrated commands. Run the player builder before accessory
assembly, the world catalog before creature-level joins, and the narrative
catalog after campus generation so references record the final world catalog. Examples of the
catalog stages are:

```sh
python -m RanPort.Converters.game_catalog --fetch
python -m RanPort.Converters.world_catalog --registry 'RanClient/RAN EP7/data/glogic/mapslist.mst' --out RanGodot/generated/world_catalog.json --fetch
python -m RanPort.Converters.crow_catalog --fetch
python -m RanPort.Converters.campus_preview --work /tmp/ran-school-worlds --fetch --exteriors
python -m RanPort.Converters.narrative_catalog --fetch
```

Selected builders fetch only their declared dependencies into the Git LFS cache,
check original SHA-256 and byte length, and copy sources into a work directory.
Texture lookup follows native MTF precedence and records source-proven filename
fallbacks; differing ambiguous candidates remain blocked. Original pointers are
not replaced. The item/skill stage preserves the full decoded evidence in
compressed audit files while emitting smaller runtime rows for the UI.

For complete-corpus accounting, use `python -m RanPort.Converters.corpus --help`
and its historical runbook. That audit path is separate from selecting a small,
renderable scene closure. Run a new audit before reporting new global conversion
totals; adding a reader does not retrospectively certify every old result.

## Artifacts and acceptance boundaries

| Output | Meaning |
| --- | --- |
| `scan.json` | One inventory row per original worktree file; 55,950 client paths at the recorded baseline |
| `generated/ui_registry.json` | Original XML IDs, CONTROL geometry, atlas coordinates, NOR/ENC-decoded metadata and explicit parse blockers |
| `generated/text_registry.json` | Original ordered TEXT/SENTENSE/WORD values, language/index data and corrupt/duplicate record evidence |
| `generated/asset_catalog.json`, `conversion_report.json` | Allowlisted staged resources and per-path statuses; `STAGED_UNVERIFIED` is byte staging, not visual or gameplay parity |
| `generated/items.json`, `skills.json`, `items/*.png` | Runtime source definitions and original atlas crops; they grant no account-owned items or learned skills |
| `generated/catalog_audit/*.full.json.gz`, `game_catalog_report.json` | Full item/skill metadata, hashes, retained unsupported chunks, atlas provenance and resolution gaps |
| `generated/roster.json`, player/world scenes | Installed selected preview assemblies and accepted converted fields |
| `generated/accessories.json`, `accessories/*.tscn` | Original equipment samples with explicit host/bind compatibility evidence |
| `generated/world_catalog.json`, decoded LEV files, campus/world reports | Native map/gate/schedule metadata plus separate geometry, texture, collision and navigation outcomes |
| `generated/crow_catalog.json`, `crow_previews.json`, `crow_placements.json`, `crows/*.tscn` | Complete creature definitions, selected original render samples and capped source-layout anchors; no AI or spawn simulation |
| `generated/quest_catalog.json`, `dialogue_catalog.json`, `narrative/**/*.json`, `narrative_report.json` | Bounded indexes, lazy original definitions, source IDs/hashes and explicit reference/encoding gaps; no quest progression or dialogue action execution |
| `generated/navigation_catalog.json`, campus navigation files/reports | Saved original navigation cells/links and independent geometry/topology acceptance; no automatic certification of a playable world |
| `RanGodot/tests/fixtures/native_protocol.json` | Source-compiled native protocol vectors, checked by the oracle and local TCP test; no production authentication claim |

`RanGodot/generated` is ignored by Git. Reports, hashes, test logs and package
artifacts belong with the build evidence. Original server-only data, database
backups, credentials and legacy Windows runtime/anti-cheat binaries do not
belong in a client package.

## Metadata-only command paths retained from earlier checkpoints

The CLI can still export native X rest hierarchies and animation metadata:

```sh
python -m RanPort.cli convert --client-root RanClient --out RanGodot/generated --allow-animation-cfg --allow-animation-bin --allow-rig-ir
python -m RanPort.cli verify --out RanGodot/generated
```

These flags produce versioned source JSON, hashes and explicit unverified states.
They do not themselves assemble an animated character. The selected player and
accessory builders now provide that separate scene/runtime path. Complete
native animation events, blending and gameplay timing still require parity work.

Likewise, `--allow-world-metadata` reads WLD headers and MMP coordinate metadata.
Use the WLD0 geometry/world builders for actual rendered geometry and collision;
metadata extraction alone cannot establish a playable map. Optional `--allow-x`
and `--allow-dds` experiments remain separate from verified selected builders.

## Remaining work

The planning baseline recorded 49,126 source/client LFS pointers representing
approximately 6.76 GB of declared data before hydration. Later audit reports and
selected builds provide their own verified object counts. Keep those different
measurements separate.

Remaining acceptance work includes missing or unsupported original dependencies,
full character/costume/creature coverage, all required maps and dynamic behavior,
complete UI handlers and content interactions, initial player/inventory/skill
protocol payloads, original-server interoperability, authoritative gameplay,
RanStudio editing/save-load parity, original-client golden comparisons and
physical-device releases. The original Login/Agent/Field/Session servers remain
the authority; packet fixtures and offline previews do not replace them.
