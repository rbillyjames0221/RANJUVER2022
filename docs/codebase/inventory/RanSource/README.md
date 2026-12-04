# RanSource

- Snapshot: `e1ba48e55d97cf692338888fc7eaf463ac257d2e`
- Purpose: Windows C++ game, server and authoring source; Visual Studio solution RanOnline.sln.
- Direct tracked files: 1; direct subdirectories: 33.
- Extensions: `.sln`: 1.

## Child directories

- [BugTrap](BugTrap/README.md) — Crash handling integration.
- [CryptionRCC](CryptionRCC/README.md) — Resource cryptography utility/project; do not infer its exact format from name alone.
- [EditGenItem](EditGenItem/README.md) — Generated item/drop data authoring.
- [EditorActivity](EditorActivity/README.md) — Activity record editor.
- [EditorItem](EditorItem/README.md) — Item data editor; GLItem/GLItemMan and inventory.
- [EditorItemMix](EditorItemMix/README.md) — Item combination recipe authoring; GLItemMix/GLItemMixMan.
- [EditorLevel](EditorLevel/README.md) — World/level authoring; GLLevelFile, map and engine world resources.
- [EditorMapsList](EditorMapsList/README.md) — Map list authoring; GLMapList/GLMapNode.
- [EditorMobNpc](EditorMobNpc/README.md) — Monster/NPC data authoring; GLCrowData and runtime GLCrow.
- [EditorNpcAction](EditorNpcAction/README.md) — NPC action/dialogue authoring.
- [EditorQuest](EditorQuest/README.md) — Quest data authoring; GLQuest, GLQuestMan, GLQuestStep.
- [EditorSkill](EditorSkill/README.md) — Skill record authoring; GLSkill, GLSkillBasic, GLSkillApply.
- [EditorSkinChar](EditorSkinChar/README.md) — Character skin editor; Meshs/DxSkinChar.
- [EditorSkinPiece](EditorSkinPiece/README.md) — Skin piece editor; Meshs/DxSkinPieceContainer.
- [EditorTaxi](EditorTaxi/README.md) — Taxi/station authoring; GLTaxiData and GLTaxiStation.
- [EditorText](EditorText/README.md) — Text/localization authoring; GLStringTable and text loaders.
- [FileCrypt](FileCrypt/README.md) — File encryption utility/project.
- [GMTool](GMTool/README.md) — Administrative tool and related logic/resources.
- [GameClient](GameClient/README.md) — Windows/MFC game entry point, window, D3D application integration and device/frame lifecycle.
- [GameEmulator](GameEmulator/README.md) — Game emulator application; inspect its project and stage initialization before using as a test harness.
- [GameViewer](GameViewer/README.md) — Asset/viewer application; preview support and editor-related projects.
- [Lib_Client](Lib_Client/README.md) — Shared gameplay, stages, loading, DB action bridges and network message integration; used beyond the client.
- [Lib_ClientUI](Lib_ClientUI/README.md) — Client-facing interface library built on engine GUInterface.
- [Lib_Engine](Lib_Engine/README.md) — Direct3D 9 rendering, resource handling, engine primitives, UI framework and utilities.
- [Lib_Helper](Lib_Helper/README.md) — Shared low-level utilities.
- [Lib_Network](Lib_Network/README.md) — Client sockets, server roles, protocol buffers, session handling, ODBC, authentication integrations and DB access.
- [Lib_ZLib](Lib_ZLib/README.md) — Bundled compression implementation.
- [ServerAgent](ServerAgent/README.md) — Agent server executable shell; cross-field/player coordination implementation in Lib_Network and GLAgentServer.
- [ServerField](ServerField/README.md) — Field server executable shell; map simulation and characters in Lib_Network and GLGaeaServer.
- [ServerLogin](ServerLogin/README.md) — Login server executable shell; network implementation in Lib_Network.
- [ServerSession](ServerSession/README.md) — Session server executable shell; session/database coordination in Lib_Network.
- [Tik](Tik/README.md) — Bundled SDK headers, libraries and external dependencies; treat as vendor code until verified otherwise.
- [res](res/README.md) — Windows resource files for the containing project (icons, bitmaps, RC resources).

## Direct files

| File | Blob bytes |
|---|---:|
| RanOnline.sln | 20151 |
