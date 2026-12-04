# Serialization, loaders, formats and full dependency tracing

## Do not decode from filenames alone

For **every** extension or version, locate loader, writer, entry point, base stream/packing/crypt path and reference resolver. Derive a tagged intermediate representation (IR). The original legacy bytes remain immutable, and the IR is versioned separately from engine-specific export data.

| Family | Known implementation entry | Required record/edge verification |
|---|---|---|
| level .lev | Lib_Client/G-Logic/GLLevelFileSaveLoad.cpp:150–234,626–730 | Header, version, encoding, level requirements, monster schedule/gates, optional effect & landmark blocks, etc-function; axis/minimap side load |
| skill | Lib_Client/G-Logic/GLSkill.cpp:41–150; GLSkillMan* | VERSION, FILE_SBASIC/SAPPLY/SLEARN/SEXT_DATA/SPECIAL_SKILL/END; historical layout and per-section-size behavior |
| UI list & XML | Lib_Engine/GUInterface/ListXML.cpp:23–68, InterfaceCfgXml.cpp; Common/XMLEncrypt.cpp | NOR/ENC ordering, encrypted bytes, localization override by control ID, atlas/placement |
| global data | Lib_Client/G-Logic/GLogicData.cpp, GLogicDataLoad.cpp | folder or RCC, CharClass/defaults, item tables, skill/stat configuration and numeric types |
| character mesh | Lib_Engine/Meshs/DxSkinCharDataSaveLoad.cpp, DxSkinMeshLoad9.cpp | character pieces, bone palette, attachment transforms, textures/material IDs |
| animation | Lib_Engine/Meshs/DxAnimationManagerSaveLoad.cpp, DxAnimationSaveLoad.cpp, DxSkinAniControl.cpp | key unit/sec, interpolation, layers, blend weights, root motion, event timing |
| skeleton/piece | Lib_Engine/Meshs/DxAttBoneDataSaveLoad.cpp, DxSkinPieceSaveLoad.cpp, DxFrameSaveLoad.cpp, DxPieceDefine.cpp | parent/child, sockets, piece refs, skin and static mesh |
| map / terrain / object | Lib_Client/G-Logic/GLLevelFile.cpp, Lib_Engine/DxOctree/*, DxEffect/DxMapEditMan* | WLD/WLD0/MMP data, terrain, object and collision/nav, map links |
| effects | Lib_Engine/DxEffect/DxEffectFrameSaveLoad.cpp, DxEffect/*; Lib_Engine/DxEffect/Char/* | EGP/effskin and effect variations, blend/depth, particle lifetimes, attachment/trigger |
| NPC, quests, drops, activity | Lib_Client/G-Logic/GLCrowData*, GLQuest*, GLItem*, GLActivity* | IDs, references, dialog actions, item generation, conditions, rewards and versioning |
| transport/config | Lib_Network/s_NetClient*, s_CCfg*, Lib_Engine/Common/SUBPATH.cpp | original path search semantics, Windows capitalization, compression, message ID layout |

All paths above are under RanSource/. **Reader/writer association is the starting-point, not proof that each file subtype uses it.**

## Actual example: .lev

The source loader dispatches versions 0x000, 0x101, 0x102, 0x103, 0x104, 0x105 and current VERSION into historical loaders. The save path checks monster schedule leaders, writes the current version, and serializes level head, requirements, monster schedules, land gates, optional effect list, optional landmark list, misc level function. Flags connect list continuations. A client-specific path receives the D3D device; the portable parser **must not**.

Testing: for every observed version, use original save → independent parse → typed field assertions → independent write when lossless intended → original load and compare typed state. Preserve unknown/version-specific sections in sidecars, not silent truncation.

## Actual example: skill records

The GLSKILL stream has typed versioned sections and a size field. Some sections use WriteBuffer, others their own SAVE functions; do not assume the size means uniform payload bytes. Native main/sub ID determines name and description lookup. Test older versions and newer-version rejection intentionally.

## Actual example: encoded UI and text

XMLList.ini lists NOR before ENC. XMLCrypt flag is enabled for encoded entries. The runtime merges Common/current-language layouts by control ID. The content reference already recovered 41 XML layouts, 6,891 controls, 2,770 controls with texture references, and 2,353 text records. These are structural references: dynamic IDs, focus transitions, conditions and business logic still need tracing.

## Dependency graph specification

Node types: RawFile, LfsObject, SourceReader, SourceWriter, ArchiveEntry, LegacyRecord, ItemId, SkillId, MeshId, SkeletonId, TextureId, MaterialId, AnimationId, BoneId, SocketId, MapId, LevelId, NPCId, QuestId, EventId, UiControlId, LocaleStringId, GodotArtifact, BuildBundle, EditorDocument.

Edge types: contains, loads, saves, references, animates, attaches_to, material_for, localized_by, spawned_in, activated_by, requires, converts_to, replaces, server_only, tool_only. Record origin location, source line or binary offset, extraction confidence and proof. Do not generate dependency edges from names alone without tagging them NAME_CANDIDATE.

For each raw file:
1. Read magic/header/version and every record; capture byte offsets, alignments, sizes and checksums.
2. Resolve all embedded file paths and IDs case-insensitively using an explicit canonical path table; preserve original case.
3. Traverse references transitively, detect cycles, duplicates and missing targets, and preserve external/server-only links.
4. Emit structured IR, GLB/images/audio/Godot resources; keep source map and reversible transform data.
5. Produce a diffable import report and warnings/errors; no lossy fallback without explicit waiver.

## Conversion contract

Each converter declares versions-in/versions-out; output schema version; deterministic conversion policy; platform transforms; relationship validator; binary fixtures; roundtrip and original-client parity proof; lossiness statement; resource budgets; license flags.

Keep separate:
- **Legacy bytes** (possibly in LFS; no mutation).
- **Decoded typed IR** (engine-neutral, usable by unified Studio).
- **Godot-specific artifacts** (GLB, .tres, .res, scenes, shader/particle descriptors).
- **Package** (only needed runtime content, never server configs or DB backups).

Source references: [DATA_FORMATS](../codebase/DATA_FORMATS.md), [CONTENT_ASSETS](../codebase/CONTENT_ASSETS.md), [asset reference candidates](../codebase/generated/ASSET_REFERENCES.md), [source index](../codebase/generated/SOURCE_INDEX.md), [UI content-reference](../codebase/content-reference/README.md).
