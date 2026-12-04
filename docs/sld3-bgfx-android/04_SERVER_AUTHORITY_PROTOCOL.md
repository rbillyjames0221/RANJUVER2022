# Four original servers kept; authoritative mobile client, protocol, security
## Requirement: retain legacy service roles
Do not replace these services merely because the client uses SDL3 or bgfx. The actual C++ projects exist at `RanSource/ServerLogin`, `ServerAgent`, `ServerField`, `ServerSession`. Their implementations call into `Lib_Network/s_C*Server*`, shared `Lib_Client/G-Logic` and ODBC `s_COdbc*` / `s_CDbAction*`. Keep service configuration under `RanClient/CFG` and databases under `RanClient/Database` **off the mobile device**.

~~~text
Android/iOS client (untrusted)
  → optional TLS+IPv6 edge / translation gateway (do not assume direct wire TLS)
  → original ServerLogin: version, auth, credentials and login responses
  → original ServerAgent: channel/character and session transition
  → original ServerField: world simulation, actors/combat/economy/quests/inventory
                            ↔ original ServerSession: session/connection/DB coordination
                                        ↔ SQL Server via original ODBC/DbAction
~~~
Arrows are *logical* stage responsibilities. **Exact socket edges, stage-redirect packet fields and socket count must come from source/captures**, not inferred from the diagram. `Lib_Client/DxGlobalStage.cpp` connects configured login endpoint and requests version/server information, then stage-specific dispatch in `DxLobyStage` and `DxGameStage`. Field update `Lib_Network/s_CFieldServerThread.cpp:186–347` drains receive, steps world and sends queued messages; server `GLGaeaServer` and `GLChar` are primary authority logic.

## Mobile client transport and protocol plan
- Build protocol specification **from original headers, opcode enums and byte fixtures**, not by guessing: `Lib_Network/s_NetClient*`, `RcvMsgBuffer*`, `SendMsgBuffer*`, `s_CLoginServerMsg*`, `s_CAgentServerMsg*`, `s_CFieldServerMsg*`, `s_CSessionServerMsg*`, `Lib_Client/G-Logic/GL*Msg*.h` and `NETCOMMENTS.h`. Map packet ID, stage, direction, size, alignment, endianness, strings, compression, encryption, sequence, permissions, errors, state transitions. Test 32-bit Windows serialization assumptions vs 64-bit ARM.
- Phase A: portable `PacketReader/Writer` with bounded explicit fields; gold byte fixtures, fuzz tests, size caps and decompression ratio/time limits. Preserve original framing/crypto when required and legally redistributable. Build event-loop transport using SDL3 or a dedicated reviewed network library, TLS only for a correctly designed gateway/server endpoint.
- Phase B: original-wire client connects to isolated disposable Windows servers; authentication + version handshake + character selection + world join + walk. A legacy TLS handshake **cannot** simply be sent to a plaintext game port. Validate private server configuration, never commit addresses/passwords.
- Phase C: optional gateway for TLS 1.3, NAT64/IPv6, OAuth account/session exchange, rate limiting, reconnection tickets and modernization while preserving all four back-end roles. Gateway is **not** a new authoritative game simulation; bind every connection to authenticated server-side session ID and apply input validation.
- Phase D: optional new negotiated client protocol after legacy parity; feature flags and safe rollbacks for coexistence with Windows client.
- Timeout/adaptation: heartbeat independent of render FPS; on background suspend stop sending actions, mark client detached, server-side disconnect/save/session reclaim; reconnect through documented state with login or ephemeral server-approved resume token. Never trust an old local cache as authoritative after reconnect.

