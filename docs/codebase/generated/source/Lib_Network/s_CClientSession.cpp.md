# RanSource/Lib_Network/s_CClientSession.cpp

Source: [RanSource/Lib_Network/s_CClientSession.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp)

- Encoding: `cp949`; lines: 360
- Parsed function definitions: 24; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L19) `s_CClientSession.h` — relative-exact: [RanSource/Lib_Network/s_CClientSession.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L21) `s_CConsoleMessage.h` — relative-exact: [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)

## Types, fields, declarations, enumerators and macros
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L24-L25) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L23) `#ifdef _DEBUG`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L24) `#define new DEBUG_NEW`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L25) `#endif`

## Function list
- [L27–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L27-L43) `CClientSession::CClientSession( int nMaxClient, COverlapped* pSendIOCP, COverlapped* pRecvIOCP, HANDLE hIOServer ) : CClientManager( nMaxClient, pSendIOCP, pRecvIOCP, hIOServer )` → [`CClientSession`](../../symbols/0b.md#sym-0b0127fea2d616a2ca6a59b52f3844b5053024be)
- [L45–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L45-L54) `CClientSession::~CClientSession()` → [`~CClientSession`](../../symbols/a2.md#sym-a2900f69166d4007c46ab2a7b2a86bddfea3e90a)
- [L56–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L56-L69) `int CClientSession::CloseClient( DWORD dwClientNum )` → [`CloseClient`](../../symbols/68.md#sym-6829b5fbdc2282b65a003dfef24552a9499684b2)
- [L72–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L72-L75) `void CClientSession::SetSvrInfo(DWORD dwClient, G_SERVER_INFO *gsi)` → [`SetSvrInfo`](../../symbols/33.md#sym-3345fdd8f12b0adf41a7877619ee013d1d10156f)
- [L78–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L78-L82) `void CClientSession::SetSvrCurInfo(DWORD dwClient, G_SERVER_CUR_INFO *nsi)` → [`SetSvrCurInfo`](../../symbols/64.md#sym-641680f57f6018b609830c271a43bf46120539ab)
- [L84–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L84-L106) `DWORD CClientSession::FindServer(int nType, int nSvrGrp, int nSvrNum, int nField)` → [`FindServer`](../../symbols/dc.md#sym-dc977d3775b82622e51a73d6e87ed5c5d04fbd3d)
- [L109–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L109-L131) `DWORD CClientSession::FindServer(const char* szServerIP, int nServicePort)` → [`FindServer`](../../symbols/dc.md#sym-dc977d3775b82622e51a73d6e87ed5c5d04fbd3d)
- [L133–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L133-L136) `int CClientSession::GetSvrGrp(DWORD dwClient)` → [`GetSvrGrp`](../../symbols/a4.md#sym-a4c26f1c100a2dfb3498ee6f125087b8319fadc1)
- [L138–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L138-L141) `int CClientSession::GetSvrNum(DWORD dwClient)` → [`GetSvrNum`](../../symbols/03.md#sym-0300de8c15ca9268dd6c1663ef526d140965e06e)
- [L143–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L143-L146) `int CClientSession::GetSvrField(DWORD dwClient)` → [`GetSvrField`](../../symbols/25.md#sym-25eedb6d6bbbf1457fa09f46a2e4c46b8874273b)
- [L148–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L148-L151) `int CClientSession::GetSvrType(DWORD dwClient)` → [`GetSvrType`](../../symbols/e5.md#sym-e59236e7b6f8f2d8337de837b4f97c6f12d822f0)
- [L153–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L153-L156) `int CClientSession::GetSvrServicePort(DWORD dwClient)` → [`GetSvrServicePort`](../../symbols/7e.md#sym-7e550e5653908664307adcfeb368ab730e5e42ab)
- [L158–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L158-L161) `int CClientSession::GetSvrCrtClient(DWORD dwClient)` → [`GetSvrCrtClient`](../../symbols/6b.md#sym-6b577c15c1d5e91bd091dfe9b90fa54ef1e09dd0)
- [L163–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L163-L166) `int CClientSession::GetSvrMaxClient(DWORD dwClient)` → [`GetSvrMaxClient`](../../symbols/49.md#sym-497328c352cde4dd9855732e55a60ac3d51e6a03)
- [L168–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L168-L171) `char* CClientSession::GetSvrIP(DWORD dwClient)` → [`GetSvrIP`](../../symbols/ae.md#sym-ae849a739f46ac3e82b7d32562d81391e0204f17)
- [L173–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L173-L176) `G_SERVER_INFO CClientSession::GetSvrInfo(DWORD dwClient)` → [`GetSvrInfo`](../../symbols/6b.md#sym-6bf628e337a0ef5422b5a03716ff789cab5b85b9)
- [L178–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L178-L198) `void CClientSession::UpdateChaJoinOK (CString strUsrID, int nUsrNum, int nChaNum, DWORD dwGaeaID, const char* szChaName)` → [`UpdateChaJoinOK`](../../symbols/3e.md#sym-3ece353cd33d9f735eaa4e058b376dd2e1cb8d29)
- [L204–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L204-L220) `LPCNT_USR_INFO CClientSession::UserFind(CString strUsrID)` → [`UserFind`](../../symbols/5a.md#sym-5ae3d568ad43a154b468f78de9b983e28240586a)
- [L223–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L223-L245) `void CClientSession::UserInsert(CString strUsrID, LPCNT_USR_INFO pData)` → [`UserInsert`](../../symbols/51.md#sym-5182fb2ed4173060d5511b3bf49178259dc82b2c)
- [L247–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L247-L266) `BOOL CClientSession::UserErase(CString strUsrID)` → [`UserErase`](../../symbols/06.md#sym-060bef5257d6e0b79de8dd5860cffef4af0f2a06)
- [L268–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L268-L295) `void CClientSession::UserEraseServer(int nSvrGrp, int nSvrNum)` → [`UserEraseServer`](../../symbols/6d.md#sym-6dd5dbca4b6e64452b3a4efe941ebf8ab1319b0e)
- [L297–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L297-L324) `void CClientSession::UserEraseAll()` → [`UserEraseAll`](../../symbols/68.md#sym-686158d01471726dac0e2ab23faa93b9fc613d89)
- [L326–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L326-L347) `void CClientSession::PrintUsrList()` → [`PrintUsrList`](../../symbols/93.md#sym-93209b24c5a71f8f866d222a6ab998a6f6c970fd)
- [L349–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L349-L360) `bool CClientSession::IsGameServer(DWORD dwClient)` → [`IsGameServer`](../../symbols/d5.md#sym-d52f372b8fbb304e995ec673875d63af4ba35c86)

### CClientSession::CClientSession — [L27–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L27-L43)

`CClientSession::CClientSession( int nMaxClient, COverlapped* pSendIOCP, COverlapped* pRecvIOCP, HANDLE hIOServer ) : CClientManager( nMaxClient, pSendIOCP, pRecvIOCP, hIOServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L38) **assignment_expression** `m_pServerInfo = NULL`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L39) **call_expression** `GetProcessHeap()`
- [L39–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L39-L41) **assignment_expression** `m_pServerInfo = (LPG_SERVER_INFO) HeapAlloc(GetProcessHeap(), HEAP_ZERO_MEMORY, sizeof(G_SERVER_INFO) * nMaxClient)`
- [L39–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L39-L41) **call_expression** `HeapAlloc(GetProcessHeap(), HEAP_ZERO_MEMORY, sizeof(G_SERVER_INFO) * nMaxClient)`
- [L39–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L39-L41) **cast_expression** `(LPG_SERVER_INFO) HeapAlloc(GetProcessHeap(), HEAP_ZERO_MEMORY, sizeof(G_SERVER_INFO) * nMaxClient)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L41) **binary_expression** `sizeof(G_SERVER_INFO) * nMaxClient`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L41) **sizeof_expression** `sizeof(G_SERVER_INFO)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L42) **assignment_expression** `m_pUsrMap = new CMapStringToPtr (USER_MAP_START_SIZE)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L42) **new_expression** `new CMapStringToPtr (USER_MAP_START_SIZE)`

### CClientSession::~CClientSession — [L45–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L45-L54)

`CClientSession::~CClientSession()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L47) **if_statement** `if (m_pServerInfo)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L49) **call_expression** `UserEraseAll()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L50) **call_expression** `SAFE_DELETE(m_pUsrMap)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L51) **call_expression** `GetProcessHeap()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L51) **call_expression** `HeapFree(GetProcessHeap(), 0, m_pServerInfo)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L52) **assignment_expression** `m_pServerInfo = NULL`

### CClientSession::CloseClient — [L56–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L56-L69)

`int CClientSession::CloseClient( DWORD dwClientNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L67) **call_expression** `::SecureZeroMemory((void *) &m_pServerInfo[dwClientNum], sizeof(G_SERVER_INFO))`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L67) **cast_expression** `(void *) &m_pServerInfo[dwClientNum]`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L67) **sizeof_expression** `sizeof(G_SERVER_INFO)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L68) **call_expression** `CClientManager::CloseClient(dwClientNum)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L68) **return_statement** `return CClientManager::CloseClient(dwClientNum);`

### CClientSession::SetSvrInfo — [L72–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L72-L75)

`void CClientSession::SetSvrInfo(DWORD dwClient, G_SERVER_INFO *gsi)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L74) **call_expression** `::CopyMemory(&m_pServerInfo[dwClient], (LPG_SERVER_INFO) gsi, sizeof(G_SERVER_INFO))`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L74) **cast_expression** `(LPG_SERVER_INFO) gsi`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L74) **sizeof_expression** `sizeof(G_SERVER_INFO)`

### CClientSession::SetSvrCurInfo — [L78–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L78-L82)

`void CClientSession::SetSvrCurInfo(DWORD dwClient, G_SERVER_CUR_INFO *nsi)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L80) **assignment_expression** `m_pServerInfo[dwClient].nServerCurrentClient = nsi->nServerCurrentClient`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L81) **assignment_expression** `m_pServerInfo[dwClient].nServerMaxClient = nsi->nServerMaxClient`

### CClientSession::FindServer — [L84–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L84-L106)

`DWORD CClientSession::FindServer(int nType, int nSvrGrp, int nSvrNum, int nField)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L86) **init_declarator** `dwClient = 0`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L87) **assignment_expression** `dwClient=0`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L87) **binary_expression** `dwClient < (DWORD) m_nMaxClient`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L87) **cast_expression** `(DWORD) m_nMaxClient`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L87) **for_statement** `for (dwClient=0; dwClient < (DWORD) m_nMaxClient; dwClient++)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L87) **update_expression** `dwClient++`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L89) **call_expression** `m_pClient[dwClient].IsOnline()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L89) **if_statement** `if (m_pClient[dwClient].IsOnline()) // 온라인이라면`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L91) **binary_expression** `nType == NET_SERVER_AGENT`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L91) **if_statement** `if( nType == NET_SERVER_AGENT )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L93) **binary_expression** `m_pServerInfo[dwClient].nServerType == (DWORD) nType`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L93) **cast_expression** `(DWORD) nType`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L93) **if_statement** `if (m_pServerInfo[dwClient].nServerType == (DWORD) nType && m_pServerInfo[dwClient].nServerGroup == (DWORD) nSvrGrp )`
- [L93–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L93-L94) **binary_expression** `m_pServerInfo[dwClient].nServerType == (DWORD) nType && m_pServerInfo[dwClient].nServerGroup == (DWORD) nSvrGrp`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L94) **binary_expression** `m_pServerInfo[dwClient].nServerGroup == (DWORD) nSvrGrp`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L94) **cast_expression** `(DWORD) nSvrGrp`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L95) **return_statement** `return dwClient;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L97) **binary_expression** `m_pServerInfo[dwClient].nServerType == (DWORD) nType`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L97) **cast_expression** `(DWORD) nType`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L97) **if_statement** `if (m_pServerInfo[dwClient].nServerType == (DWORD) nType && m_pServerInfo[dwClient].nServerGroup == (DWORD) nSvrGrp && m_pServerInfo[dwClient].nServerNumber == (DWORD) nSvrNum && m_pServerInfo[dwClient].nServerField == (DWORD) nField)`
- [L97–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L97-L98) **binary_expression** `m_pServerInfo[dwClient].nServerType == (DWORD) nType && m_pServerInfo[dwClient].nServerGroup == (DWORD) nSvrGrp`
- [L97–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L97-L99) **binary_expression** `m_pServerInfo[dwClient].nServerType == (DWORD) nType && m_pServerInfo[dwClient].nServerGroup == (DWORD) nSvrGrp && m_pServerInfo[dwClient].nServerNumber == (DWORD) nSvrNum`
- [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L97-L100) **binary_expression** `m_pServerInfo[dwClient].nServerType == (DWORD) nType && m_pServerInfo[dwClient].nServerGroup == (DWORD) nSvrGrp && m_pServerInfo[dwClient].nServerNumber == (DWORD) nSvrNum && m_pServerInfo[dwClient].nServerField == (DWORD) nField`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L98) **binary_expression** `m_pServerInfo[dwClient].nServerGroup == (DWORD) nSvrGrp`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L98) **cast_expression** `(DWORD) nSvrGrp`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L99) **binary_expression** `m_pServerInfo[dwClient].nServerNumber == (DWORD) nSvrNum`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L99) **cast_expression** `(DWORD) nSvrNum`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L100) **binary_expression** `m_pServerInfo[dwClient].nServerField == (DWORD) nField`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L100) **cast_expression** `(DWORD) nField`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L101) **return_statement** `return dwClient;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L105) **return_statement** `return NET_ERROR;`

### CClientSession::FindServer — [L109–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L109-L131)

`DWORD CClientSession::FindServer(const char* szServerIP, int nServicePort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L113) **call_expression** `CConsoleMessage::GetInstance()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L113) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L114) **call_expression** `CConsoleMessage::GetInstance()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L114) **call_expression** `CConsoleMessage::GetInstance()->Write(szServerIP)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L116) **assignment_expression** `nClient=0`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L116) **binary_expression** `nClient < m_nMaxClient`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L116) **for_statement** `for (nClient=0; nClient < m_nMaxClient; nClient++)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L116) **update_expression** `nClient++`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L118) **call_expression** `m_pClient[nClient].IsOnline()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L118) **if_statement** `if (m_pClient[nClient].IsOnline()) // 온라인이라면`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L120) **binary_expression** `strcmp(GetSvrIP((DWORD) nClient), szServerIP) == 0`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L120) **call_expression** `GetSvrIP((DWORD) nClient)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L120) **call_expression** `strcmp(GetSvrIP((DWORD) nClient), szServerIP)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L120) **cast_expression** `(DWORD) nClient`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L120) **if_statement** `if (strcmp(GetSvrIP((DWORD) nClient), szServerIP) == 0) // 주소조사`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L122) **binary_expression** `GetSvrServicePort((DWORD) nClient) == nServicePort`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L122) **call_expression** `GetSvrServicePort((DWORD) nClient)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L122) **cast_expression** `(DWORD) nClient`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L122) **if_statement** `if (GetSvrServicePort((DWORD) nClient) == nServicePort) // 포트조사`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L125) **cast_expression** `(DWORD) nClient`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L125) **return_statement** `return (DWORD) nClient;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L130) **return_statement** `return NET_ERROR;`

