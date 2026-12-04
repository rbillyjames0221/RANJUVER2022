# Exhaustive repository location atlas and owners

This page maps **directory owners** and directs per-file work to the original exhaustive 59,351-file inventory; it is deliberately not a substitute for the per-file indexes. A static association is not an audited runtime call edge.

## Source root (all 33 direct subdirectories + solution)

| Source path under RanSource/ | Current job | Migration disposition |
|---|---|---|
| RanOnline.sln | VS2022 project graph | KEEP for original baseline; add new CMake/Godot builds |
| BugTrap | crash reporting | KEEP legacy; choose native/mobile crash reporting separately |
| CryptionRCC | pack/resource crypto tools | REUSE DECODER CANDIDATE; verify actual algorithms and keys before any distribution |
| EditGenItem | item generation / drop editor | REPLACE in unified RAN Studio after parity |
| EditorActivity | activity editor | REPLACE after parity |
| EditorItem | item/definition editor | REPLACE after parity |
| EditorItemMix | recipes editor | REPLACE after parity |
| EditorLevel | map/level editor | REPLACE after parity |
| EditorMapsList | map registry/editor | REPLACE after parity |
| EditorMobNpc | monster/NPC editor | REPLACE after parity |
| EditorNpcAction | dialogue/actions editor | REPLACE after parity |
| EditorQuest | quest/step editor | REPLACE after parity |
| EditorSkill | skill editor | REPLACE after parity |
| EditorSkinChar | characters editor | REPLACE after parity |
| EditorSkinPiece | equipment/piece editor | REPLACE after parity |
| EditorTaxi | routes/station editor | REPLACE after parity |
| EditorText | text/localization editor | REPLACE after parity |
| FileCrypt | encryption/pack tool | RETAIN for compatibility; extract converter only with tests |
| GMTool | privileged GM/admin desktop tool | REPLACE in audited server-side RAN Studio Admin |
| GameClient | Windows executable/window/stage bootstrap | RETIRE only after Godot complete |
| GameEmulator | game test/preview executable | REPLACE with Godot test harness when equivalent |
| GameViewer | previews of assets and characters | REPLACE with Studio Preview |
| Lib_Client | client/server shared rules, stages, DB actions | SPLIT; never assume safe wholesale reuse |
| Lib_ClientUI | DirectX UI widgets and interface orchestration | REBUILD as Godot Control scenes |
| Lib_Engine | D3D9, mesh/animation/effect, sound, UI and binary loaders | RETAIN decoder algorithms; REPLACE graphics/audio/UI runtime |
| Lib_Helper | utility code | AUDIT portability and license before reuse |
| Lib_Network | socket, server, packet, ODBC and auth | KEEP server; replace/port only client-side protocol |
| Lib_ZLib | compression | PRESERVE compatibility implementation and test byte parity |
| ServerLogin | authentication service shell | KEEP original |
| ServerAgent | agent/coordinator shell | KEEP original |
| ServerField | authoritative world simulation shell | KEEP original |
| ServerSession | session/DB coordinator shell | KEEP original |
| Tik | bundled SDKs, runtime libs, Lua/TBB/DirectX | LICENSE/SECURITY AUDIT; NEVER cross-ship blindly |
| res | Win32 resources | ARCHIVE; extract only reusable artwork/text with rights review |

Detailed subdirectory inclusion, specific file membership and full original filenames:
[source inventory](../codebase/inventory/RanSource/README.md) · [source implementation index](../codebase/generated/SOURCE_INDEX.md) · [build graph](../codebase/generated/BUILD_INDEX.md) · [module edges (candidates)](../codebase/generated/MODULE_EDGES.md).

## Deep source locations that control the port

