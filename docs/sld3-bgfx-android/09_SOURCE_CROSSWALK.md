# Source-by-source portability crosswalk: no silent retirement
## Original RanSource root: all direct modules + solution
| Legacy path | Source ownership / Android/iOS disposition |
|---|---|
| `RanOnline.sln` | preserve original VS2022 build, derive true compile flags; new mobile CMake/Gradle/Xcode separate |
| `BugTrap` | archive Windows crash integration; replace with crash reporter/redacted telemetry |
| `CryptionRCC` | controlled RCC decoder/encoder worker only after proven format/security |
| `EditGenItem` | Studio drop/generation editor |
| `EditorActivity` | Studio activity planner |
| `EditorItem` | Studio Item editor |
| `EditorItemMix` | Studio item mix/recipe editor |
| `EditorLevel` | Studio level/world editor |
| `EditorMapsList` | Studio map registry |
| `EditorMobNpc` | Studio mob/NPC editor |
| `EditorNpcAction` | Studio dialogue/action editor |
| `EditorQuest` | Studio quest editor |
| `EditorSkill` | Studio skill designer |
| `EditorSkinChar` | Studio character/animation editor |
| `EditorSkinPiece` | Studio skin/piece editor |
| `EditorTaxi` | Studio taxi/travel editor |
| `EditorText` | Studio text/localization editor |
| `FileCrypt` | isolated legacy file/crypto compatibility tool |
| `GMTool` | separately authorized Admin API+Studio console, never included in player app |
| `GameClient` | replace Win32 startup, MFC/Direct3D, input, anti-cheat with SDL3/bgfx mobile client |
| `GameEmulator` | new portable deterministic test/sandbox viewer; retain old oracle |
| `GameViewer` | Studio mesh/character/effect viewer |
| `Lib_Client` | **SPLIT**: keep GLChar/GLGaeaServer/DB on server; port read-only client model/stages and shared verified numeric logic |
| `Lib_ClientUI` | rebuild all 794 tracked files' UI features, mapping per file and per action |
| `Lib_Engine` | isolate asset readers/writers/math; replace all D3D9 render/audio/UI subsystems; 796 tracked paths |
| `Lib_Helper` | audit utilities, portable reuse only after headers/licenses/OS calls verified |
| `Lib_Network` | keep original Windows server I/O/ODBC; implement portable client packet codec/network; preserve original wire |
| `Lib_ZLib` | audited compression compatibility, validate exact framing and decompression limits |
| `ServerAgent` | **KEEP** authoritative coordination/service |
| `ServerField` | **KEEP** authoritative world/service |
| `ServerLogin` | **KEEP** authoritative login/service |
| `ServerSession` | **KEEP** sessions/DB coordination |
| `Tik` | Windows/DirectX/SDK/dependency archive; audit third-party rights, do not ship old .lib/.dll |
| `res` | Win32 resource art/reference only; re-import licensed art to Studio |