### CClientSession::GetSvrGrp — [L133–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L133-L136)

`int CClientSession::GetSvrGrp(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L135) **return_statement** `return m_pServerInfo[dwClient].nServerGroup;`

### CClientSession::GetSvrNum — [L138–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L138-L141)

`int CClientSession::GetSvrNum(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L140) **return_statement** `return m_pServerInfo[dwClient].nServerNumber;`

### CClientSession::GetSvrField — [L143–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L143-L146)

`int CClientSession::GetSvrField(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L145) **return_statement** `return m_pServerInfo[dwClient].nServerField;`

### CClientSession::GetSvrType — [L148–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L148-L151)

`int CClientSession::GetSvrType(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L150) **return_statement** `return m_pServerInfo[dwClient].nServerType;`

### CClientSession::GetSvrServicePort — [L153–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L153-L156)

`int CClientSession::GetSvrServicePort(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L155) **return_statement** `return m_pServerInfo[dwClient].nServicePort;`

### CClientSession::GetSvrCrtClient — [L158–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L158-L161)

`int CClientSession::GetSvrCrtClient(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L160) **return_statement** `return m_pServerInfo[dwClient].nServerCurrentClient;`

### CClientSession::GetSvrMaxClient — [L163–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L163-L166)

`int CClientSession::GetSvrMaxClient(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L165) **return_statement** `return m_pServerInfo[dwClient].nServerMaxClient;`

### CClientSession::GetSvrIP — [L168–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L168-L171)

`char* CClientSession::GetSvrIP(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L170) **return_statement** `return m_pServerInfo[dwClient].szServerIP;`

