# RanSource reuse vs adapter vs retirement (full source-module ownership)

**Do not import an entire Visual Studio library into Godot.** D3D9/MFC/Win32 and ODBC code is intertwined with GLGaea/GLCharacter. Make explicit **server**, **portable format/rules**, **client network**, **render/presentation**, **editor** and **vendor** domains first.

## 33 source-root directories and solution

See [01_REPOSITORY_LOCATION_ATLAS](01_REPOSITORY_LOCATION_ATLAS.md): all 33 direct RanSource directories plus RanOnline.sln are enumerated with first-pass dispositions. Per-file complete inventory lives under [inventory/RanSource](../codebase/inventory/RanSource/README.md). All individual C++ source/header code pages are under [generated/SOURCE_INDEX](../codebase/generated/SOURCE_INDEX.md). If a file cannot be confidently assigned below, disposition=REVIEW, not DELETED.

## Server preserved as authority

- **ServerLogin / ServerAgent / ServerField / ServerSession**: unchanged executable behavior for first Godot client compatibility phase.
- **Lib_Network/s_CLoginServer*, s_CAgentServer*, s_CFieldServer*, s_CSessionServer*** and all s_CClient* server handlers: preserve; map request/response paths.
- **Lib_Client/G-Logic/GLGaeaServer*, GLChar*, GLCharAG*, GLAGLandMan*, GLPVPTyranny*Field/Agent, GLPVPSchoolWars*Field/Agent, GLPVPCaptureTheFlag*Field/Agent**: preserve authoritative server logic.
- **Lib_Network/s_COdbc* and s_CDbAction*; Lib_Client/DbActionLogic***: retain persistence and database ownership; no DB writes from player client.

Server modernization (Linux, alternate DB, distributed backend) is explicitly **not** in P1/P2; it can be planned after network and gameplay parity.

## Shared gameplay data and calculations: selective reuse

Candidate portable families in **Lib_Client/G-Logic/**:
GLCharData*, GLCharDefine*, GLItem*, GLItemMan*, GLItemGenerate*, GLSkill*, GLFactData*, GLInventory*, GLQuest*, GLQuestMan*, GLCrowData*, GLMapList*, GLMapNode*, GLLevelHead*, GLLevelRequire*, GLLevelFile*, GLMaterial*, GLMoney*, GLStringTable*, GLogicEx*, GLogixExPC*, GLPet*, GLSummon*, GLVehicle*, GLActivity*.

**File-by-file cut:** classify: pure structure/constants; serializer/decoder; deterministic math; client replicated state; authoritative state mutation; D3D or MFC/DXUTIL calls; ODBC calls; global singletons; Win32 threads; compiler/region flags. Only pure structures, verified serializer and truly portable deterministic math are candidates for RanPort/Core. Some named 'shared' classes cannot be copied due to transitive platform dependencies. Rebuild compiler-tested with C++20 and bitness/padding audit.

## Lib_Engine: exact subdirectories and migrations

| Original location | Retain as source/decoder? | Replacement runtime |
|---|---|---|
| Common/ | extract SUBPATH, encoders, file abstractions after audit | platform path/catalog and format IR |
| DxCommon/ | viewport math and texture/font/light/collision **reference** | Godot camera, lights, input, render |
| DxCommon9/ | D3D9-only utilities, reference | Godot graphics interfaces |
| DxFrame/ | device lifecycle/swap/present **reference** | Godot app/runtime |
| DxOctree/ | world scene/culling/serialization reference | world streaming and Godot culling |
| DxEffect/ | effect records, shaders, pieces and map editor reference | Godot shader, VFX and world converter |
| DxSound/ | event/asset/audio metadata reference | Godot audio |
| G-Logic/ | engine gameplay spatial logic reference | portable converter and Godot runtime |
| GUInterface/ | original control IDs/layout/visibility/atlas rules | Godot Control trees + input |
| Hash/ | hash algorithm **after verification** | portable hashes and checksums |
| Meshs/ | mesh, skin, bone, animation parser algorithms | GLB/AnimationTree/Skeleton3D |
| NaviMesh/ | navigation data and algorithms reference | NavigationServer3D / offline nav conversion |
| TextTexture/ | font shaping/texture rules reference | Godot fonts, labels and RichTextLabel |
| Utils/ | selective portable functions | portable core or editor utils |
| Crypt.cpp/.h | serializer/crypt behavior if proven | isolated converter; no hardcoded secrets |
| DxResponseMan.cpp/.h | Windows input event routing | Godot Input actions |
| stdafx.cpp/.h, vcxproj | build scaffolding | retained only in original solution |

Shader classes in DxEffect such as DxShader*, DxEffectWater*, DxEffectRiver*, DxEffectShadow*, DxEffectCloth*, DxEffectRainDrop*, DxEffectGlow*, DxEffectTiling*, DxPiece*, DxMapEditMan*, and DxTexEff* each require feature-level inspection; do not collapse them to one generic particle system.

## Client / UI runtime replacement

| Original | Replace/adapt with |
|---|---|
| GameClient/* | Godot project, platform entry/renderer/window, native module |
| Lib_Client/DxGlobalStage*, DxLobyStage*, DxGameStage* | Godot login/lobby/world state controllers and scene transitions |
| Lib_Client/G-Logic/GLGaeaClient*, GLCharacter*, GLLandManClient*, GLCrowClient*, GLPetClient*, GLSummonClient* | replicated-world model (client) + scene representations |
| Lib_ClientUI/Interface/* (~many hundred C++ widgets) | Godot Control scenes and shared design system |
| Lib_Engine/GUInterface/* | Godot UI framework and compatibility ID mapper |
| Lib_Network/s_NetClient* | new portable transport/protocol adapter; keep original packet semantics |

## Authoring and administrative executables

Original EditGenItem, EditorActivity, EditorItem, EditorItemMix, EditorLevel, EditorMapsList, EditorMobNpc, EditorNpcAction, EditorQuest, EditorSkill, EditorSkinChar, EditorSkinPiece, EditorTaxi, EditorText, GameViewer, GameEmulator and GMTool remain available until their **individual read, edit, write, preview, undo and export** workflows are demonstrated in RAN Studio. CryptionRCC/FileCrypt remain as independent utilities/decoder references until byte compatibility proven.

## Lib_Helper, Lib_ZLib, Tik, BugTrap, res

- Lib_Helper and Lib_ZLib: audit headers, compiler flags, platform assumptions, license and transitive dependencies; compare compression bytes before replacing codec.
- Tik: historical DirectX headers/libs and other dependencies; inventory binary licenses, CVEs, platform redistribution limits; never link against them on Android/iOS by assumption.
- BugTrap/res: preserve historical crash/reporting and Windows resources as reference, replace only when equivalent observability/icons are verified.
- Project/solution files: retain for comparison/build and server/editor support; add new build graph instead of editing 33 old vcxproj projects upfront.

## Source-refactoring seam

Create RanPort/Core (pure types/calculation/parser tests), RanPort/Protocol (framing, ID definitions, legacy codec and client state machine), RanPort/Converters (binary decoder → typed IR → GLB/resources), RanGodot (GDExtension or GDScript bridge + scenes), RanStudio (edit/publish/api). Define C ABI boundaries where external/mobile plugins require stable interop. No MFC, Direct3D headers, ODBC or WinSock headers may appear in the portable public interface.

**Retirement is conditional:** original Client, editor, renderer and UI are not removed until parity tests pass. See [16_RETIREMENT_EQUIVALENCE_REGISTER](16_RETIREMENT_EQUIVALENCE_REGISTER.md).
