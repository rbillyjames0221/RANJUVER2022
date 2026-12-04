# Architecture and execution

## Repository and build topology

`RanSource/RanOnline.sln` identifies Visual Studio solution format 12.00 and Visual Studio 17.10. The solution groups Client, Lib, Tools, Servers. GameClient, GameEmulator and GameViewer are distinct applications. The four server applications are ServerLogin, ServerAgent, ServerField, ServerSession. The libraries are Lib_Engine, Lib_Helper, Lib_Network, Lib_Client, Lib_ClientUI, Lib_ZLib and BugTrap. The shared Lib_Client name is misleading: it contains server gameplay too.

```mermaid
flowchart TD
  GC[GameClient] --> GS[DxGlobalStage]
  GS --> LS[DxLobyStage]
  GS --> G[DxGameStage]
  GS --> NC[NetClient / Lib_Network]
  G --> GA[GLGaeaClient]
  G --> UI[CInnerInterface]
  GA --> CH[GLCharacter]
  GA --> LM[GLLandManClient]
  GA --> PET[GLPetClient / GLSummonClient]
  LM --> ENG[Lib_Engine]
  UI --> GU[GUInterface]
  NC --> LOGIN[ServerLogin]
  NC --> AGENT[ServerAgent]
  NC --> FIELD[ServerField]
  AGENT --> SESSION[ServerSession]
  FIELD --> SERVER[GLGaeaServer / GLChar]
  SERVER --> DATA[Shared game definitions]
  FIELD --> DB[ODBC / database action layer]
  DATA --> ASSETS[RanClient/RAN EP7/data]
```

Arrows summarize subsystem associations, not all resolved socket routes or direct calls. Exact project edges are in generated build and source reference.

## Client control flow (verified)

1. [GameClientWndD3d.cpp:809–890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L809-L890): initialize viewport, response manager, default directional light, global stage, device objects, dynamic octree loading and cursor. Restore response/stage resources, glow/postprocess.
2. [GameClientWndD3d.cpp:891–927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L891-L927): per-frame global stage, response manager, viewport; Alt+Return toggles fullscreen.
3. [DxGlobalStage.cpp:675–760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.cpp#L675-L760): optional emulation message update, process network message queue, change stage, login connect/version/server-info requests, active-stage update; render delegates to active stage.
4. [DxGameStage.cpp:327–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L327-L400): optional in-game UI update, GLGaeaClient update, three competition mode updates, camera follows character position plus 10 units in Y, projectile effect update.
5. [GLGaeaClient.cpp:1865–1931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.cpp#L1865-L1931): active land update, local player, pet, summons, battle timers, server clock approximation and PK history expiry.
6. Rendering path: see [RENDERING.md](RENDERING.md). Inactive-stage handling and device invalidation are important when adding screens.

## Server control flow (verified)

- `Lib_Network/s_CFieldServerThread.cpp:186–347`, CFieldServer::Update: either waits on an update quit event based on the elapsed wait period or gates updates using DXUtil_Timer; resets client sleep IDs, drains receive queue, calls DxFieldInstance::FrameMove, then SendClientFinal; heartbeat, debug timing and reservation-stop processing follow.
- `Lib_Client/G-Logic/GLGaeaServer.cpp:1921–1957`: when updates are enabled, clears reserved player removals, updates land managers and instance maps, handles deferred messages, pet/summon removal, guild and guidance field processing, then clears reserved player removals again.
- `GLChar.cpp:3952+`: authoritative character-frame rules include event/region calculations, death timer, vehicle, age, skill timers, continuous damage and other per-character updates.

## Boundaries for changes

Rendering belongs to Lib_Engine and stage code; gameplay rule changes often affect shared GLCHARLOGIC and field GLChar, client GLCharacter, messages, GUI and data. Do not implement a client-only grant of items, money, XP or competitive score. Add a data-format version only after reviewing every corresponding loader/writer and editor. Rebuild all dependent projects after changing serialized structs, packet IDs or shared headers.
