# Complete tracked-directory and file inventory

Snapshot: `e1ba48e55d97cf692338888fc7eaf463ac257d2e`. This index is generated from complete Git trees (not a filesystem guess). Every tracked blob and directory below is represented; empty directories cannot be represented by Git. File sizes are Git blob sizes, not hydrated LFS asset sizes. Purpose labels are subsystem descriptions, not proof that every asset is used. The implementation and reverse-reference indexes are separate.

## RanSource

| Directory | Direct files | Purpose |
|---|---:|---|
| [RanSource](inventory/RanSource/README.md) | 1 | Windows C++ game, server and authoring source; Visual Studio solution RanOnline.sln. |
| [RanSource/BugTrap](inventory/RanSource/BugTrap/README.md) | 117 | Crash handling integration. |
| [RanSource/BugTrap/res](inventory/RanSource/BugTrap/res/README.md) | 5 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/CryptionRCC](inventory/RanSource/CryptionRCC/README.md) | 10 | Resource cryptography utility/project; do not infer its exact format from name alone. |
| [RanSource/CryptionRCC/res](inventory/RanSource/CryptionRCC/res/README.md) | 1 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditGenItem](inventory/RanSource/EditGenItem/README.md) | 11 | Generated item/drop data authoring. |
| [RanSource/EditGenItem/res](inventory/RanSource/EditGenItem/res/README.md) | 1 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorActivity](inventory/RanSource/EditorActivity/README.md) | 17 | Activity record editor. |
| [RanSource/EditorActivity/res](inventory/RanSource/EditorActivity/res/README.md) | 1 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorItem](inventory/RanSource/EditorItem/README.md) | 39 | Item data editor; GLItem/GLItemMan and inventory. |
| [RanSource/EditorItem/res](inventory/RanSource/EditorItem/res/README.md) | 3 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorItemMix](inventory/RanSource/EditorItemMix/README.md) | 12 | Item combination recipe authoring; GLItemMix/GLItemMixMan. |
| [RanSource/EditorItemMix/res](inventory/RanSource/EditorItemMix/res/README.md) | 1 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorLevel](inventory/RanSource/EditorLevel/README.md) | 61 | World/level authoring; GLLevelFile, map and engine world resources. |
| [RanSource/EditorLevel/res](inventory/RanSource/EditorLevel/res/README.md) | 3 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorMapsList](inventory/RanSource/EditorMapsList/README.md) | 9 | Map list authoring; GLMapList/GLMapNode. |
| [RanSource/EditorMapsList/res](inventory/RanSource/EditorMapsList/res/README.md) | 1 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorMobNpc](inventory/RanSource/EditorMobNpc/README.md) | 29 | Monster/NPC data authoring; GLCrowData and runtime GLCrow. |
| [RanSource/EditorMobNpc/res](inventory/RanSource/EditorMobNpc/res/README.md) | 1 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorNpcAction](inventory/RanSource/EditorNpcAction/README.md) | 37 | NPC action/dialogue authoring. |
| [RanSource/EditorNpcAction/res](inventory/RanSource/EditorNpcAction/res/README.md) | 1 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorQuest](inventory/RanSource/EditorQuest/README.md) | 36 | Quest data authoring; GLQuest, GLQuestMan, GLQuestStep. |
| [RanSource/EditorQuest/res](inventory/RanSource/EditorQuest/res/README.md) | 2 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorSkill](inventory/RanSource/EditorSkill/README.md) | 26 | Skill record authoring; GLSkill, GLSkillBasic, GLSkillApply. |
| [RanSource/EditorSkill/res](inventory/RanSource/EditorSkill/res/README.md) | 1 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorSkinChar](inventory/RanSource/EditorSkinChar/README.md) | 30 | Character skin editor; Meshs/DxSkinChar. |
| [RanSource/EditorSkinChar/res](inventory/RanSource/EditorSkinChar/res/README.md) | 3 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorSkinPiece](inventory/RanSource/EditorSkinPiece/README.md) | 72 | Skin piece editor; Meshs/DxSkinPieceContainer. |
| [RanSource/EditorSkinPiece/res](inventory/RanSource/EditorSkinPiece/res/README.md) | 4 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorTaxi](inventory/RanSource/EditorTaxi/README.md) | 13 | Taxi/station authoring; GLTaxiData and GLTaxiStation. |
| [RanSource/EditorTaxi/res](inventory/RanSource/EditorTaxi/res/README.md) | 1 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/EditorText](inventory/RanSource/EditorText/README.md) | 28 | Text/localization authoring; GLStringTable and text loaders. |
| [RanSource/EditorText/res](inventory/RanSource/EditorText/res/README.md) | 2 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/FileCrypt](inventory/RanSource/FileCrypt/README.md) | 11 | File encryption utility/project. |
| [RanSource/FileCrypt/res](inventory/RanSource/FileCrypt/res/README.md) | 1 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/GMTool](inventory/RanSource/GMTool/README.md) | 154 | Administrative tool and related logic/resources. |
| [RanSource/GMTool/Logic](inventory/RanSource/GMTool/Logic/README.md) | 32 | Subdirectory of RanSource/GMTool; inspect inventory and links rather than assuming functionality. |
| [RanSource/GMTool/res](inventory/RanSource/GMTool/res/README.md) | 2 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/GameClient](inventory/RanSource/GameClient/README.md) | 14 | Windows/MFC game entry point, window, D3D application integration and device/frame lifecycle. |
| [RanSource/GameClient/res](inventory/RanSource/GameClient/res/README.md) | 1 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/GameEmulator](inventory/RanSource/GameEmulator/README.md) | 19 | Game emulator application; inspect its project and stage initialization before using as a test harness. |
| [RanSource/GameEmulator/res](inventory/RanSource/GameEmulator/res/README.md) | 3 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/GameViewer](inventory/RanSource/GameViewer/README.md) | 33 | Asset/viewer application; preview support and editor-related projects. |
| [RanSource/GameViewer/res](inventory/RanSource/GameViewer/res/README.md) | 3 | Windows resource files for the containing project (icons, bitmaps, RC resources). |
| [RanSource/Lib_Client](inventory/RanSource/Lib_Client/README.md) | 34 | Shared gameplay, stages, loading, DB action bridges and network message integration; used beyond the client. |
| [RanSource/Lib_Client/G-Logic](inventory/RanSource/Lib_Client/G-Logic/README.md) | 377 | Character, NPC, combat, inventory, skills, quest, level, party, guild, pets, PvP, data records and client/field/agent logic. |
| [RanSource/Lib_Client/G-Logic/GLAutoSystem](inventory/RanSource/Lib_Client/G-Logic/GLAutoSystem/README.md) | 3 | Automated gameplay logic; cross-reference AutoSystemWindow UI and GLCharacter/GLChar. |
| [RanSource/Lib_Client/G-Logic/GLPassenger](inventory/RanSource/Lib_Client/G-Logic/GLPassenger/README.md) | 4 | Passenger/vehicle gameplay component; cross-reference GLVEHICLE and passenger UI. |
| [RanSource/Lib_Client/NpcTalk](inventory/RanSource/Lib_Client/NpcTalk/README.md) | 13 | NPC dialogue structures and behavior; connects to NPC action editor and client dialogue. |
| [RanSource/Lib_ClientUI](inventory/RanSource/Lib_ClientUI/README.md) | 5 | Client-facing interface library built on engine GUInterface. |
| [RanSource/Lib_ClientUI/Interface](inventory/RanSource/Lib_ClientUI/Interface/README.md) | 737 | HUD, lobby, windows, controls, gameplay panels, requests and feedback. |
| [RanSource/Lib_ClientUI/Interface/AutoSystemWindow](inventory/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/README.md) | 2 | Automatic gameplay settings windows. |
| [RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoFollowPage](inventory/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoFollowPage/README.md) | 4 | Subdirectory of RanSource/Lib_ClientUI/Interface/AutoSystemWindow; inspect inventory and links rather than assuming functionality. |
| [RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage](inventory/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/README.md) | 8 | Subdirectory of RanSource/Lib_ClientUI/Interface/AutoSystemWindow; inspect inventory and links rather than assuming functionality. |
| [RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage](inventory/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoSkillPage/README.md) | 10 | Subdirectory of RanSource/Lib_ClientUI/Interface/AutoSystemWindow; inspect inventory and links rather than assuming functionality. |
| [RanSource/Lib_ClientUI/Interface/CharacterWindow](inventory/RanSource/Lib_ClientUI/Interface/CharacterWindow/README.md) | 24 | Character window feature-specific source. |
| [RanSource/Lib_ClientUI/Interface/ItemRebuild](inventory/RanSource/Lib_ClientUI/Interface/ItemRebuild/README.md) | 4 | Item rebuild feature-specific controls. |
| [RanSource/Lib_Engine](inventory/RanSource/Lib_Engine/README.md) | 9 | Direct3D 9 rendering, resource handling, engine primitives, UI framework and utilities. |
| [RanSource/Lib_Engine/Common](inventory/RanSource/Lib_Engine/Common/README.md) | 68 | Shared engine types/constants and general infrastructure. |
| [RanSource/Lib_Engine/DxCommon](inventory/RanSource/Lib_Engine/DxCommon/README.md) | 112 | Camera, input, lighting, fog, shadow, environment, weather, render states, post-process, texture and collision managers. |
| [RanSource/Lib_Engine/DxCommon9](inventory/RanSource/Lib_Engine/DxCommon9/README.md) | 14 | DXUT utilities and Direct3D 9 support. |
| [RanSource/Lib_Engine/DxEffect](inventory/RanSource/Lib_Engine/DxEffect/README.md) | 144 | Effect definitions, resource loaders, instance managers and rendering; subdivided by effect type. |
| [RanSource/Lib_Engine/DxEffect/Char](inventory/RanSource/Lib_Engine/DxEffect/Char/README.md) | 65 | Character-linked visual effects. |
| [RanSource/Lib_Engine/DxEffect/EffAni](inventory/RanSource/Lib_Engine/DxEffect/EffAni/README.md) | 12 | Animated effect implementations. |
| [RanSource/Lib_Engine/DxEffect/EffKeep](inventory/RanSource/Lib_Engine/DxEffect/EffKeep/README.md) | 10 | Persistent effects. |
| [RanSource/Lib_Engine/DxEffect/EffProj](inventory/RanSource/Lib_Engine/DxEffect/EffProj/README.md) | 6 | Projected or projectile-related effects; inspect individual definitions for behavior. |
| [RanSource/Lib_Engine/DxEffect/Single](inventory/RanSource/Lib_Engine/DxEffect/Single/README.md) | 44 | Individual visual effect components. |
| [RanSource/Lib_Engine/DxFrame](inventory/RanSource/Lib_Engine/DxFrame/README.md) | 8 | Direct3D application framework, device lifecycle and DirectSound helper. |
| [RanSource/Lib_Engine/DxOctree](inventory/RanSource/Lib_Engine/DxOctree/README.md) | 29 | Spatial partitioning/world rendering components. |
| [RanSource/Lib_Engine/DxSound](inventory/RanSource/Lib_Engine/DxSound/README.md) | 18 | Audio subsystem. |
| [RanSource/Lib_Engine/G-Logic](inventory/RanSource/Lib_Engine/G-Logic/README.md) | 15 | Engine-level logic types and spatial structures. |
| [RanSource/Lib_Engine/GUInterface](inventory/RanSource/Lib_Engine/GUInterface/README.md) | 54 | UI control hierarchy, update/render/message queues, XML configuration, focus, input, base widgets. |
| [RanSource/Lib_Engine/Hash](inventory/RanSource/Lib_Engine/Hash/README.md) | 20 | Hashing utilities. |
| [RanSource/Lib_Engine/Meshs](inventory/RanSource/Lib_Engine/Meshs/README.md) | 103 | Static and skinned meshes, animation, bones, attachments, LOD, materials and resource serialization. |
| [RanSource/Lib_Engine/NaviMesh](inventory/RanSource/Lib_Engine/NaviMesh/README.md) | 15 | Navigation and movement mesh implementation. |
| [RanSource/Lib_Engine/TextTexture](inventory/RanSource/Lib_Engine/TextTexture/README.md) | 16 | Text-to-texture rendering. |
| [RanSource/Lib_Engine/Utils](inventory/RanSource/Lib_Engine/Utils/README.md) | 34 | General engine utility implementations. |
| [RanSource/Lib_Helper](inventory/RanSource/Lib_Helper/README.md) | 55 | Shared low-level utilities. |
| [RanSource/Lib_Network](inventory/RanSource/Lib_Network/README.md) | 171 | Client sockets, server roles, protocol buffers, session handling, ODBC, authentication integrations and DB access. |
| [RanSource/Lib_ZLib](inventory/RanSource/Lib_ZLib/README.md) | 36 | Bundled compression implementation. |
| [RanSource/ServerAgent](inventory/RanSource/ServerAgent/README.md) | 7 | Agent server executable shell; cross-field/player coordination implementation in Lib_Network and GLAgentServer. |
| [RanSource/ServerField](inventory/RanSource/ServerField/README.md) | 7 | Field server executable shell; map simulation and characters in Lib_Network and GLGaeaServer. |
| [RanSource/ServerLogin](inventory/RanSource/ServerLogin/README.md) | 10 | Login server executable shell; network implementation in Lib_Network. |
| [RanSource/ServerSession](inventory/RanSource/ServerSession/README.md) | 7 | Session server executable shell; session/database coordination in Lib_Network. |
| [RanSource/Tik](inventory/RanSource/Tik/README.md) | 0 | Bundled SDK headers, libraries and external dependencies; treat as vendor code until verified otherwise. |
| [RanSource/Tik/=Library](inventory/RanSource/Tik/~3DLibrary/README.md) | 27 | Additional bundled library directory. |
| [RanSource/Tik/DXInclude](inventory/RanSource/Tik/DXInclude/README.md) | 61 | DirectX SDK headers. |
| [RanSource/Tik/DXLib](inventory/RanSource/Tik/DXLib/README.md) | 24 | DirectX libraries. |
| [RanSource/Tik/HS](inventory/RanSource/Tik/HS/README.md) | 10 | HackShield integration resources. |
| [RanSource/Tik/Include](inventory/RanSource/Tik/Include/README.md) | 28 | Bundled dependency headers. |
| [RanSource/Tik/Include/ogg](inventory/RanSource/Tik/Include/ogg/README.md) | 2 | Vendor/SDK subtree; inspect extension inventory for headers and libraries. |
| [RanSource/Tik/Include/vorbis](inventory/RanSource/Tik/Include/vorbis/README.md) | 3 | Vendor/SDK subtree; inspect extension inventory for headers and libraries. |
| [RanSource/Tik/Library](inventory/RanSource/Tik/Library/README.md) | 30 | Bundled dependency libraries. |
| [RanSource/Tik/Lua](inventory/RanSource/Tik/Lua/README.md) | 1 | Lua headers/libraries. |
| [RanSource/Tik/Lua/include](inventory/RanSource/Tik/Lua/include/README.md) | 3 | Vendor/SDK subtree; inspect extension inventory for headers and libraries. |
| [RanSource/Tik/TbbLib](inventory/RanSource/Tik/TbbLib/README.md) | 0 | TBB headers/libraries. |
| [RanSource/Tik/TbbLib/include](inventory/RanSource/Tik/TbbLib/include/README.md) | 1 | Vendor/SDK subtree; inspect extension inventory for headers and libraries. |
| [RanSource/Tik/TbbLib/include/tbb](inventory/RanSource/Tik/TbbLib/include/tbb/README.md) | 29 | Vendor/SDK subtree; inspect extension inventory for headers and libraries. |
| [RanSource/Tik/TbbLib/include/tbb/machine](inventory/RanSource/Tik/TbbLib/include/tbb/machine/README.md) | 9 | Vendor/SDK subtree; inspect extension inventory for headers and libraries. |
| [RanSource/Tik/TbbLib/lib](inventory/RanSource/Tik/TbbLib/lib/README.md) | 4 | Vendor/SDK subtree; inspect extension inventory for headers and libraries. |
| [RanSource/res](inventory/RanSource/res/README.md) | 3 | Windows resource files for the containing project (icons, bitmaps, RC resources). |

