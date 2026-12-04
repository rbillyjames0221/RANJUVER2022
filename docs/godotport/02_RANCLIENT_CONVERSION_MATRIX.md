# RanClient: every family → Godot/tool/server disposition

**P1 is 100% trackable disposition, not naïvely export every file to an APK.** Preserve every original file in source control, but separate client-necessary content, server-only data, obsolete binaries and authoring inputs. These are family-level proposals; each concrete file still needs an evidence row and parity test.

## Observed source directories and formats

| Exact original path beneath RanClient/RAN EP7/ | Snapshot evidence | Intended output / owner | Converter / questions |
|---|---|---|---|
| data/animation | 6,734 .cfg, 6,228 .bin, 1 .rcc | GLB animation clips / typed clip timing & events | DxAnimationManager, SAnimation, DxSkinAni; determine .bin binary layout and .cfg semantics; RCC unpack |
| data/effect | 3,247 .egp | Godot VFX graphs, effect descriptors | DxEffect/* (EffAni, EffKeep, EffProj, Single); preserve event triggers and lifetimes |
| data/effect/char | 190 .effskin_a, 12 .effskin, variant | character-attached effect resources | DxEffect/Char and skeleton attachments |
| data/glogic | 302 files, mixed | portable immutable gameplay data + client caches | GLItemMan, GLSkillMan, GLCrowData, GLogicDataLoad; per-extension version check |
| data/glogic/level | 210 .lev | level typed IR and world metadata | GLLevelFileSaveLoad; retain version branches |
| data/glogic/npctalk | 313 .ntk + backup-named file | dialogue/action graph | NpcTalk loaders; never drop extras automatically |
| data/glogic/quest | 882 .qst + .lst | quest graph + text/key links | GLQuestMan, GLQuestStep |
| data/glogicserver | 622 files, mixed | SERVER-ONLY game parameters; Studio edit+publish | GLogicDataLoad; not packaged in player client unless needed+approved |
| data/gui | 41 .xml + XMLList.ini | Godot Control assets or authored new UI with ID mapping | InterfaceCfgXml, CListXML, XMLEncrypt; encoded NOR/ENC |
| data/map | 150 .mmp, 74 .wld, 56 .wld0, 1 .bak | streamed map chunks + minimap/navigation data | GLLevelFile, NsOCTree, world/object loaders; .wld0 sidecar requires byte validation |
| data/object | 718 .x | glTF/GLB meshes with materials | DxFrameMesh, DxStaticMesh, mesh import; inspect exact .x templates |
| data/piece | 339 .pis, 209 .pie, 56 .pie15 | piece/placement IR + mesh/material dependency links | DxPiece*, DxPieceDefine, DxStaticPisMan |
| data/skeleton | 740 .x + .mxf + .lst | GLB Skeleton3D rest pose and hierarchy | DxSkinChar, DxAttBone; unknown mxf semantics require parser |
| data/skin | 2,686 mostly .x | GLB skinned meshes | DxSkinMesh9*; material, weights, palette and LOD tests |
| data/skinobject | 14,654 .cps/.chf/.abl/.aps/.abf/.vps/.vcf and others | character/equipment/vehicle attachment registry | DxSkinCharData, DxSkinPiece*, DxVehicleData, DxAttBone* |
| data/textures | texture assets | texture source and material atlases | TextureManager; preserve alpha/sRGB/swizzle |
| data/editor | preview/cursor/editor assets | RAN Studio authoring content only | CCursor/legacy preview compatibility |
| data/help | help assets | RAN Studio/help/localization | inspect usage and localized IDs |
| textures/char, mob, item, map, minimap | character/NPC/item/world textures | desktop + mobile platform-specific textures | TextureManager, material references |
| textures/bike, costum, Costume, blackcatyb/Costume, madara | cosmetics/vehicles | platform textures + clothing manifest | trace mesh-material IDs |
| textures/effect, effect/skill, effect/skill/magic | VFX texture assets | VFX atlases and GPU textures | DxEffect material/effect semantics |
| textures/gui, gui/mini, lobby, log_in | UI/login textures | atlas or vector/slice-compatible Godot UI | texture IDs and XML atlas math |
| textures/bulletin, club, shadow, worldbattle, map/ldg | specialty art | exact usage-driven Godot asset groups | don't infer unused by folder name |
| sounds/bgm, sounds/sfx | BGM and SFX | OGG/WAV/streaming audio resources | DxSound, bank/loop cues/volume |
| Config.ini, UpdateLang.ini, option.ini, param.ini | client config/localization | typed settings/config; remove secrets | verify parser, mobile defaults |
| cFileList.bin, cVer.bin | patch/version metadata | launcher/update pipeline | inspect exact formats; client updater not assumed |
| *.dll, minia - Copy.exe | legacy Win32 runtime | NOT exported | retire only after Godot feature parity |
| Hackshield/** | legacy protection binary trees | NOT exported; risk-based successor | security/legal/licensing audit |
| ../CFG/** | four server configs | server-only | no mobile shipment |
| ../Database/*.bak, ../Database/Other/*.sql | backups/schema | server-only private migration | isolate/restore to inspect |

**Counts are from [original content inventory](../codebase/CONTENT_ASSETS.md) and [full directory index](../codebase/DIRECTORY_INDEX.md), not a successful asset decode.** Some rows summarize siblings, not disjoint counted totals.

## Output requirements, by family

- **Mesh:** preserve vertex order, normals, UV0/UV1, tangents/bitangents, material slot IDs, alpha cutout/blend, submesh boundaries, skin weights, blend shapes if present, bounding boxes; output GLB + import manifest.
- **Skeleton/animation:** original bone names, parent IDs, bind/rest matrices, skinning matrices, key interpolation and units, timing events, upper/lower layer masks, attachment points, root motion and movement semantics. Output GLB + typed animation index.
- **World:** terrain height/scale, tile and object transforms, collision/nav layers, active region and spawn IDs, gates, level weather/fog/light params, minimap axes, map-to-map IDs, world chunk dependencies. Output cells/scenes + data.
- **UI:** 6,891 layout controls structurally indexed; keep legacy control-ID mapping, locale override, texture slice/UV, z-order, focus, input behaviors, alignment; new UI may intentionally redesign visual layout while preserving functions.
- **Game data:** preserve item/skill/quest/NPC native main/sub IDs, server/client type widths and versioned serialization, text IDs and exchange dependencies. Do not convert gameplay authority into editable client-owned state.
- **Sound:** retain event IDs, loop and spatial metadata and match playback/streaming behavior; transcode only with measured fidelity/performance.

## Per-file final dispositions

CONVERTED_AND_VERIFIED, SERVER_ONLY_VERIFIED, TOOL_ONLY_VERIFIED, RETIRED_WITH_SUCCESSOR_VERIFIED, BLOCKED_MISSING_SOURCE, BLOCKED_UNKNOWN_FORMAT, BLOCKED_MISSING_DEPENDENCY, BLOCKED_SEMANTIC_PARITY, UNSUPPORTED_LICENSE. No 'ignored' or 'skip without reason' state.

## Explicit anti-assumptions

- .x DirectX files need inspection; some require triangulation, coordinate conversion, skin/animation extraction, or custom parser patches.
- .rcc/.cfg/.bin may be compressed, encrypted or versioned. Boolean flags named bPack may have nonintuitive semantics; follow actual GLogicData branches.
- .mtf exists under textures/char; do **not** assume it is a standard image. Inspect loaders and magic bytes.
- .lev is **not** a Godot world scene; its serial order and version dispatch are specified in [DATA_FORMATS](../codebase/DATA_FORMATS.md), then must be proven in a converter.
- .wld/.wld0/.mmp and proprietary equipment definitions must be parsed using actual source and hydrated fixtures before an output schema is frozen.
- Keep an irreversible legacy→intermediate→Godot mapping table and never lose the original path/ID.
