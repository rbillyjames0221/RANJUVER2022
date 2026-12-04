# Target client–server–content architecture

~~~text
             EXISTING UNMODIFIED AUTHORITY (Windows)
  +------------+ +------------+ +------------+ +------------+
  |ServerLogin | |ServerAgent | |ServerField | |ServerSession|
  +------+-----+ +------+-----+ +------+-----+ +------+-----+
         \               existing Lib_Network + GLGaeaServer/GLChar
          +---------------------+------------------------+
                                |
                      SQL Server + ODBC
                      RanUser/RanGame1/
                      RanShop/RanLog
                                |
                    Legacy protocol compatibility
                        (inspect wire first)
                                |
                +---------------+----------------+
                | RanPort/Protocol native client |
                | framing/codec/auth/game states |
                +---------------+----------------+
                                |
                         Godot 4.x Client
                 /--------------+---------------\
             Godot UI     Game World & Entity     Audio/VFX
                           |
                       Asset Catalog
                           |
             versioned signed converted bundle
                           ^
                    RAN Studio + pipeline
             Legacy files -> typed IR -> GLB/Data
                    |                  |
                Godot editor       Studio web/API
~~~

## Architecture decisions

1. **Use the original authoritative servers and SQL Server.** Godot should not directly call stored procedures, calculate item grants or run GLChar mutation rules.
2. **Build the Godot client as a separate application.** Don't embed the legacy D3D9 render loop. Render, input, audio and UI become Godot responsibilities.
3. **Preserve legacy packet semantics initially.** Compatibility adapter on client; consider a gateway later only after tracing actual transport and security. A gateway cannot be presumed to translate undocumented authentication/encryption.
4. **Use typed client state objects** for replicated characters, equipment, maps, chat, quests, combat and inventory. Transform server-confirmed state into UI/scene changes; prediction never grants items/XP/currency.
5. **Keep data IR independent of engine.** Asset converter tool outputs versioned IR and GLB; Godot only consumes verified runtime bundles. Studio edits IR/source-controlled records, never raw unvalidated GLB as the sole truth.
6. **Pin and build every platform separately.** Native GDExtension is not automatically portable just because the C++ compiles on Windows.

## Godot layer responsibilities

- **Application:** splash/patch validation, login, server selection, character selection/creation, connection state, reconnect, world.
- **Network:** non-blocking socket/task queue, original byte codec, packet version, serializer/deserializer, per-stage handlers, time sync, reliable game state transitions.
- **World:** world chunk manager, terrain, object LOD, collision/nav, NPC/monster entities, map gates, minimap, camera/fog/sky/weather.
- **Actors:** Skeleton3D, AnimationTree, item attachments, pets, summons, vehicles, particles; rendering interpolates server snapshots.
- **Game state:** readonly resource registries (items, skills, NPCs, quest IDs); server events update character/party/guild/social/market.
- **UI:** platform-responsive controls, localization, input rebinding, accessibility and user configuration.
- **Content:** manifest/pack integrity check, dependency loading and memory budget, platform-specific art, cache and rollback.

## C++ boundary options

**Option A (preferred):** GDScript/typed Godot scenes + godot-cpp GDExtension for verified high-performance decoder/protocol portions. Pin Godot/godot-cpp versions. Ship per-target native libraries (Windows, Linux, macOS, Android ARM64, iOS ARM64). Keep heavy original binary conversion **offline** rather than embedding original decoders in mobile client.

**Option B:** use a pure portable C library for codec and shared types, called by GDExtension thin glue. This reduces engine coupling and enables independent protocol/decoder fuzzing.

**Option C:** native in-engine Godot C++ module if GDExtension API requires unavailable internals; carries custom engine build/release cost. Approve only with a demonstrated blocker.

## Engine-level decisions still require tests

- Mobile renderer: test Forward+/Mobile/Compatibility options as supported by the **pinned** Godot build and real target GPUs; don't assume one path works on every phone.
- Platform storage: use Godot writable user directory, not Windows app working directory. Read-only packaged assets and dynamic approved bundles are distinct.
- Async assets: GPU operations on appropriate threads, immutable network snapshots, no Godot Object API calls from arbitrary codec worker threads.
- Audio: use AudioStreamPlayers and buses; confirm legacy sound event mapping and pause/loop semantics.
- Networking security: actual original codec and auth; no password logging, no public SQL access, private rate-limited GM backend.

## Suggested new tree (plan only)

~~~text
RanPort/Core       types, ID catalog, deterministic math tests
RanPort/Protocol   frame/codec, packet definitions, client dispatcher, fixtures
RanPort/Converters .x/.lev/.wld/.egp/.cfg/etc → IR → GLB/Godot
RanGodot           scenes, scripts, UI, addons, native, shaders, profiles
RanStudio/api      auth, RBAC, catalog, history, validation, publish, admin proxies
RanStudio/web      editor and live previews, maps, forms, content explorer, audit
RanStudio/desktop  Godot EditorPlugin + native preview bridges
RanStudio/workers  conversion jobs, previews, thumbnails, validation
RanTests           original fixtures, packet vectors, map and animation parity
~~~

**Exit condition:** working original Windows server + one playable Windows Godot client + one Android client using the same validated protocol; server ownership remains unchanged. Subsequent iOS/macOS/Linux build gates are independent.

Exact source entry points: [ARCHITECTURE](../codebase/ARCHITECTURE.md), [NETWORK_DATABASE](../codebase/NETWORK_DATABASE.md), [RENDERING](../codebase/RENDERING.md).
