# Every RanClient file family → mobile content pipeline
Original data root: **`RanClient/RAN EP7/`**. Master per-file evidence: [71 original CSV shards](../godotport/generated/manifest/README.md). Counts are original Git-tree counts, not proven conversion totals. **No proprietary binary family is marked decoded in the source inventory yet.**

## Asset lineage / reproducible build
`hydrated original bytes (LFS hash verified) → versioned decoder (source reader evidence) → typed canonical IR (native IDs, units, unknown fields, dependencies) → platform transform → optimized pack(s) → signed manifest → Android/iOS content store`.
For each output: record input Git path+LFS OID+SHA256, tool commit and flags, exact format version, typed schema, all linked IDs, output hash/bytes, texture/audio/LOD profile, target platform and any semantic loss. Reject missing partner file, unknown-version active record, corrupt checksum, references outside allowed roots and unapproved licenses. Preserve originals read-only.

## Family coverage table (source inventory; linked loader and writer candidate)
| Actual source path below `RAN EP7/` | Tracked group count | Export / native mobile consumer | Source oracle |
|---|---:|---|---|
| `data/animation` (`.cfg`, `.bin`, `.rcc`) | 12,963 | versioned animation clips, events, skeleton references, compressed keyframes | `Lib_Engine/Meshs/DxAnimationManager*, DxSkinAni*, SAnimation*` |
| `data/skeleton` (`.x`/`.mxf`) | 742 | skeleton hierarchy, bone IDs, bind/rest, socket graph | `Meshs/DxAttBone*, DxBoneCollector*` |
| `data/skin` (mostly `.x`) | 2,686 | skinned mesh and weights, LOD, rig binding | `Meshs/DxSkinMesh9*, DxSkinChar*` |
| `data/skinobject` (`.cps,.chf,.abl,.aps,.abf,.vps,.vcf` and others) | 14,654 | equipment/character/pet/vehicle parts and attachments, native IDs | `Meshs/DxSkinCharData*, DxSkinPiece*, DxVehicleData*` |
| `data/piece` (`.pis,.pie,.pie15`) | 604 | world instances + attachment composition + piece materials | `DxEffect/DxPiece*, DxStaticPisMan*, Meshs/DxPieceDefine*` |
| `data/object` (`.x`) | 718 | static mesh/batch geometry and material mapping | `DxEffect/DxStaticMesh*, Meshs/DxFrameMesh*` |
| `data/map` (`.wld,.wld0,.mmp`) | 281 | terrain vertices, sectors, static objects, portals, collision/nav/minimap | `DxOctree/DxLandMan*, DxCommon/NsOCTree*, GLLevelFile*` |
| `data/glogic/level` (`.lev`) | 210 | level/gate/mob schedule, server-visible IDs and client display fields | `Lib_Client/G-Logic/GLLevelFileSaveLoad.cpp` |
| `data/effect` (`.egp`) | 3,247 | VFX graph/timing/material/triggers and fallback CPU/GPU paths | `Lib_Engine/DxEffect/*` |
| `data/effect/char` (`.effskin*`) | 203 | skeletal attachment FX, per-character bone binding and timelines | `Lib_Engine/DxEffect/Char/*` |
| `textures` + relevant `data/textures` | 16,497 TEXTURE + 2 DATA_TEXTURE | platform GPU compressed textures/mips, atlases and materials | `DxCommon/TextureManager*, Meshs/DxMaterial*` |
| `data/gui` (41 XML + XMLList.ini) | 42 | control/screen IR, atlas slices, translation IDs, responsive scene definitions | `GUInterface/InterfaceCfgXml*, ListXML*` |
| `data/glogic` | 302 | client-safe typed gameplay labels/definitions, IDs | `G-Logic/GLogicData*, GLStringTable*, GLItemMan*, GLSkillMan*` |
| `data/glogic/quest` | 883 | quest display and dialogue metadata, no client-awarded XP | `G-Logic/GLQuest*` |
| `data/glogic/npctalk` | 314 | linked NPC dialogue/options/action IDs | `Lib_Client/NpcTalk/*`; `EditorNpcAction` |
| `data/glogicserver` | 622 | **server-only by default**, studio editor inputs; opt-in public client projections only | `GLogicDataLoad*, GLItemGenerate*` |
| `sounds/sfx` | 838 | decoded/conversion-tested Android/iOS audio assets, cue mapping | `Lib_Engine/DxSound/*` |
| `sounds/bgm` | 30 | streaming music with loop points metadata | `Lib_Engine/DxSound/*` |
| `data/editor` + `data/help` | 8 editor art + 6 help | Studio-only previews / reviewed on-device help | specific reader/use proof |
| root `.ini` and update `.bin` | 4 runtime config + 2 patch metadata | typed safe app settings / replace updater with signed R2 manifest | `DxGlobalStage`, `s_CHttpPatch` |
| `Hackshield`, `.exe/.dll` | 46 + 19 classified | **DO NOT SHIP**; native Android security and first-party host | security and licensing review |
| `RanClient/CFG` and `RanClient/Database` (outside EP7) | 4 + 23 | **SERVER ONLY**; never put in APK/R2 | ServerLogin/Field/Agent/Session + ODBC |

