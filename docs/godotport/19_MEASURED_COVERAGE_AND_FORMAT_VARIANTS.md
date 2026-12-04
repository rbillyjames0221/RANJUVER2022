# Actual measured Git-tree coverage and unresolved format variants

**Baseline source tree:** 0038b0e7b9381a767991bdd5c8160e18401e13df; **client tree:** 4256cd35ca57e7b2ede789fca43659d1d3847b14. Generated registry: [FILE REGISTRY](generated/manifest/README.md), [full coverage JSON](generated/PORT_COVERAGE.json).

## Mechanical completeness (not semantic coverage)

- RanSource tracked files: **3,401**. RanClient tracked files: **55,950**. Total: **59,351**.
- Each tracked file is represented exactly once in **71 per-family CSV shards**. The GitHub Actions run validated shard row sum 59,351.
- Parent-directory based categorization has **0 unclassified paths**. This DOES NOT imply that every format is understood or that everything is convertible: **all files have format_proven=NO and runtime_parity_proven=NO** until evidence replaces these defaults.
- Case-insensitive collisions among tracked literal paths: **0**. This says nothing about binary-embedded/mixed-case references, which remain unparsed.
- Git blob sizes may be only Git LFS pointer sizes. Original LFS bytes have not been hydrated or decoded by this workflow.

## Every observed extension (source and client combined)

The following counts come directly from the actual generated manifest. A string such as '.ntk -- back up' is a filename suffix heuristic, not a declaration of a valid file extension.

| Suffix | Tracked files | | Suffix | Tracked files |
|---|---:|---|---|---:|
| .dds | 15481 | | .cps | 11359 |
| .cfg | 6738 | | .bin | 6585 |
| .x | 4066 | | .egp | 3247 |
| .cpp | 1586 | | .h | 1576 |
| .chf | 1154 | | .abl | 1005 |
| .qst | 882 | | .wav | 837 |
| .mtf | 604 | | .aps | 493 |
| .abf | 476 | | .pis | 339 |
| .ntk | 318 | | .genitem | 259 |
| .lev | 212 | | .pie | 209 |
| .effskin_a | 190 | | .png | 183 |
| .mmp | 150 | | .tga | 135 |
| .crowsale | 134 | | .vps | 126 |
| .lib | 83 | | .wld | 74 |
| .charset | 71 | | .jpg | 64 |
| .dll | 56 | | .pie15 | 56 |
| .wld0 | 56 | | .enm | 51 |
| .xml | 42 | | .bmp | 40 |
| .ini | 36 | | .vcf | 35 |
| .vcxproj | 33 | | .ogg | 30 |
| .npcex | 25 | | .rc | 25 |
| .sql | 19 | | .rc2 | 18 |
| .c | 17 | | .classconst | 16 |
| .effskin | 12 | | .user | 11 |
| .als | 10 | | .ehs | 10 |
| .nor | 10 | | .ico | 9 |
| .mxf | 9 | | .npcshop | 9 |
| .cur | 8 | | .scd | 6 |
| .txt | 6 | | .bak | 5 |
| .exe | 4 | | .dat | 3 |
| .db | 3 | | .filters | 3 |
| .gif | 3 | | .lst | 3 |
| .tif | 3 | | .charclass | 2 |
| .inl | 2 | | .log | 2 |
| .rcc | 2 | | .ani | 1 |
| .asf | 1 | | .avi | 1 |
| .def | 1 | | .effskin_a_before | 1 |
| .env | 1 | | .hlp | 1 |
| .htm | 1 | | .html | 1 |
| .ims | 1 | | .isf | 1 |
| .mhe | 1 | | .mnsf | 1 |
| .msd | 1 | | .mst | 1 |
| .ncb | 1 | | .ntk -- back up | 1 |
| .scc | 1 | | .sg | 1 |
| .sln | 1 | | .ssf | 1 |
| .ssf123 | 1 | | .tsf | 1 |
| .txt123 | 1 | | .ui | 1 |

## Family disposition totals (path inference only)