## RanClient

| Directory | Direct files | Purpose |
|---|---:|---|
| [RanClient](inventory/RanClient/README.md) | 0 | Runtime distribution, configuration and database materials; binary files may be Git LFS pointers. |
| [RanClient/CFG](inventory/RanClient/CFG/README.md) | 4 | Server/configuration deployment inputs; do not publish credential values. |
| [RanClient/Database](inventory/RanClient/Database/README.md) | 4 | Database setup/backup/SQL materials; inspect locally and protect account data. |
| [RanClient/Database/Other](inventory/RanClient/Database/Other/README.md) | 19 | Additional database materials; contents listed without exposing records. |
| [RanClient/RAN EP7](inventory/RanClient/RAN~20EP7/README.md) | 25 | Packaged game runtime and game content root. |
| [RanClient/RAN EP7/Hackshield](inventory/RanClient/RAN~20EP7/Hackshield/README.md) | 24 | Bundled HackShield runtime. |
| [RanClient/RAN EP7/Hackshield/asc](inventory/RanClient/RAN~20EP7/Hackshield/asc/README.md) | 22 | Subdirectory of RanClient/RAN EP7/Hackshield; inspect inventory and links rather than assuming functionality. |
| [RanClient/RAN EP7/data](inventory/RanClient/RAN~20EP7/data/README.md) | 0 | Serialized game, graphics, editor and interface resources. |
| [RanClient/RAN EP7/data/animation](inventory/RanClient/RAN~20EP7/data/animation/README.md) | 12963 | Animation resources; Meshs animation managers. |
| [RanClient/RAN EP7/data/editor](inventory/RanClient/RAN~20EP7/data/editor/README.md) | 8 | Editor resource data. |
| [RanClient/RAN EP7/data/effect](inventory/RanClient/RAN~20EP7/data/effect/README.md) | 3247 | Visual effect resources; DxEffect loaders. |
| [RanClient/RAN EP7/data/effect/char](inventory/RanClient/RAN~20EP7/data/effect/char/README.md) | 203 | Character effect definitions. |
| [RanClient/RAN EP7/data/glogic](inventory/RanClient/RAN~20EP7/data/glogic/README.md) | 302 | Game data tables and serialized gameplay definitions; Lib_Client/G-Logic. |
| [RanClient/RAN EP7/data/glogic/level](inventory/RanClient/RAN~20EP7/data/glogic/level/README.md) | 210 | Level-specific logic data; GLLevelFile. |
| [RanClient/RAN EP7/data/glogic/npctalk](inventory/RanClient/RAN~20EP7/data/glogic/npctalk/README.md) | 314 | NPC dialogue data. |
| [RanClient/RAN EP7/data/glogic/quest](inventory/RanClient/RAN~20EP7/data/glogic/quest/README.md) | 883 | Quest definitions. |
| [RanClient/RAN EP7/data/glogicserver](inventory/RanClient/RAN~20EP7/data/glogicserver/README.md) | 622 | Server-side gameplay configuration/records; verify which loader selects each file. |
| [RanClient/RAN EP7/data/gui](inventory/RanClient/RAN~20EP7/data/gui/README.md) | 42 | UI layout/configuration resources; GUInterface and Lib_ClientUI. |
| [RanClient/RAN EP7/data/help](inventory/RanClient/RAN~20EP7/data/help/README.md) | 6 | Help content. |
| [RanClient/RAN EP7/data/map](inventory/RanClient/RAN~20EP7/data/map/README.md) | 281 | World/map content; GLLevelFile, octree, navigation. |
| [RanClient/RAN EP7/data/object](inventory/RanClient/RAN~20EP7/data/object/README.md) | 718 | World/object assets; mesh and environment loaders. |
| [RanClient/RAN EP7/data/piece](inventory/RanClient/RAN~20EP7/data/piece/README.md) | 604 | Equipment/skin piece assets. |
| [RanClient/RAN EP7/data/skeleton](inventory/RanClient/RAN~20EP7/data/skeleton/README.md) | 742 | Skeletal/animation resources. |
| [RanClient/RAN EP7/data/skin](inventory/RanClient/RAN~20EP7/data/skin/README.md) | 2686 | Character skin definitions. |
| [RanClient/RAN EP7/data/skinobject](inventory/RanClient/RAN~20EP7/data/skinobject/README.md) | 14654 | Skinned object resources. |
| [RanClient/RAN EP7/data/textures](inventory/RanClient/RAN~20EP7/data/textures/README.md) | 0 | Data-local textures; distinguish from runtime top-level textures. |
| [RanClient/RAN EP7/data/textures/gui](inventory/RanClient/RAN~20EP7/data/textures/gui/README.md) | 2 | Texture art category: gui. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/sounds](inventory/RanClient/RAN~20EP7/sounds/README.md) | 0 | Audio content; engine DxSound. |
| [RanClient/RAN EP7/sounds/bgm](inventory/RanClient/RAN~20EP7/sounds/bgm/README.md) | 30 | Background music. |
| [RanClient/RAN EP7/sounds/sfx](inventory/RanClient/RAN~20EP7/sounds/sfx/README.md) | 838 | Sound effects. |
| [RanClient/RAN EP7/textures](inventory/RanClient/RAN~20EP7/textures/README.md) | 5 | Runtime textures grouped by art category; TextureManager, mesh/material, effects and UI consumers. |
| [RanClient/RAN EP7/textures/Costume](inventory/RanClient/RAN~20EP7/textures/Costume/README.md) | 0 | Texture art category: Costume. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/Costume/Money Heist](inventory/RanClient/RAN~20EP7/textures/Costume/Money~20Heist/README.md) | 7 | Texture art category: Money Heist. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/bike](inventory/RanClient/RAN~20EP7/textures/bike/README.md) | 509 | Texture art category: bike. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/blackcatyb](inventory/RanClient/RAN~20EP7/textures/blackcatyb/README.md) | 0 | Texture art category: blackcatyb. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/blackcatyb/Costume](inventory/RanClient/RAN~20EP7/textures/blackcatyb/Costume/README.md) | 0 | Texture art category: Costume. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/blackcatyb/Costume/Ashe](inventory/RanClient/RAN~20EP7/textures/blackcatyb/Costume/Ashe/README.md) | 1 | Texture art category: Ashe. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/blackcatyb/Costume/Money Heist](inventory/RanClient/RAN~20EP7/textures/blackcatyb/Costume/Money~20Heist/README.md) | 7 | Texture art category: Money Heist. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/bulletin](inventory/RanClient/RAN~20EP7/textures/bulletin/README.md) | 4 | Texture art category: bulletin. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/char](inventory/RanClient/RAN~20EP7/textures/char/README.md) | 5452 | Texture art category: char. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/club](inventory/RanClient/RAN~20EP7/textures/club/README.md) | 4 | Texture art category: club. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/costum](inventory/RanClient/RAN~20EP7/textures/costum/README.md) | 207 | Texture art category: costum. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/effect](inventory/RanClient/RAN~20EP7/textures/effect/README.md) | 724 | Texture art category: effect. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/effect/skill](inventory/RanClient/RAN~20EP7/textures/effect/skill/README.md) | 153 | Texture art category: skill. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/effect/skill/magic](inventory/RanClient/RAN~20EP7/textures/effect/skill/magic/README.md) | 17 | Texture art category: magic. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/gui](inventory/RanClient/RAN~20EP7/textures/gui/README.md) | 493 | Texture art category: gui. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/gui/mini](inventory/RanClient/RAN~20EP7/textures/gui/mini/README.md) | 465 | Texture art category: mini. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/item](inventory/RanClient/RAN~20EP7/textures/item/README.md) | 1302 | Texture art category: item. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/lobby](inventory/RanClient/RAN~20EP7/textures/lobby/README.md) | 68 | Texture art category: lobby. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/log_in](inventory/RanClient/RAN~20EP7/textures/log_in/README.md) | 39 | Texture art category: log_in. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/madara](inventory/RanClient/RAN~20EP7/textures/madara/README.md) | 15 | Texture art category: madara. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/map](inventory/RanClient/RAN~20EP7/textures/map/README.md) | 4967 | Texture art category: map. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/map/ldg](inventory/RanClient/RAN~20EP7/textures/map/ldg/README.md) | 120 | Texture art category: ldg. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/minimap](inventory/RanClient/RAN~20EP7/textures/minimap/README.md) | 459 | Texture art category: minimap. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/mob](inventory/RanClient/RAN~20EP7/textures/mob/README.md) | 1340 | Texture art category: mob. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/shadow](inventory/RanClient/RAN~20EP7/textures/shadow/README.md) | 137 | Texture art category: shadow. Exact consumers depend on serialized resource references. |
| [RanClient/RAN EP7/textures/worldbattle](inventory/RanClient/RAN~20EP7/textures/worldbattle/README.md) | 2 | Texture art category: worldbattle. Exact consumers depend on serialized resource references. |

## Coverage totals

- RanSource: 3,401 tracked files in 101 directories (including root).
- RanClient: 55,950 tracked files in 57 directories (including root).
