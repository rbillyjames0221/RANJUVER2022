# RANJUVER2022 → Godot: engineering migration dossier

**Start with the [integrated port checkpoint](33_INTEGRATED_PORT_CHECKPOINT.md).** The current Godot 4.7.2 implementation combines original player and animated equipment rendering, item/skill/world/creature catalogs, data-bound interface windows, six school scenes with original navigation and source-position creature previews. Original quest definitions and NPC conversation pages are browsable offline. Native protocol packets and local TCP sessions are tested against original C++ fixtures. Full original-server interoperability, UI/feature parity and production release remain unfinished.

The [17-profile, six-field preview](28_PLAYER_AND_WORLD_PREVIEW.md) and [51,898-path conversion audit](29_ACCESSORY_AUDIT.md) remain historical evidence. That output count includes partial metadata; it is not a current full-port completion percentage.

**Primary objective (P1):** account for and make every shipped RanClient asset either (a) reproducibly convertible into Godot-consumable, versioned content, (b) server/tool-only and intentionally excluded from the Godot export, (c) an intentionally retired legacy runtime binary, or (d) explicitly BLOCKED with an owner, decoder investigation and fixture. No silently dropped file. Next: preserve a compatible authoritative RAN server and port client networking and presentation; next: unify every existing editor and GM/admin workflow in RAN Studio.

## Current implementation entry points