## Authority matrix / mutation review
| System / server contract | User device allowed | Server must calculate/validate and persist |
|---|---|---|
| login, registration, password/PIN, version | credentials or token request via secure channel | authentication, lockout, session handoff, attempts, secondary secrets |
| movement, run/jump, camera, target selection | movement intent + local non-authoritative interpolation | map constraints, allowed speed, collision, teleport, field changes, PvP zones |
| attack, skill, spells, projectiles | skill intent/target, visual prediction | cooldown, MP/SP, range, hit, damage, status, death, drops, skill learn |
| attribute/class, level/EXP, job/skills | selection requests | stat formula, class restrictions, XP awards, level-up, anti-overflow |
| inventory, equip, warehouse/locker | UI drag intent and previews | ID, ownership, slots, stack counts, weight, equip rules, duplication guard |
| money, EP/RP/game currency, trades, market/shop | requests; server snapshot display | balances, price, exchange, fees, taxes, idempotent commits |
| item generation, upgrade/mix, quest rewards | choices only | RNG, rates, costs, rewards, quest state and progression |
| NPC interactions, shop, taxi, spawn/kill | choice and dialogue UI | distance/permissions/fees/spawn/teleport/quest flags |
| PvP Tyranny/SchoolWars/CTF etc | join/spectate/move intents | team assignment, scoring, timer, rank, rewards |
| pets, summons, vehicles and passenger | summon/mount/control intents | ownership, stats, buffs, seats, movement, resource costs |
| party/friend/club/guild and messaging | validated interaction text | membership, invite, permissions, chat rate limit, logs/moderation |
| event, attendance, auto, booster | action and status UI | schedules, cooldowns, grants, rates and payment checks |
| GM/admin, live config | **no direct native GM socket/SQL** | dedicated RBAC management API, audit, authorization and approvals |

**Do not assume every behavior is currently server-validated:** audit every `GLCharacter` or `CInnerInterface` request against field/agent/session handlers, authoritative `GLChar/GLGaeaServer` effects and database actions. Where original client can decide grant or reward, add a server-side invariant and version-gated fix before using the new mobile client. Never "move" security by hiding UI controls.

## Complete packet registry fields
`packet_family, opcode, enum_source, struct_source, compiler_define, stage, direction, original_sender, receiving_handler_file:line, field_types/packing/endian, max_bytes, compression/encryption, request_validation, ack/error, retry/idempotency, rate_limits, disconnect_behavior, fixture_sha256, mobile_decoder_test, server_state_before/after, evidence_level`. Registry required families:
(1) bootstrap/version/patch; (2) login/account/secondary password; (3) channel/server/world list; (4) character create/select/delete; (5) map join/transfer/portals; (6) movement/rotation/stamina; (7) attack/skill/buff/HP/MP/SP/death; (8) item/equipment/storage/upgrade/mix; (9) currency/shops/trade/market; (10) quest/NPC/exp/drops; (11) party/friends/club/guild/ranking/chat/notes; (12) pets/summons/vehicles/taxi; (13) PvP modes; (14) events/booster/auto; (15) error/disconnect/heartbeat/saving; (16) admin/debug/security. Every enum case and handler in source must get a row.

## Server safety and deployment
Retain original SQL Server + ODBC; add transactional validation/locking for inventory/currency, use unique idempotency tokens where possible; never reopen DB to public mobile sockets. Health and traces per Login/Agent/Field/Session and gateway with correlated IDs; avoid logging credentials, game secrets and player-identifying details in public artifacts. Private network connectivity; firewall service ports and least privilege. Load test connections against actual server tick and queues; do not infer capacities from client fps.

## Reconnect acceptance
Force-kill app, Airplane mode, NAT64/IPv6-only Wi‑Fi, Wi‑Fi↔cellular, duplicate login, agent handoff, map switch, background > session timeout, server field restart, packet fragmentation, malformed frame and DB failover. Pass = no unauthorized state mutations, no duplicate inventory/trades, one coherent session ownership and correct UI resync.

See [NETWORK_DATABASE](../codebase/NETWORK_DATABASE.md), [original protocol audit](../godotport/08_NETWORK_PROTOCOL_AND_SECURITY.md), [gameplay math](../codebase/GAMEPLAY_CALCULATIONS.md).