### CClientSession::GetSvrInfo — [L173–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L173-L176)

`G_SERVER_INFO CClientSession::GetSvrInfo(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L175) **return_statement** `return m_pServerInfo[dwClient];`

### CClientSession::UpdateChaJoinOK — [L178–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L178-L198)

`void CClientSession::UpdateChaJoinOK (CString strUsrID, int nUsrNum, int nChaNum, DWORD dwGaeaID, const char* szChaName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L184) **binary_expression** `szChaName == NULL`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L184) **if_statement** `if (szChaName == NULL)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L184) **return_statement** `return;`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L186) **init_declarator** `pExistData = NULL`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L189) **assignment_expression** `pExistData = UserFind(strUsrID)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L189) **call_expression** `UserFind(strUsrID)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L190) **binary_expression** `pExistData == NULL`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L190) **if_statement** `if (pExistData == NULL) // 사용자가 없음`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L191) **return_statement** `return;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L194) **assignment_expression** `pExistData->nUsrNum = nUsrNum`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L195) **assignment_expression** `pExistData->nChaNum = nChaNum`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L196) **assignment_expression** `pExistData->dwGaeaID = dwGaeaID`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L197) **binary_expression** `CHR_ID_LENGTH+1`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L197) **call_expression** `::StringCchCopy(pExistData->szChaName, CHR_ID_LENGTH+1, szChaName)`