| Family | Tracked files |
|---|---:|
| TEXTURE | 16497 |
| SKINOBJECT | 14654 |
| ANIMATION | 12963 |
| VFX | 3247 |
| SKIN | 2686 |
| QUEST | 883 |
| SFX | 838 |
| Lib_Engine | 796 |
| Lib_ClientUI | 794 |
| SKELETON | 742 |
| OBJECT_MESH | 718 |
| SERVER_GAME_DATA | 622 |
| PIECE | 604 |
| Lib_Client | 431 |
| NPC_TALK | 314 |
| GAME_DATA | 302 |
| WORLD | 281 |
| Tik | 232 |
| LEVEL | 210 |
| CHARACTER_VFX | 203 |
| GMTool | 188 |
| Lib_Network | 171 |
| BugTrap | 122 |
| EditorSkinPiece | 76 |
| EditorLevel | 64 |
| Lib_Helper | 55 |
| LEGACY_ANTICHEAT | 46 |
| EditorItem | 42 |
| GUI | 42 |
| EditorNpcAction | 38 |
| EditorQuest | 38 |
| GameViewer | 36 |
| Lib_ZLib | 36 |
| EditorSkinChar | 33 |
| BGM | 30 |
| EditorMobNpc | 30 |
| EditorText | 30 |
| EditorSkill | 27 |
| DATABASE | 23 |
| GameEmulator | 22 |
| LEGACY_WINDOWS_RUNTIME | 19 |
| EditorActivity | 18 |
| GameClient | 15 |
| EditorTaxi | 14 |
| EditorItemMix | 13 |
| EditGenItem | 12 |
| FileCrypt | 12 |
| CryptionRCC | 11 |
| EditorMapsList | 10 |
| ServerLogin | 10 |
| EDITOR_ART | 8 |
| ServerAgent | 7 |
| ServerField | 7 |
| ServerSession | 7 |
| HELP | 6 |
| RUNTIME_CONFIG | 4 |
| SERVER_CFG | 4 |
| res | 3 |
| DATA_TEXTURE | 2 |
| PATCH_OR_VERSION_METADATA | 2 |
| RanOnline.sln | 1 |

## Immediate reverse-engineering queue: unusual, proprietary and sidecar formats

All entries below are **UNKNOWN STRUCTURE until byte-level fixtures are hydrated**. Their counts are measured across source and client; the exact consumer must be confirmed. In particular, suffix recognition does not license assuming the content can be imported into Godot.

| Legacy suffix | Count | Mandatory next proof |
|---|---:|---|
| .mtf | 604 | Determine whether this is material/texture descriptor and find loader |
| .wld | 74 | Decode world/minimap pair relationships and coordinates |
| .wld0 | 56 | Decode world/minimap pair relationships and coordinates |
| .mmp | 150 | Decode world/minimap pair relationships and coordinates |
| .mxf | 9 | Locate skeleton/mesh-related loader and version |
| .cps | 11359 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .chf | 1154 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .abl | 1005 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .aps | 493 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .abf | 476 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .vps | 126 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .vcf | 35 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .egp | 3247 | Find all VFX subclasses and schedule/material/skin attachment semantics |
| .effskin_a | 190 | Find all VFX subclasses and schedule/material/skin attachment semantics |
| .effskin_a_before | 1 | Manual anomaly triage: backup/compiler/generated/alternate version vs used asset |
| .ntk -- back up | 1 | Restore exact NPC conversation parser and distinguish backups |
| .txt123 | 1 | Manual anomaly triage: backup/compiler/generated/alternate version vs used asset |
| .ssf123 | 1 | Manual anomaly triage: backup/compiler/generated/alternate version vs used asset |
| .rcc | 2 | Recover archive flag/compression/crypto and test unpack |
| .bin | 6585 | Split into animation/data/patch by path and magic (never one global decoder) |
| .genitem | 259 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .crowsale | 134 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .classconst | 16 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .npcshop | 9 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .ehs | 10 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .scd | 6 | Trace exact source reader/writer by file path, version, source IDs and link graph |
| .ncb | 1 | Manual anomaly triage: backup/compiler/generated/alternate version vs used asset |

## What 'all mapped' means here

**True at E1:** every file path and Git blob was enumerated, counted and assigned a *provisional* family, including server-only and obsolete runtimes. **False/not established at E3–E5:** every file successfully decoded; every original source reader/writer identified; every mesh/clip/map/VFX/render/economy/numeric rule preserved; every source procedure or editor command reimplemented; every converted artifact tested or usable on Android/iOS.

For proof of an individual file, open its [per-file CSV registry](generated/manifest/README.md), inspect the relevant original source from [generated SOURCE_INDEX](../codebase/generated/SOURCE_INDEX.md), then build a hydrated decoder test and independently validate source→IR→Godot. Format versions, packed structs, casefold dependencies, orphan references and source control/release provenance must be recorded in the [asset schema](schemas/asset-record.schema.json).

## Regression obligations

- Refresh the manifest when RanSource/RanClient trees change; compare source tree SHA and client tree SHA; never silently change the 59,351-file baseline.
- Investigate every unusual extension and backup-like suffix rather than discarding it.
- Source .cpp/.h/.lib and binary third-party modules require license/toolchain review, not a game asset converter.
- Client shader, material and `.mtf` variants should be confirmed against DxMaterial/TextureManager implementation; **not** automatically treated as images.
- SQL/CFG/backups are server-side; no mobile export. Original DLLs/EXE and Hackshield receive explicit retirement replacements, not a fictitious binary conversion.
- Before shipping, maintain a per-file state separate from the preliminary family classifier and promote to E3/E4/E5 only with fixtures and authorizing reviewers.