Counts are **per existing family classifier**, not necessarily one-to-one with each stated extension. Exact file-level lists live in the manifest; odd suffixes are tracked in `docs/godotport/19_MEASURED_COVERAGE_AND_FORMAT_VARIANTS.md`.

## Exact-format requirements
- Proprietary unknowns: `.mtf(604),.wld(74),.wld0(56),.mmp(150),.mxf(9),.cps(11359),.chf(1154),.abl(1005),.aps(493),.abf(476),.vps(126),.vcf(35),.egp(3247),.effskin_a(190),.rcc(2),.bin(6585)` plus stray `.effskin_a_before,.ntk -- back up,.txt123,.ssf123`. Counts span repository and require signature-based splitting; decoder completeness cannot be inferred from extensions.
- For each format variant capture magic, all version branches, byte order, alignment, integer width, nested records, optional fields, encryption, compression, string encoding, pointer/ID semantics, reader and writer path:line, corrupt input behavior and fixtures.
- Never memcpy legacy C++ structs into C++20/ARM64; x86 layout, pointer width and conditional macros differ. Use bounded span-based little-endian reads and explicit packing/version tests. Avoid untrusted archive path traversal/zip bombs.
- Preserve native IDs verbatim, locale and path case rules, no accidental truncation to 16-bit, no implicit Windows codepage conversion. Use canonical NFC UTF-8 metadata and reversible original name mapping.

## Geometry and math
Original DX camera uses `D3DXMatrixLookAtLH` and `PerspectiveFovLH`. Chosen mobile view must be confirmed on test assets. **Proposed** LH→RH basis mirror: `C=diag(1,1,-1)`; `p_mobile = units_scale × C × p_legacy + world_origin`; `R_mobile=C×R_legacy×C^-1`; flip triangle winding if importer front-face requires it. Normal = normalized inverse-transpose of converted linear transform. Negative determinant, mirror tangent sign, normal map Y, collision and skeletal inverse bind matrices need tests. Preserve first-person/third-person camera projection, origin rebasing for large maps, and screen/world picking.

Skeleton/animation: coherent conversions for bind matrices, inverse binds, mesh vertices, sockets, cloth points and anim bones; `timeSeconds = legacyKey / source_UNITANIKEY_PERSEC` (read actual source constant); preserve upper/lower blend weights and event instants, not just sampled animation frames. Shader matrix transpose paths must be tested separately from CPU row-major storage.

## Textures / 3D content / audio by platform
- Import decoded .dds and other art into a color-correct intermediate (PNG/TIFF/KTX2 source as appropriate), preserve normal/height vs sRGB differences, alpha coverage, cubemaps, texture arrays, mips, UV transforms and texture names.
- Android compression candidates ASTC for capable devices and ETC2 fallback (validate render backend capability); iOS prefer ASTC on supported hardware. Lossless special/UI/icon masks where artifacts matter. Source asset size × mip factor ≈ `1 + 1/4 + 1/16 + ... ≈ 4/3` for large 2D textures; GPU bytes per block = ceil(w/blkW)×ceil(h/blkH)×bytesPerBlock summed by mip; include padding and runtime residency.
- Dynamic geometry: instantiate mesh+material IDs, terrain chunks, texture splat, normal, collision, navmesh, map transition gates. Group streamed cells with dependency closures; avoid a single 55k-file raw extraction on device.
- Audio: ensure .wav/.ogg support with platform decoder, controlled resampling/channel mix, event and positional volume, seamless BGM loops; metadata test vs original source.

## Pack graph and checks
Export `content-index.json` (native ID → platform asset bundle path/offset/hash and dependency IDs), deterministic byte ordering, 4–32 MiB initial suggested chunks (benchmark; no claimed optimal value), zstd/other audited compression and decompression limits, immutable content-addressed names, signed top manifest. Build outputs independently for Android Vulkan/GLES and iOS Metal shaders. Emit UNCONVERTIBLE path list and block release if client-required.

References: [existing data format analysis](../codebase/DATA_FORMATS.md) · [exact conversion math reference](../godotport/04_CONVERSION_MATH_AND_VALIDATION.md) · [source rendering map](../codebase/RENDERING.md).