## Deep source files controlling mobile compatibility
| Feature | Original exact file/family | Portable module |
|---|---|---|
| device/stage entry | `GameClient/GameClientWndD3d.cpp`, `Lib_Engine/DxFrame/d3dapp.cpp` | SDL3 host, bgfx views and SDL event loop |
| login/global FSM | `Lib_Client/DxGlobalStage.cpp` | original protocol adapter + lobby state |
| lobby stage | `Lib_Client/DxLobyStage.cpp`, `DxLobyStageSelectChar.cpp`, `DxLobyStageCreateChar.cpp` | mobile lobby and character features |
| gameplay/world stage | `Lib_Client/DxGameStage.cpp` | mobile world update/render scheduling |
| client replica | `Lib_Client/G-Logic/GLGaeaClient.cpp, GLCharacter*` | actor snapshots/visual prediction and UI state |
| world simulation | `Lib_Client/G-Logic/GLGaeaServer.cpp, GLChar.cpp` | keep ServerField rules |
| DB effects | `Lib_Client/DbActionLogic*.cpp`, `Lib_Network/s_COdbc*.cpp, s_CDbAction*.cpp` | keep private Windows servers |
| networking | `Lib_Network/s_NetClient*, s_C*ServerMsg*, RcvMsgBuffer*, SendMsgBuffer*` | byte-level codec and stage dispatcher |
| coordinate camera | `Lib_Engine/DxCommon/DxViewPort.cpp` | basis/units/clip/view/proj/picking adapter |
| world sector and collision | `Lib_Engine/DxOctree/*, DxCommon/NsOCTree*, NaviMesh/*` | streamed chunk map, physics/culling |
| environmental rendering | `Lib_Engine/DxCommon/DxLightMan*, DxFogMan*, DxSkyMan*, DxWeatherMan*` | bgfx world environment/shaders |
| postprocessing | `Lib_Engine/DxCommon/DxGlowMan*, DxPostProcess*, DxCubeMap*, DxShadowMap*` | bgfx framegraph/buffers |
| skeletal assets | `Lib_Engine/Meshs/DxSkinMesh9*, DxSkinChar*, DxAttBone*, DxSkinPiece*, SAnimation*` | typed mesh/rig/clip IR + shader |
| VFX and CharEffect | `Lib_Engine/DxEffect/Char/*, EffAni/*, EffKeep/*, EffProj/*, Single/*, DxEffectMan*, DxPieceEff*` | VFX graph/editor and runtime components |
| terrain/edit effects | `Lib_Engine/DxEffect/DxMapEditMan*, DxMapBlend*, DxEffectTiling*` | Studio world editor pipeline |
| UI parsing/focus | `Lib_Engine/GUInterface/InterfaceCfgXml*, ListXML*, UIControl*, UIFocusContainer*, UIRenderQueue*` | UI ID import/viewmodel/focus |
| UI windows | `Lib_ClientUI/Interface/*`, nested `AutoSystemWindow`, `CharacterWindow`, `ItemRebuild` | responsive screens |
| audio | `Lib_Engine/DxSound/*` | SDL3 audio or audited mixer |
| original render files | `Lib_Engine/DxCommon9/*`, `DxFrame/*` | never compile Win32/D3D9 libraries into Android |
| source game data | `Lib_Client/G-Logic/GLItemMan*, GLSkillMan*, GLQuest*, GLLevelFileSaveLoad.cpp` | format IR read/safe client subset |
| original game code math | `Lib_Client/G-Logic/GLogicEx*, GLogixExPC*, GLogicExNPC*, GLInventory.cpp` | server invariants + golden vectors |
| admin control | `GMTool/Logic/GMToolOdbcUser*, GMToolOdbcChar*, GMToolOdbcPet*, GMToolOdbcShop*, GMToolOdbcVehicle*` | audited Admin Gateway/Studio |

## Source version/toolchain blockers
Actual `RanOnline.sln` says Visual Studio 17.10 and references multiple C++ projects. Runtime source uses Win32/MFC/D3D9/D3DX, original UI message routing, sockets/Overlapped I/O and legacy crypt/auth DLLs. These are **not ARM-compatible build inputs**. Identify each include/lib and conditional compiler macro via [BUILD_INDEX](../codebase/generated/BUILD_INDEX.md) and [unresolved includes](../codebase/generated/INCLUDE_UNRESOLVED.md); flag unknowns before marking portable. Rebuild portable data classes in C++20 without platform macros and reconcile server/compiler ABI before sharing structs.

## Original RanClient root disposition
- `RanClient/CFG`: 4 original server .cfg — exclude from mobile/R2 public.
- `RanClient/Database`: four SQL Server backup files and 19 SQL scripts — exclude, protect.
- `RanClient/RAN EP7`: game distribution; original `data` folders (animation, editor, effect, glogic, glogicserver, gui, help, map, object, piece, skeleton, skin, skinobject, textures), `textures`, `sounds`, root ini/updater, Hackshield, Windows executables and DLLs. See [content matrix](02_CONTENT_CONVERSION.md).

## Mapping correctness and evidence
This page maps **direct source owners and selected key implementation files**; it **does not individually narrate every one of 59,351 files**. The actual complete per-file index is the existing [manifest CSV registry](../godotport/generated/manifest/README.md) and [source inventories](../codebase/inventory/RanSource/README.md), [client inventories](../codebase/inventory/RanClient/README.md). A full port must join these inventories to the mobile-specific E3–E5 conversion/action ledger; neither a folder list nor a proposed replacement is proof of completed behavior.
