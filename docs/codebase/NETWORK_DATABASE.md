# Networking, server roles and persistence

## Source boundaries

| Role | Entry project | Important implementation families |
|---|---|---|
| Client | GameClient | Lib_Network/s_NetClient*, DxGlobalStage, DxLobyStage, DxGameStage |
| Login | ServerLogin | s_CLoginServer*, s_CClientLogin*, s_COdbcUser*, s_CDbActionUser* |
| Agent | ServerAgent | s_CAgentServer*, s_CClientAgent*, GLAgentServer*, GLCharAG* |
| Field | ServerField | s_CFieldServer*, s_CClientField*, DxServerInstance, GLGaeaServer*, GLChar |
| Session | ServerSession | s_CSessionServer*, s_CClientSession*, DB action and connection management |
| Shared | Lib_Network | s_CServer, s_CNetUser, s_CClientManager, RcvMsgBuffer, SendMsgBuffer, s_COverlapped, s_CMemPooler, s_CLock, s_NetGlobal |
| Persistence | Lib_Network, Lib_Client | s_COdbcEnv/Manager/Game/User/Shop/Log*, s_CDbAction*, DbActionLogic* |

The network layer is legacy Windows C++ and includes socket/overlapped IO, queues, configuration, packet encryption/compression helpers, account integrations and SQL/ODBC. The exact authentication algorithm, session routing and packet wire format depend on implementation and configuration. Do not infer ports or credentials from another RAN project.

## Confirmed paths

- DxGlobalStage.cpp:689 processes queued network messages; 703–721 connects configured login address and port and sends version/server-info; 859+ dispatches received messages.
- DxLobyStage.cpp:761+ and DxGameStage.cpp:494+ process stage-specific messages; GLGaeaClient.cpp:2023+ handles gameplay messages. GLChar* and GLGaeaServerMsg/GLAgentServerMsg and the s_C*ServerMsg files are key authority-side dispatch points.
- CFieldServer::Update (s_CFieldServerThread.cpp:186–347) drains messages, updates world, sends final queued messages, and handles heartbeat/stop. Worker and DB methods are at 366+, 572+, 600+, 628+.
- Shared message structures and enum declarations are spread across GL*Msg/Define headers and network headers. Generated syntax references enumerate message-type/case tokens and candidate definitions, not a validated protocol specification.

## Database/deployment inputs

Actual tracked files: four deployment CFG files, RanGame1.bak, RanLog.bak, RanShop.bak and RanUser.bak; 19 .sql files in Database/Other. Inspect the [inventory](inventory/RanClient/Database/README.md) and [CFG inventory](inventory/RanClient/CFG/README.md). These backups and SQL files are binary/LFS or otherwise not guaranteed hydrated. Source ODBC names and stored-procedure references can be traced from the generated call/string-reference index; schema, procedure bodies, transaction behavior and account data require a local isolated restore/inspection. Do not execute unreviewed SQL or publish passwords, connection strings or player records.

## Change impact

For protocol changes, coordinate packet layouts/packing, message IDs, lengths, client and server dispatch, authentication state, reconnect/map-transition behavior and version gating. For database changes, review write authority, save cadence, retries, transaction boundaries, constraints, migration and rollback. Verify a build with matching regional flags and use disposable database accounts. No live server or database was started during documentation.