| Area | Current implementation and evidence |
| --- | --- |
| Integrated status and reproduction | [Checkpoint 33](33_INTEGRATED_PORT_CHECKPOINT.md), [Godot runtime](../../RanGodot/README.md), [converter commands](../../RanPort/README.md) |
| Animated equipment | [Checkpoint 30](30_ANIMATED_EQUIPMENT.md): six original cloak/wing/weapon links, source masks, native clips and field/wardrobe integration; explicit legacy bind-reference qualification |
| Original data and interface | [Checkpoint 31](31_NATIVE_DATA_UI.md): 14,561 item records, 832 skills, 14,960 resolved icons, validated shared UI state and the 120-entry native world browser |
| NPC/monster data and samples | [Checkpoint 32](32_NATIVE_CROW_CATALOG.md): all 1,050 supplied crow definitions, two animated rendering samples and bounded source-layout placement; AI and transactions remain unfinished |
| Original quests and NPC dialogue | [Checkpoint 34](34_NATIVE_QUEST_DIALOGUE.md): all 882 QST and 313 NTK files, exact source IDs/text/objectives/choices; [UI checkpoint 31](31_NATIVE_DATA_UI.md#original-quest-and-dialogue-preview) documents the read-only browser and clicked-NPC page preview |
| School navigation and world audit | [Checkpoint 35](35_ORIGINAL_WORLD_NAVIGATION.md): six school scenes, 38,443 original navigation cells, preserved static collision and per-world audit outcomes |
| Native protocol subset | [Transport/session contracts](../../RanPort/Protocol/README.md): original credential transform, framing/compression, handshake/roster/Field fixtures and guarded receive-to-UI state |
| Build evidence | [Lightweight scene check](../../.github/workflows/ran-godot-scene-check.yml) validates source/registries without the full generated corpus; [preview workflow](../../.github/workflows/ran-godot-preview.yml) builds selected original assets and runs rendering/export checks |

Installed world availability comes from the generated scene roster and conversion reports. A decoded map, gate or spawn schedule does not establish playable-world completeness, original movement-controller behavior or server admission. Checkpoint 35 records the six accepted school navigation surfaces and remaining source-world conditions; checkpoint 33 retains the wider world/gameplay gates.

## Read the dossier

Documents 00–19 establish the planning and inventory baseline. Documents 20 onward are dated implementation checkpoints; later evidence supersedes an earlier statement that a particular decoder or runtime feature was still absent.

| Order | Document | Why |
|---|---|---|
| 0 | [Evidence, no-assumptions and completeness gates](00_EVIDENCE_AND_COMPLETENESS.md) | Exactly what has and has not been proved |
| 1 | [Every location and codebase link](01_REPOSITORY_LOCATION_ATLAS.md) | Exhaustive directory ownership and per-file index routes |
| 2 | [All RanClient asset families](02_RANCLIENT_CONVERSION_MATRIX.md) | Source → converter → Godot/tool/server destination |
| 3 | [Versioned formats and dependency graph](03_ASSET_FORMATS_AND_DEPENDENCIES.md) | Find the actual reader/writer and record schema first |
| 4 | [Conversion math and parity tests](04_CONVERSION_MATH_AND_VALIDATION.md) | Handedness, transforms, skinning, movement, time, UI |
| 5 | [Full asset pipeline](05_ASSET_PIPELINE.md) | Conversion tools, manifests, cache, artifact import and gates |
| 6 | [Source reuse and retirement](06_SOURCE_REUSE_AND_RETIREMENT.md) | Keep/port/adapt/replace for all code modules |
| 7 | [Target runtime architecture](07_RUNTIME_ARCHITECTURE.md) | Cross-platform client and unchanged legacy server |
| 8 | [Networking and protocol](08_NETWORK_PROTOCOL_AND_SECURITY.md) | Login/agent/field/session compatibility contract |
| 9 | [Game rules and calculations](09_GAMEPLAY_CALCULATIONS_AND_TEST_VECTORS.md) | Preserve authority and exact calculations |
| 10 | [Map, rendering, characters and effects](10_WORLD_RENDER_CHARACTER_EFFECTS.md) | Rendering pass-by-pass replacement plan |
| 11 | [UI migration](11_UI_ACCESSIBILITY_AND_PLATFORM_INPUT.md) | Match control IDs, migrate layouts, design new desktop/touch experiences |
| 12 | [RAN Studio unified tool](12_UNIFIED_STUDIO_AND_WEB.md) | Architecture to edit both legacy and converted assets |
| 13 | [Every editor and GM/admin function](13_EDITOR_AND_ADMIN_FEATURE_PARITY.md) | Unified replacement features and rights |
| 14 | [Deployment, CI and parity](14_BUILD_TEST_CI_AND_RELEASE.md) | Portable builds, test fixtures, reproducibility |
| 15 | [Execution schedule and go/no-go](15_IMPLEMENTATION_ROADMAP.md) | Concrete implementation order; asset conversion first |
| 16 | [Retirement crosswalk](16_RETIREMENT_EQUIVALENCE_REGISTER.md) | Legacy API/file/tool to successor and gate |
| 17 | [Open questions and audit backlog](17_GAPS_AND_PROOF_QUEUE.md) | Unknowns must stay visible |
| 18 | [References](18_REFERENCE_INDEX.md) | Exact codebase and upstream technical documentation |
| 19 | [Measured coverage and all observed suffixes](19_MEASURED_COVERAGE_AND_FORMAT_VARIANTS.md) | Full 59,351-file registry results, anomalies, remaining proof obligations |
| 20 | [Implementation checkpoint and verified blockers](20_IMPLEMENTATION_STATUS.md) | Actual RanPort and RanGodot code, tests and open conversion gates |
| 21 | [Native original DirectX X Frame hierarchy importer](21_NATIVE_X_FRAME_IMPORT.md) | Text/binary parser, source SHA, Godot rest-pose Skeleton3D; no skin/animation parity |
| 22 | [F8 original XML layout rectangle inspector](22_ORIGINAL_XML_LAYOUT_INSPECTOR.md) | Browse and inspect raw original CONTROL rectangles, not functioning event handlers |
| 23 | [F9 live original skeleton rest gizmo](23_RIG_VISUAL_PREVIEW.md) | See native-source frame hierarchy debug markers in offline client |
| 24 | [Asset-only original full-client conversion execution](24_FULL_CLIENT_ASSET_EXECUTION.md) | Actual 55,950-file scan, bounded LFS plan, original animation/key/map parsers and measured blockers |
| 25 | [Skin and animation validation](25_ORIGINAL_SKIN_ANIMATION_VALIDATION.md) | Bind and weighted vertex checks |
| 26 | [Asset conversion phase 3](26_PHASE3_ASSET_CONVERSION.md) | Character, world and effect importers |
| 27 | [Full audit and offline preview](27_CORPUS_AND_OFFLINE_PREVIEW.md) | Corpus baseline and first offline build |
| 28 | [Players, fields and controls](28_PLAYER_AND_WORLD_PREVIEW.md) | Human character assembly, equipment, six maps, interactive controls, audio and protocol fixtures |
| 29 | [Accessory conversion and historical totals](29_ACCESSORY_AUDIT.md) | ABL, ABF and APS metadata, mount bones and the prior complete per-file audit |
| 30 | [Animated original equipment and masks](30_ANIMATED_EQUIPMENT.md) | Actual cloak/wing/weapon rendering, original skin offsets, native accessory clips, body masks and lifetime tests |
| 31 | [Native data-bound UI](31_NATIVE_DATA_UI.md) | Complete supplied item/skill catalogs, original artwork, shared atomic state, inventory/character/skills/world panels and remaining handlers |
| 32 | [Original NPC and monster catalog](32_NATIVE_CROW_CATALOG.md) | Complete supplied crow database, cross-file gaps, two rendered source characters and bounded original schedule anchors |
| 33 | [Integrated port checkpoint](33_INTEGRATED_PORT_CHECKPOINT.md) | Current branch/status evidence, integrated reproduction, verified scope and remaining full-port work |
| 34 | [Original quest and NPC dialogue definitions](34_NATIVE_QUEST_DIALOGUE.md) | Complete supplied QST/NTK decoding, registry IDs, original page links, conditions, text encoding and unresolved source references |
| 35 | [Original world navigation](35_ORIGINAL_WORLD_NAVIGATION.md) | Saved native cells/links, six school walk surfaces, independent static collision, movement tests and complete WLD audit |

## Original inventory baseline

- Source snapshot: **e1ba48e55d97cf692338888fc7eaf463ac257d2e**.
- Git source tree: **0038b0e7b9381a767991bdd5c8160e18401e13df**; **3,401** tracked files.
- Git client tree: **4256cd35ca57e7b2ede789fca43659d1d3847b14**; **55,950** tracked files.
- Overall source+client: **59,351** files in **158** directory inventory entries (including subtree roots).
- **49,126** LFS pointers represented ~**6.76 GB** of declared original data at this planning snapshot, before hydration/validation. Later audits and selected-source builds report their own verified objects and byte counts.
- Baseline source is **Direct3D 9**. The planning target was **Godot 4.x**; the current executable project pins **Godot 4.7.2 standard**. Any future native extension still needs a matching, explicitly pinned Godot/godot-cpp ABI.

The existing [docs/codebase/README.md](../codebase/README.md), [full directory inventory](../codebase/DIRECTORY_INDEX.md), [actual per-file implementation index](../codebase/generated/SOURCE_INDEX.md), [asset references](../codebase/generated/ASSET_REFERENCES.md), [control ID reference](../codebase/content-reference/README.md), and [coverage report](../codebase/generated/COVERAGE.md) are required inputs, **not** treated as complete semantic truth.

## Change policy

Until acceptance tests pass, **do not alter** RanSource, RanClient or the four authoritative servers. Keep new work under RanPort, RanGodot and RanStudio; never overwrite originals or ship database backups, credentials, historical executables or Hackshield libraries in a mobile build.

- Every original file gets a manifest row, including files excluded from mobile.
- Every format requires a byte-level spec, decoder/encoder or read-only transformer, a fixture, a cross-reference graph and roundtrip/parity evidence.
- Every reused C++ class must pass platform/ownership/ABI review; naming something portable is not proof.
- Every existing editor operation must be documented, assigned a replacement in RAN Studio, then independently tested against the original save/load behavior.
- Any unproven item is **UNVERIFIED/BLOCKED**, never quietly marked DONE.

This dossier remains the technical baseline. Use checkpoint 33 and the current runtime/converter READMEs for runnable entry points; checkpoint 20 describes the earlier pilot. Converter, headless and local loopback tests do not establish complete live-game parity.
