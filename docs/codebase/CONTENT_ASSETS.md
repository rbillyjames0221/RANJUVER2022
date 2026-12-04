# Runtime content, serialized formats and resource connections

The import includes a runtime package at `RanClient/RAN EP7`, not directly at RanClient. CFG and Database are siblings. Preserve paths when deploying Windows binaries or porting file loaders.

## Actual path constants (verified)

`RanSource/Lib_Engine/Common/SUBPATH.cpp:7–56` defines Data, Data/Editor, Piece, Piece/Edit, Skin, Skeleton, Animation, SkinObject, Map, GLMap, GLogic, GLogicServer, Tiles, Object, StaticMesh, Textures, Textures/Shadow, Club, Effect, Shaders, Data/Effect/Char, Data/GUI, GLogic/NPCTALK, Quest, Level, Sounds/Sfx and Sounds/BGM, plus Logs paths. Not every constant has a corresponding tracked folder. Case-insensitive Windows paths are not automatically case-insensitive on Linux.

`Lib_Client/G-Logic/GLogicData.cpp:36–64` chooses direct data directories when bPack is true; otherwise sets GLogic.rcc, Quest/Quest.rcc, Level/Level.rcc, NpcTalk/NpcTalk.rcc and calls CUnzipper::LOADFILE_RCC. The boolean's actual semantics follow code, not its name. LoadAniSet (68–90) loads skin data dummy and groups animation information by main/subtype.

## Client file families from the Git tree

| Directory | Observed file types and counts | Runtime/authoring entry points |
|---|---|---|
| data/animation | 6,734 cfg, 6,228 bin, 1 rcc | DxAnimationManager*, DxSkinAniMan*, SAnimation* |
| data/effect | 3,247 egp | DxEffect managers/group/effect resource serialization |
| data/effect/char | 190 effskin_a, 12 effskin, 1 variant | DxEffect/Char, character effects |
| data/glogic | 302 files, including crowsale, charset, npcex, classconst, npcshop, ini, bin, txt | GLogicData*, GLItemMan, GLSkillMan, GLCrowData, GLMapList, GLStringTable |
| data/glogic/level | 210 lev | GLLevelFile*, GLLevelHead, editor level |
| data/glogic/npctalk | 313 ntk plus backup-named file | NpcTalk, EditorNpcAction |
| data/glogic/quest | 882 qst plus lst | GLQuestMan, GLQuest*, EditorQuest |
| data/glogicserver | 622 files: bin, genitem, ini, als, charclass | GLogicDataLoad, item generation, GLAutoLevel, server game constants |
| data/gui | 41 xml and 1 ini | InterfaceCfgXml, RanXML, Inner/OuterInterface |
| data/map | 150 mmp, 74 wld, 56 wld0, 1 bak | GLLevelFile, NsOCTree*, mesh/world/collision loaders, minimap; verify MMP loader |
| data/object | 718 x | Static mesh/scene graph and world object loaders |
| data/piece | 339 pis, 209 pie, 56 pie15 | DxPieceDefine, skin/static piece serialization |
| data/skeleton | 740 x, 1 mxf, 1 lst | Skeleton/animation/bone loader |
| data/skin | 2,686 files (mostly x) | DxSkinMesh*, DxSkinChar* |
| data/skinobject | 14,654 files: cps, chf, abl, aps, abf, vps, vcf and others | DxSkinCharData, DxSkinPiece*, DxAttBone*, DxVehicleData, dependent mesh/material loaders |
| textures and data/textures | categorized art files | TextureManager, UI texture atlas, mesh material, effects |
| sounds/bgm and sounds/sfx | audio files | DxSound, stage and effect/gameplay sound calls |
| data/editor | cursor/preview x resources | CCursor, editor and view tools |
| Hackshield + runtime DLLs | executable/plugin/support files | GameClientHS, Protection and legacy runtime integrations |

Counts are inventory evidence; the associations are entry points to trace. Proprietary file format byte layouts, magic/version, endian, optional records and inter-asset references must be established through actual Save/Load code and hydrated binary inspection. Generated source pages identify format-related function bodies, serialized fields, branch tests and named resource strings. Do not interpret a Git LFS pointer as a game asset or assume all art is referenced.

## Authoring and portability

Editors share the game's runtime data structures. Follow the exact corresponding read/write methods (often LOAD_*, SAVE, LoadCsv/SaveCsv) for format versions. Preserve native IDs, case-insensitive path lookup behavior, texture references, animation timing and default data. Validate round-trip bytes/semantics and load the resulting content in client and server. Compiled DLLs and backup databases are not decompiled in this reference.