### CClientSession::UserFind — [L204–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L204-L220)

`LPCNT_USR_INFO CClientSession::UserFind(CString strUsrID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L206) **init_declarator** `bRetCode = 0`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L207) **init_declarator** `pData = NULL`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L208) **call_expression** `LockOn()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L209) **assignment_expression** `bRetCode = m_pUsrMap->Lookup(strUsrID, (void*&) pData)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L209) **call_expression** `m_pUsrMap->Lookup(strUsrID, (void*&) pData)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L209) **cast_expression** `(void*&) pData`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L210) **binary_expression** `bRetCode == 0`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L210) **if_statement** `if (bRetCode == 0)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L212) **call_expression** `LockOff()`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L213) **return_statement** `return NULL;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L217) **call_expression** `LockOff()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L218) **return_statement** `return pData;`

### CClientSession::UserInsert — [L223–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L223-L245)

`void CClientSession::UserInsert(CString strUsrID, LPCNT_USR_INFO pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L225) **binary_expression** `pData == NULL`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L225) **if_statement** `if (pData == NULL)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L225) **return_statement** `return;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L227) **init_declarator** `pExistData = NULL`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L230) **assignment_expression** `pExistData = UserFind(strUsrID)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L230) **call_expression** `UserFind(strUsrID)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L231) **binary_expression** `pExistData != NULL`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L231) **if_statement** `if (pExistData != NULL) // 이미 접속되어 있으면 기존접속자를 제거한다.`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L232) **call_expression** `UserErase(strUsrID)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L234) **call_expression** `LockOn()`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L235) **init_declarator** `pDataTemp = new CNT_USR_INFO`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L235) **new_expression** `new CNT_USR_INFO`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L237) **assignment_expression** `pDataTemp->dwGameClient = pData->dwGameClient`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L238) **assignment_expression** `pDataTemp->dwSvrClient = pData->dwSvrClient`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L239) **assignment_expression** `pDataTemp->nSvrGrp = pData->nSvrGrp`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L240) **assignment_expression** `pDataTemp->nSvrNum = pData->nSvrNum`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L241) **assignment_expression** `pDataTemp->nUsrNum = pData->nUsrNum`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L242) **binary_expression** `USR_ID_LENGTH+1`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L242) **call_expression** `::StringCchCopy(pDataTemp->szUserID, USR_ID_LENGTH+1, pData->szUserID)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L243) **call_expression** `m_pUsrMap->SetAt(strUsrID, (LPCNT_USR_INFO) pDataTemp)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L243) **cast_expression** `(LPCNT_USR_INFO) pDataTemp`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L244) **call_expression** `LockOff()`

### CClientSession::UserErase — [L247–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L247-L266)

`BOOL CClientSession::UserErase(CString strUsrID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L251) **call_expression** `LockOn()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L252) **assignment_expression** `bFind = m_pUsrMap->Lookup(strUsrID, (void*&) pData)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L252) **call_expression** `m_pUsrMap->Lookup(strUsrID, (void*&) pData)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L252) **cast_expression** `(void*&) pData`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L253) **binary_expression** `bFind == 0`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L253) **if_statement** `if (bFind == 0)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L255) **call_expression** `LockOff()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L256) **return_statement** `return FALSE;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L261) **delete_expression** `delete pData`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L262) **call_expression** `m_pUsrMap->RemoveKey(strUsrID)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L263) **call_expression** `LockOff()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L264) **return_statement** `return TRUE;`