| Original location | Read/inspect for | Target owner |
|---|---|---|
| GameClient/GameClientWndD3d.cpp | D3D device lifecycle and top-level render | RanGodot application |
| Lib_Client/DxGlobalStage.cpp | connect/login/state dispatch | Godot state machine and client adapter |
| Lib_Client/DxLobyStage*.cpp | server, character select and create | Godot lobby |
| Lib_Client/DxGameStage.cpp | world update, render pass order and input | Godot world controller |
| Lib_Client/G-Logic/GLGaeaClient.cpp | client world update/message handlers | portable client model + Godot scene systems |
| Lib_Client/G-Logic/GLGaeaServer.cpp | authoritative world | original ServerField |
| Lib_Client/G-Logic/GLChar*.cpp | character server behavior and DB | server-only |
| Lib_Client/G-Logic/GLCharacter*.cpp | local character mirror, actions | new client state/protocol |
| Lib_Client/G-Logic/GLogicEx.cpp, GLogixExPC.cpp, GLogicExNPC.cpp | rule math and regional switches | authoritative test vectors; optional read-only client prediction |
| Lib_Client/G-Logic/GLLevelFileSaveLoad.cpp | .lev versions, load/save | offline level converter |
| Lib_Client/G-Logic/GLSkill.cpp | skill versions | portable skill parser |
| Lib_Client/G-Logic/GLogicData.cpp and GLogicDataLoad.cpp | data path / RCC / config | content resolver |
| Lib_Client/G-Logic/GLInventory.cpp | inventory occupancy | parity tests, not client-granted inventory |
| Lib_Engine/Common/SUBPATH.cpp | path constants | source catalog / path normalizer |
| Lib_Engine/DxCommon/DxViewPort.cpp | LH view/projection, frustum/picking | conversion math/Godot camera |
| Lib_Engine/Meshs/* | .x mesh, skin, skeleton, animation, attachments | offline converters + Godot scenes |
| Lib_Engine/DxEffect/* | shader/effects/piece/water/weather-related | VFX + scene converters |
| Lib_Engine/DxOctree/*, NaviMesh/* | visibility/nav/collision | world conversion + Godot navigation |
| Lib_Engine/GUInterface/* | GUI XML, focus, input, layout, atlas | modern Godot UI importer |
| Lib_ClientUI/Interface/* | every HUD/panel feature | RAN UI compatibility registry |
| Lib_Network/s_NetClient*, RcvMsgBuffer*, SendMsgBuffer* | handshake/framing/client transport | protocol adapter |
| Lib_Network/s_C*Server*, s_C*Client*, s_COdbc*, s_CDbAction* | routing/database/session | audit; KEEP original authority |
| Lib_Client/DbActionLogic* | DB gameplay operation links | KEEP authority |
| GMTool/Logic/* | privileged commands | audited Studio Admin |

## Client directory root: all directories, including non-asset files

- **RanClient/CFG/**: four service configuration files (Session, Field, Agent, Login). Server-only, secret-scanning and runtime config migration; never ship to Godot.
- **RanClient/Database/**: RanGame1.bak, RanLog.bak, RanShop.bak, RanUser.bak, and **Database/Other/** (19 SQL scripts). Server-only, isolate and restore on disposable instances before schema claims.
- **RanClient/RAN EP7/**: original distribution root; contains Hackshield/, data/, sounds/, textures/, .ini settings, .bin patch/version metadata, executable and old Windows DLLs.
- **RAN EP7/Hackshield/** and nested /asc: historical protection components. Not cross-platform or approved for reuse.
- **RAN EP7/data/**: animation/, editor/, effect/ (and effect/char), glogic/ (level/, npctalk/, quest/), glogicserver/, gui/, help/, map/, object/, piece/, skeleton/, skin/, skinobject/, textures/.
- **RAN EP7/sounds/**: bgm/, sfx/.
- **RAN EP7/textures/**: Costume/, bike/, blackcatyb/ (nested Costume), bulletin/, char/, club/, costum/, effect/ (nested skill/magic), gui/ (nested mini), item/, lobby/, log_in/, madara/, map/ (nested ldg), minimap/, mob/, shadow/, worldbattle/, plus DDS files directly in textures/.

No one should infer actual runtime use or relative path from an extension alone. The **literal** package is RanClient/RAN EP7, not RanClient/data. Preserve spelling, spaces and case; Linux/macOS file systems may be case-sensitive.

## Every-file navigation

[All source directory inventories](../codebase/inventory/RanSource/README.md) and [all client directory inventories](../codebase/inventory/RanClient/README.md) include every tracked filename at their nested leaf pages. [DIRECTORY_INDEX](../codebase/DIRECTORY_INDEX.md) is the flattened directory guide. [Generated asset reference candidates](../codebase/generated/ASSET_REFERENCES.md) are static strings and must be verified by binary dependency inspection.

Required next artifact generated from Git, [tools/build_manifest.py](tools/build_manifest.py): exact one-row-per-file registry, unknown formats and case/ID collision report. Its failure to run or an incomplete inventory **blocks** the 'everything mapped' claim.
