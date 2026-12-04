# Legacy wire-protocol compatibility, connectivity and security

## Actual owners

| Legacy component | Entry points under RanSource/ | What must be captured |
|---|---|---|
| Client sockets / queue | Lib_Network/s_NetClient.*, s_NetClientMsg*, RcvMsgBuffer*, SendMsgBuffer* | framing, length, type, order, codec, reconnect |
| Initial connection and login | Lib_Client/DxGlobalStage.cpp:689,703–721,859+ | configured address/port, version/server-info, dispatcher |
| Lobby | Lib_Client/DxLobyStage.cpp:761+ | server list, character create/select/delete, channel |
| Gameplay dispatch | Lib_Client/DxGameStage.cpp:494+, G-Logic/GLGaeaClient.cpp:2023+ | field join, movement, spells, combat, UI feedback |
| Login server | Lib_Network/s_CLoginServer*, s_CClientLogin*, s_CLoginServerMsg*, s_COdbcUser* | authentication transitions and failure handling |
| Agent server | Lib_Network/s_CAgentServer*, s_CClientAgent*, s_CAgentServerMsg* | character/session coordination |
| Field server | Lib_Network/s_CFieldServer*, s_CClientField*, s_CFieldServerMsg* | authoritative entity simulation and events |
| Session | Lib_Network/s_CSessionServer*, s_CClientSession*, s_CSessionServerMsg* | heartbeat/session/DB |
| Packet definitions | Lib_Client/G-Logic/GLContrl*Msg*.h, GL*Msg/Define headers, Lib_Network/NETCOMMENTS.h, s_NetGlobal.h | IDs, packed sizes, flags, enums, versions |
| Database effects | Lib_Network/s_COdbc*, s_CDbAction*, Lib_Client/DbActionLogic* | writes, transaction boundaries, recovery |

**Do not invent default ports, ciphers, opcode numbers, packet packing or authentication details.** Server config paths are RanClient/CFG/[1].ServerSession.cfg, [2].ServerField.cfg, [3].ServerAgent.cfg, [4].ServerLogin.cfg. Values must be inspected privately on disposable configurations.

## Protocol discovery checklist

For each packet family: source header/enum; opcode and stage; fixed/variable size; little/big-endian; alignment/packing x86/x64; string encoding and NUL padding; checksum, compressor, crypto state/key handshake; array limits; sequence/time fields; sender/receiver; server permission check; ACK/ERROR; retransmission/disconnect behavior; source and target implementation file + line; byte fixture hashes; integration case.

Families that require individual tables and captures (not just one generic protocol parser):
- bootstrap/version; login/registration/security/secondary password; server/channel list; session resume/logout.
- character list/create/delete/select; map join/change/transfer; world/time/nearby entity subscriptions.
- actor move, position, facing, attack, skill select/use/target, projectiles, combat result, HP/MP/SP, buffs and death/revive.
- inventory, equipment, storage, item use/upgrade/mix, currency, shops, trades, private market and item shop.
- quests, NPC dialogue/actions, drops, level/experience, active events, attendance and auto systems.
- party, friends, guild/club, alliance, social/chat/notes, rankings and PvP competition (Tyranny, SchoolWars, CTF).
- pets, summons, vehicles, taxi/bus and booster/passenger.
- admin/GM, logging, heartbeat, anticheat/state validation and error codes.

The numerous GLContrl activity, club, crow, friend, inventory, passenger, pet, PC, quest, schoolwars, skill, summon, trade, tyranny, CTF and server message headers are the places to anchor a concrete opcode registry. **The generated symbol index is not a protocol specification.**

## New client strategy

**Stage 1:** exact-compatible native TCP client (if wire capture proves TCP) and legacy codec without server changes. Connect to locally isolated Windows services. Make nonblocking receive/send queues and validated frame length caps, controlled decompression budgets, parser fuzzing, and a client stage finite-state machine.

**Stage 2:** optional negotiated protocol gateway if required for mobile transport, TLS fronting, modern authentication or IPv6/load balancing. Gateway never has direct SQL authority; maintain strict user/session binding and authenticated server links. Plain TLS or WebSocket must not be sent to legacy ports unless explicitly supported; establish whether the legacy handshake can be safely terminated and forwarded.

**Stage 3:** optional protocol v2 after P1/P2 parity; version negotiation and rollback behind feature flags. Do not break old client/server coexistence without explicit decision.

## State synchronization and calculations

- Client keeps authoritative snapshots at server tick boundaries, interpolates visuals within bounded delay. Distinguish network interpolation from actor/skill animation event timing.
- Prediction is only cosmetic or backed by reconciliation rules. Attack damage, drops, item upgrades, money, XP and quest completion are final only upon server confirmation.
- Audit server tick: Lib_Network/s_CFieldServerThread.cpp:186–347 drains receive queue, invokes field simulation and sends final packets; GLGaeaServer::FrameMove and GLChar timers are original time authority. Do not rewrite to depend on phone frame rate.
- Movement positions require the same coordinate conversion applied in map renderer and hit boxes; define quantization/overflow tolerance against wire fields.

## Security, privacy, administrative isolation

Legacy DLLs include crypt/auth/protection integrations and historical third-party binaries. Inventory crypt entry points and their licensing; do not distribute confidential keys or claim safety from obfuscation. Audit the login flow, account password handling, transport encryption, malformed packets, replay, token binding, session fixation, rate limits and timeouts. Treat historic scripts/cfg/backups as potentially sensitive. Use a server-side allowlist to expose admin actions via a dedicated RBAC API, never relay raw GM commands from an untrusted browser or player.

## Evidence plan

Create request-response fixture corpus with redacted disposable accounts: cold login, errors, version mismatch, character select, map entry, walk, skill, NPC, inventory, trade, reconnect, forced disconnect, server restart. For each case: original client/server capture and state trace; Godot client trace; byte equality where required; semantic assertions; server state and DB before/after; port/platform result.

No claim that these fixtures or server tests have been executed. References: [NETWORK_DATABASE](../codebase/NETWORK_DATABASE.md), [ARCHITECTURE](../codebase/ARCHITECTURE.md), [GAMEPLAY_SYSTEMS](../codebase/GAMEPLAY_SYSTEMS.md).