### CClientSession::UserEraseServer — [L268–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L268-L295)

`void CClientSession::UserEraseServer(int nSvrGrp, int nSvrNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L273) **call_expression** `LockOn()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L275) **assignment_expression** `pos = m_pUsrMap->GetStartPosition()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L275) **call_expression** `m_pUsrMap->GetStartPosition()`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L277) **binary_expression** `pos == NULL`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L277) **if_statement** `if (pos == NULL)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L279) **call_expression** `LockOff()`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L280) **return_statement** `return;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L284) **binary_expression** `pos != NULL`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L284) **while_statement** `while (pos != NULL)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L286) **call_expression** `m_pUsrMap->GetNextAssoc(pos, strKey, (void*&) pData)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L286) **cast_expression** `(void*&) pData`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L288) **binary_expression** `pData->nSvrGrp == nSvrGrp`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L288) **binary_expression** `pData->nSvrGrp == nSvrGrp && pData->nSvrNum == nSvrNum`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L288) **binary_expression** `pData->nSvrNum == nSvrNum`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L288) **if_statement** `if (pData->nSvrGrp == nSvrGrp && pData->nSvrNum == nSvrNum)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L290) **delete_expression** `delete pData`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L291) **call_expression** `m_pUsrMap->RemoveKey(strKey)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L294) **call_expression** `LockOff()`

### CClientSession::UserEraseAll — [L297–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L297-L324)

`void CClientSession::UserEraseAll()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L303) **call_expression** `LockOn()`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L305) **assignment_expression** `pos = m_pUsrMap->GetStartPosition()`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L305) **call_expression** `m_pUsrMap->GetStartPosition()`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L307) **binary_expression** `pos == NULL`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L307) **if_statement** `if (pos == NULL)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L309) **call_expression** `LockOff()`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L310) **return_statement** `return;`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L315) **binary_expression** `pos != NULL`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L315) **while_statement** `while (pos != NULL)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L317) **call_expression** `m_pUsrMap->GetNextAssoc(pos, strKey, (void*&) pData)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L317) **cast_expression** `(void*&) pData`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L318) **delete_expression** `delete pData`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L319) **call_expression** `m_pUsrMap->RemoveKey(strKey)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L321) **call_expression** `LockOff()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L322) **return_statement** `return;`

### CClientSession::PrintUsrList — [L326–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L326-L347)

`void CClientSession::PrintUsrList()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L330) **call_expression** `m_pUsrMap->GetStartPosition()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L330) **init_declarator** `pos = m_pUsrMap->GetStartPosition()`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L332) **binary_expression** `pos == NULL`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L332) **if_statement** `if (pos == NULL)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L332) **return_statement** `return;`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L335) **binary_expression** `pos != NULL`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L335) **while_statement** `while (pos != NULL)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L337) **call_expression** `m_pUsrMap->GetNextAssoc(pos, strKey, (void*&) pData)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L337) **cast_expression** `(void*&) pData`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L338) **call_expression** `CConsoleMessage::GetInstance()`
- [L338–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L338-L345) **call_expression** `CConsoleMessage::GetInstance()->Write( "<string>", strKey, pData->nUsrNum, pData->nSvrGrp, pData->nSvrNum, pData->dwSvrClient, pData->dwGameClient)`

