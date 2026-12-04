# Legacy retirement → successor equivalence and no-loss register

**RETIRE means stop shipping the legacy component after proof; never delete source/asset history.** Required ledger columns: legacy_path/function, old behavior, modern_equivalent, owner, required input/output mapping, feature/data/wire/UI parity fixture, risks, verifier, retirement_gate. ALL rows below are PROPOSED and **not approved for retirement**.

## Rendering and runtime

| Original reference (under RanSource/) | Proposed equivalent | Retirement gate |
|---|---|---|
| GameClient/* (Win32/MFC) | RanGodot application and native platform exports | world, login, perf, error handling parity |
| Lib_Engine/DxFrame/* | Godot renderer/window/event lifecycle | resource restore, display/resume test |
| Lib_Engine/DxCommon/DxViewPort* | Camera3D and conversion utilities | projection/frustum/picking fixtures |
| Lib_Engine/DxCommon/DxLightMan* | Godot lights/environment | per-map lighting compare |
| Lib_Engine/DxCommon/DxFogMan* / DxSkyMan* / DxWeatherMan* | environment/sky/weather modules | effects and gameplay isolation parity |
| Lib_Engine/DxOctree/*, NaviMesh/* | world-stream/chunk, NavigationServer3D + physics | object/collision/visibility paths |
| Lib_Engine/Meshs/DxSkinMesh*, DxSkinChar*, DxAttBone* | GLB/Skeleton3D/skin/material/socket | skin/bone/equipment multi-frame |
| Lib_Engine/Meshs/DxAnimationManager*, DxSkinAni* | AnimationPlayer/Tree + event/timing manifest | blend/time/trigger parity |
| Lib_Engine/DxEffect/DxEffect*, DxTexEff*, DxPiece* | Godot shaders, VFX, per-piece scene assets | all effect variants and dependencies |
| Lib_Engine/DxEffect/DxMapEditMan* | RAN Studio World Editor | terrain/object/map serialization parity |
| Lib_Engine/DxSound/* | Godot audio stream/bus/3D audio | event/loop/volume/position |
| Lib_Engine/GUInterface/* | Godot Control+Theme and UI ID map | 6,891 control registry and handler matrix |
| Lib_ClientUI/Interface/* | Godot complete HUD, inventory, chat and panels | all per-menu/per-control actions |
| Lib_Client/DxGlobalStage*, DxLobyStage*, DxGameStage* | Godot login/lobby/world state machine | original server integration |
| Lib_Client/G-Logic/GLGaeaClient*, GLCharacter*, GLLandManClient* | replicated state/domain + scene controller | game state/protocol/render parity |
| Lib_Network/s_NetClient* | portable protocol codec and transport | byte fixtures and reconnect/security |
| Lib_Engine/TextTexture/* | Godot font/text render | localization, scale, bidi/IME |
| Lib_Engine/DxResponseMan* | Godot InputMap | all input/control and accessibility |

## Format and client package crosswalk

| Legacy files | Equivalent | Condition |
|---|---|---|
| data/object/*.x, data/skin/*.x, data/skeleton/*.x | GLB mesh/skin/skeleton and IR link | material/bone/attachment fixtures |
| data/animation/*.cfg/*.bin/*.rcc | typed clip metadata + animation GLB, archive reader | source loader/layout and timing fixtures |
| data/piece/*.pie/*.pis/*.pie15, data/skinobject/* | typed piece/equipment/vehicle resources | ID, dependency and preview parity |
| data/map/*.wld/*.wld0/*.mmp, data/glogic/level/*.lev | streamed world/level/minimap resource | terrain/collision/nav/portal accuracy |
| data/effect/*.egp, data/effect/char/*.effskin* | Godot VFX/attached particle/shader registry | variants, triggers and alpha parity |
| data/glogic/*, data/glogic/quest/*, data/glogic/npctalk/* | typed data/quest/dialogue IR | original native IDs and server validation |
| data/gui/*.xml, XMLList.ini, textures/gui/* | Godot Control scenes and UI atlas registry | localization and handlers |
| textures/**/* and data/textures/**/* | format-reviewed mobile/desktop textures | material, alpha, color profile, mips |
| sounds/**/* | Godot AudioStream assets and event map | loops/timing |
| CFG and Database (RanClient siblings) | **retain server-only** | private DB backup/SQL schema review; never convert into APK |
| Hackshield, D3DX/MFC runtime DLL, legacy .exe | replacement client and modern security controls | security/licensing and original client decommission plan |
| cFileList.bin / cVer.bin | signed launcher/content manifest | inspect exact legacy updater semantics before replacement |

The above are folder-family crosswalks; per-file status must be generated from Git and proven by conversion fixture. Unknown suffixes/default .bin names remain blockers.

## Authoring & administration

| Old editor / tool | Replacement RAN Studio module | Retirement condition |
|---|---|---|
| EditorItem | Items & Equipment | all item dialogs/format variants and export |
| EditGenItem | Drop/Generation Designer | rates, groups, condition tests |
| EditorItemMix | Recipes/Crafting | validation and readback |
| EditorSkill | Skills/Combat Designer | tree, actions, fx/anim links |
| EditorMobNpc | Monster/NPC Designer | AI/spawns/shops/drops |
| EditorNpcAction | Dialogue Designer | condition graph and actions |
| EditorQuest | Quest Designer | steps/rewards/references |
| EditorActivity | Activity/Event Designer | schedule/conditions/rewards |
| EditorLevel | World/Level Designer | WLD/LEV/piece/spawn/collision maps |
| EditorMapsList | World Atlas | map IDs/gates/axis |
| EditorSkinChar | Character Studio | rig/skin/animation |
| EditorSkinPiece | Equipment/Piece Studio | sockets/materials/model |
| EditorTaxi | Travel Designer | route IDs/charges |
| EditorText | Localization Workspace | locale ID and fallbacks |
| GameViewer | 3D Asset Viewer | all original preview modes |
| GameEmulator | Godot/portable test harness | offline/simulated stages/features |
| CryptionRCC / FileCrypt | isolated format/archive tool | byte compatibility, security |
| GMTool | audited RBAC Admin Console | every actual GMTool/Logic command tested, approval and audit |
| BugTrap | cross-platform diagnostics | crash and log capture |

## Components intentionally **not retired** by the port

- ServerLogin, ServerAgent, ServerField, ServerSession; authority paths GLGaeaServer/GLChar/GLAgentServer; SQL Server/ODBC and associated database scripts.
- Original source code, binary content and old editors as comparison or format oracle.
- Source-defined gameplay formulas, IDs and serialization layouts (may be reused in verified portable core).

No old project/library is safe for removal solely because a Godot replacement has the same name. Create a per-file ledger from [SOURCE_INDEX](../codebase/generated/SOURCE_INDEX.md) + [inventory](../codebase/DIRECTORY_INDEX.md), then obtain an independent feature-level signoff before retirement.