### CClientSession::IsGameServer — [L349–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L349-L360)

`bool CClientSession::IsGameServer(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L356) **binary_expression** `m_pServerInfo[dwClient].nServerType == SERVER_AGENT`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L356) **if_statement** `if (m_pServerInfo[dwClient].nServerType == SERVER_AGENT)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L357) **return_statement** `return true;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L359) **return_statement** `return false;`

## Call-name cross-reference candidates
- [`CloseClient`](../../symbols/68.md#sym-6829b5fbdc2282b65a003dfef24552a9499684b2): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L68)
- [`CopyMemory`](../../symbols/45.md#sym-458e48cc43019301684cc6e67f10d703219d3d8f): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L74)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L113), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L114), [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L338)
- [`GetNextAssoc`](../../symbols/9b.md#sym-9bca28f6cbc51122bcefbd35aabb8b27c3d4d170): [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L286), [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L317), [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L337)
- [`GetProcessHeap`](../../symbols/50.md#sym-50308d73ab38d64149141f1b57cbf1302204e8e8): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L39), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L51)
- [`GetStartPosition`](../../symbols/ce.md#sym-ce0f30dac20c4523892af4e83e82198cfb05afcc): [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L275), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L305), [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L330)
- [`GetSvrIP`](../../symbols/ae.md#sym-ae849a739f46ac3e82b7d32562d81391e0204f17): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L120)
- [`GetSvrServicePort`](../../symbols/7e.md#sym-7e550e5653908664307adcfeb368ab730e5e42ab): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L122)
- [`HeapAlloc`](../../symbols/ce.md#sym-ce156f6ccd786294c7907593cfec65544c801753): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L39)
- [`HeapFree`](../../symbols/8a.md#sym-8ab43f3d377ae70ff4d1cc8918e71588bd66197e): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L51)
- [`IsOnline`](../../symbols/08.md#sym-08e225df254df31e8be672c4f626bacc0c758485): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L89), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L118)
- [`LockOff`](../../symbols/bc.md#sym-bc63aef8991ad4bc2dc269881b4af4ac948d395d): [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L212), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L217), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L244), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L255), [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L263), [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L279), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L294), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L309), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L321)
- [`LockOn`](../../symbols/5d.md#sym-5d59ff7971f860c0ec54b3eebc4606846e852266): [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L208), [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L234), [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L251), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L273), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L303)
- [`Lookup`](../../symbols/70.md#sym-7015ab4fc4ea24735dbe884238cc1b54bf915eca): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L209), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L252)
- [`RemoveKey`](../../symbols/1e.md#sym-1e56ca2fd3be5c7635462005fb68fbc1bf0241ac): [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L262), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L291), [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L319)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L50)
- [`SecureZeroMemory`](../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L67)
- [`SetAt`](../../symbols/ab.md#sym-ab45ab5dc02319e756864ed9483f5c239dcd2d80): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L243)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L197), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L242)
- [`UserErase`](../../symbols/06.md#sym-060bef5257d6e0b79de8dd5860cffef4af0f2a06): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L232)
- [`UserEraseAll`](../../symbols/68.md#sym-686158d01471726dac0e2ab23faa93b9fc613d89): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L49)
- [`UserFind`](../../symbols/5a.md#sym-5ae3d568ad43a154b468f78de9b983e28240586a): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L189), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L230)
- [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L113), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L114), [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L338)
- [`strcmp`](../../symbols/32.md#sym-3289abc05c29277963cd4055ebe06c540bfdc397): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L120)

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L29) `COverlapped* pSendIOCP,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L30) `COverlapped* pRecvIOCP,`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L72) `void CClientSession::SetSvrInfo(DWORD dwClient, G_SERVER_INFO *gsi)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L78) `void CClientSession::SetSvrCurInfo(DWORD dwClient, G_SERVER_CUR_INFO *nsi)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L96) `}else{`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L109) `DWORD CClientSession::FindServer(const char* szServerIP, int nServicePort)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L168) `char* CClientSession::GetSvrIP(DWORD dwClient)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L182) `const char* szChaName)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L215) `else`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L258) `else`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L312) `else`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientSession.cpp#L358) `else`
