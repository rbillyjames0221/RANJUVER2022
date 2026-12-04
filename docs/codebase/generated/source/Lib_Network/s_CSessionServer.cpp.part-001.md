# RanSource/Lib_Network/s_CSessionServer.cpp — part 1

[Back to file index](s_CSessionServer.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L2) `s_CSessionServer.h` — relative-exact: [RanSource/Lib_Network/s_CSessionServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L4) `s_CIPFilter.h` — relative-exact: [RanSource/Lib_Network/s_CIPFilter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CIPFilter.h)


## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L7-L8) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L6) `#ifdef _DEBUG`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L7) `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L8) `#endif`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L341) `#if defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L359) `#endif`


## Function list
- [L10–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L10-L28) `CSessionServer::CSessionServer( HWND hWnd, HWND hEditBox, HWND hEditBoxInfo, HWND hEditBoxStats ) : CServer( hWnd, hEditBox, hEditBoxInfo, hEditBoxStats ) , m_pClientManager(NULL)` → [`CSessionServer`](../../symbols/a8.md#sym-a81937e375322ddeda882cecfd1502160aaa0a8d)
- [L30–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L30-L33) `CSessionServer::~CSessionServer()` → [`~CSessionServer`](../../symbols/b0.md#sym-b0071a8d8ec735e3c07975a8f66251bed6a3b33a)
- [L36–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L36-L52) `int CSessionServer::StartClientManager()` → [`StartClientManager`](../../symbols/9a.md#sym-9a252b22bbf9200a016b6ba0a55e09d77c0b6e3e)
- [L55–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L55-L156) `int CSessionServer::StartDbManager()` → [`StartDbManager`](../../symbols/b9.md#sym-b9d8c0058fddb5e77a98aad5263cee26ad298eb1)
- [L158–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L158-L196) `int CSessionServer::Start()` → [`Start`](../../symbols/95.md#sym-952f375412e89ff213a8aca383d18e5691354347)
- [L198–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L198-L253) `int CSessionServer::Stop()` → [`Stop`](../../symbols/9e.md#sym-9e253470c876ee6d5c720eb777aeb82d4c26e28f)
- [L255–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L255-L267) `int CSessionServer::Pause()` → [`Pause`](../../symbols/78.md#sym-781961bc81c25697841ecce5d4d9dad9f6b261c6)
- [L269–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L269-L290) `int CSessionServer::Resume()` → [`Resume`](../../symbols/b3.md#sym-b3bd0b5a70497bec4a02b7eb1cb0d4f37eb71a2a)
- [L292–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L292-L297) `int CSessionServer::ReStart()` → [`ReStart`](../../symbols/c9.md#sym-c94e9f77db95ba7a1442aef7e8eeefec85761a3d)
- [L299–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L299-L305) `void CSessionServer::CloseAllClient()` → [`CloseAllClient`](../../symbols/9d.md#sym-9d0a1538973e1716fb6d61086632af74a315d5fc)
- [L308–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L308-L367) `void CSessionServer::CloseClient(DWORD dwClient)` → [`CloseClient`](../../symbols/68.md#sym-6829b5fbdc2282b65a003dfef24552a9499684b2)
- [L369–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L369-L371) `void CSessionServer::Send(DWORD dwClient, LPPER_IO_OPERATION_DATA PerIoData, DWORD dwSize)` → [`Send`](../../symbols/9b.md#sym-9bc2575c3930437e80555f78757b783c842e8e66)
- [L373–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L373-L383) `void CSessionServer::UserInsert(CString strUsrID, LPCNT_USR_INFO pData)` → [`UserInsert`](../../symbols/51.md#sym-5182fb2ed4173060d5511b3bf49178259dc82b2c)
- [L385–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L385-L395) `int CSessionServer::SendClient(DWORD dwClient, LPVOID pBuffer)` → [`SendClient`](../../symbols/97.md#sym-97a09109a9f0dd60ee7ec7a57a29a782cbf9338d)
- [L396–618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L396-L618) `int CSessionServer::ExecuteCommand(char* strCmd)` → [`ExecuteCommand`](../../symbols/d9.md#sym-d9a61d93e9f98eca41a3e6d70ef9cf343313a761)
- [L620–644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L620-L644) `void CSessionServer::MsgServerBroadCastIPFilterBlockAdd( MSG_LIST* _pMsg )` → [`MsgServerBroadCastIPFilterBlockAdd`](../../symbols/99.md#sym-99fd41ce8c112eac3885c358c61315550e5ece3a)
- [L646–670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L646-L670) `void CSessionServer::MsgServerBroadCastIPFilterBlockDel( MSG_LIST* _pMsg )` → [`MsgServerBroadCastIPFilterBlockDel`](../../symbols/fd.md#sym-fd806273ba872efd6d27bcf045622a0242587194)
- [L672–696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L672-L696) `void CSessionServer::MsgServerBroadCastIPFilterKnownAdd( MSG_LIST* _pMsg )` → [`MsgServerBroadCastIPFilterKnownAdd`](../../symbols/de.md#sym-de904c987b71e75ec9da54e20bb2fb8e22f47663)
- [L698–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L698-L722) `void CSessionServer::MsgServerBroadCastIPFilterKnownDel( MSG_LIST* _pMsg )` → [`MsgServerBroadCastIPFilterKnownDel`](../../symbols/f0.md#sym-f0bd44d0bc2a62219559ddbb4ab44918d56368d5)
- [L724–740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L724-L740) `void CSessionServer::MsgServerBroadCastIPFilterBlockAddSelf( std::string _strIP )` → [`MsgServerBroadCastIPFilterBlockAddSelf`](../../symbols/fa.md#sym-fafb9d95495f085a294ea7dd415197ac5de15742)
- [L742–758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L742-L758) `void CSessionServer::MsgServerBroadCastIPFilterBlockDelSelf( std::string _strIP )` → [`MsgServerBroadCastIPFilterBlockDelSelf`](../../symbols/42.md#sym-424f7d6bc6241d19ac0d9a7d3985114ac37b11cb)
- [L760–776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L760-L776) `void CSessionServer::MsgServerBroadCastIPFilterKnownAddSelf( std::string _strIP )` → [`MsgServerBroadCastIPFilterKnownAddSelf`](../../symbols/37.md#sym-37834962ae33bdb57730c1e2ad8b68ab43e877f3)
- [L778–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L778-L794) `void CSessionServer::MsgServerBroadCastIPFilterKnownDelSelf( std::string _strIP )` → [`MsgServerBroadCastIPFilterKnownDelSelf`](../../symbols/2d.md#sym-2dcfa440970ae10ad7f9ec8018db677ce1835b50)
- [L796–818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L796-L818) `void CSessionServer::IPFilterCleanIP( std::string _strIP )` → [`IPFilterCleanIP`](../../symbols/15.md#sym-15ea8b4354526d19b1c0238fada5525e4eb9b078)


### CSessionServer::CSessionServer — [L10–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L10-L28)

`CSessionServer::CSessionServer( HWND hWnd, HWND hEditBox, HWND hEditBoxInfo, HWND hEditBoxStats ) : CServer( hWnd, hEditBox, hEditBoxInfo, hEditBoxStats ) , m_pClientManager(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L14) **assignment_expression** `m_dwLoginServerID = -1`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L15) **binary_expression** `nGroup < MAX_SERVER_GROUP`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L15) **for_statement** `for (int nGroup=0; nGroup < MAX_SERVER_GROUP; ++nGroup)`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L15) **init_declarator** `nGroup=0`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L15) **update_expression** `++nGroup`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L17) **binary_expression** `nChannel < MAX_CHANNEL_NUMBER`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L17) **for_statement** `for (int nChannel=0; nChannel < MAX_CHANNEL_NUMBER; ++nChannel)`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L17) **init_declarator** `nChannel=0`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L17) **update_expression** `++nChannel`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L20) **assignment_expression** `m_sServerChannel[nGroup][nChannel].nServicePort = 0`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L21) **assignment_expression** `m_sServerChannel[nGroup][nChannel].nServerGroup = 0`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L22) **assignment_expression** `m_sServerChannel[nGroup][nChannel].nServerNumber = 0`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L23) **assignment_expression** `m_sServerChannel[nGroup][nChannel].nServerCurrentClient = 0`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L24) **assignment_expression** `m_sServerChannel[nGroup][nChannel].nServerMaxClient = 0`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L25) **assignment_expression** `m_bServerChannelFull[nGroup][nChannel] = FALSE`


### CSessionServer::~CSessionServer — [L30–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L30-L33)

`CSessionServer::~CSessionServer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L32) **call_expression** `SAFE_DELETE(m_pClientManager)`


### CSessionServer::StartClientManager — [L36–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L36-L52)

`int CSessionServer::StartClientManager()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L38) **call_expression** `SAFE_DELETE(m_pClientManager)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L40) **assignment_expression** `m_pClientManager = new CClientSession(m_nMaxClient, m_pSendIOCP, m_pRecvIOCP, m_hIOServer)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L40) **new_expression** `new CClientSession(m_nMaxClient, m_pSendIOCP, m_pRecvIOCP, m_hIOServer)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L41) **if_statement** `if (!m_pClientManager)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L41) **unary_expression** `!m_pClientManager`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L43) **call_expression** `CConsoleMessage::GetInstance()`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L43-L44) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"))`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L44) **call_expression** `_T("<string>")`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L45) **assignment_expression** `m_bIsRunning = false`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L46) **return_statement** `return NET_ERROR;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L50) **return_statement** `return NET_OK;`


### CSessionServer::StartDbManager — [L55–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L55-L156)

`int CSessionServer::StartDbManager()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L57) **init_declarator** `nRetCode = 0`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L59) **call_expression** `CDbExecuter::GetInstance()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L59) **call_expression** `CDbExecuter::GetInstance()->SetServer((CServer*) this)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L59) **cast_expression** `(CServer*) this`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L61) **call_expression** `COdbcManager::GetInstance()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L61) **call_expression** `COdbcManager::GetInstance()->SetServiceProvider(m_nServiceProvider)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L63) **call_expression** `CCfg::GetInstance()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L63) **call_expression** `CCfg::GetInstance()->GetUserOdbcName()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L63) **call_expression** `COdbcManager::GetInstance()`
- [L63–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L63-L68) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->OpenUserDB(CCfg::GetInstance()->GetUserOdbcName(), CCfg::GetInstance()->GetUserOdbcUser(), CCfg::GetInstance()->GetUserOdbcPass(), CCfg::GetInstance()->GetUserOdbcDatabase(), CCfg::GetInstance()->GetUserOdbcPoolSize(), CCfg::GetInstance()->GetUserOdbcResponseTime())`
- [L63–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L63-L68) **call_expression** `COdbcManager::GetInstance()->OpenUserDB(CCfg::GetInstance()->GetUserOdbcName(), CCfg::GetInstance()->GetUserOdbcUser(), CCfg::GetInstance()->GetUserOdbcPass(), CCfg::GetInstance()->GetUserOdbcDatabase(), CCfg::GetInstance()->GetUserOdbcPoolSize(), CCfg::GetInstance()->GetUserOdbcResponseTime())`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L64) **call_expression** `CCfg::GetInstance()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L64) **call_expression** `CCfg::GetInstance()->GetUserOdbcUser()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L65) **call_expression** `CCfg::GetInstance()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L65) **call_expression** `CCfg::GetInstance()->GetUserOdbcPass()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L66) **call_expression** `CCfg::GetInstance()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L66) **call_expression** `CCfg::GetInstance()->GetUserOdbcDatabase()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L67) **call_expression** `CCfg::GetInstance()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L67) **call_expression** `CCfg::GetInstance()->GetUserOdbcPoolSize()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L68) **call_expression** `CCfg::GetInstance()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L68) **call_expression** `CCfg::GetInstance()->GetUserOdbcResponseTime()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L69) **binary_expression** `nRetCode == DB_ERROR`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L69) **if_statement** `if (nRetCode == DB_ERROR)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L71) **call_expression** `CConsoleMessage::GetInstance()`
- [L71–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L71-L72) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"))`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L72) **call_expression** `_T("<string>")`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L73) **assignment_expression** `m_bIsRunning = false`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L74) **return_statement** `return NET_ERROR;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L77) **call_expression** `CCfg::GetInstance()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L77) **call_expression** `CCfg::GetInstance()->GetLogOdbcName()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L77) **call_expression** `COdbcManager::GetInstance()`
- [L77–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L77-L82) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->OpenLogDB(CCfg::GetInstance()->GetLogOdbcName(), CCfg::GetInstance()->GetLogOdbcUser(), CCfg::GetInstance()->GetLogOdbcPass(), CCfg::GetInstance()->GetLogOdbcDatabase(), CCfg::GetInstance()->GetLogOdbcPoolSize(), CCfg::GetInstance()->GetLogOdbcResponseTime())`
- [L77–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L77-L82) **call_expression** `COdbcManager::GetInstance()->OpenLogDB(CCfg::GetInstance()->GetLogOdbcName(), CCfg::GetInstance()->GetLogOdbcUser(), CCfg::GetInstance()->GetLogOdbcPass(), CCfg::GetInstance()->GetLogOdbcDatabase(), CCfg::GetInstance()->GetLogOdbcPoolSize(), CCfg::GetInstance()->GetLogOdbcResponseTime())`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L78) **call_expression** `CCfg::GetInstance()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L78) **call_expression** `CCfg::GetInstance()->GetLogOdbcUser()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L79) **call_expression** `CCfg::GetInstance()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L79) **call_expression** `CCfg::GetInstance()->GetLogOdbcPass()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L80) **call_expression** `CCfg::GetInstance()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L80) **call_expression** `CCfg::GetInstance()->GetLogOdbcDatabase()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L81) **call_expression** `CCfg::GetInstance()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L81) **call_expression** `CCfg::GetInstance()->GetLogOdbcPoolSize()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L82) **call_expression** `CCfg::GetInstance()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L82) **call_expression** `CCfg::GetInstance()->GetLogOdbcResponseTime()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L84) **binary_expression** `nRetCode == DB_ERROR`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L84) **if_statement** `if (nRetCode == DB_ERROR)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L86) **call_expression** `CConsoleMessage::GetInstance()`
- [L86–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L86-L87) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"))`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L87) **call_expression** `_T("<string>")`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L88) **assignment_expression** `m_bIsRunning = false`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L89) **return_statement** `return NET_ERROR;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L93) **binary_expression** `m_nServiceProvider == SP_MALAYSIA`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L93) **binary_expression** `m_nServiceProvider == SP_TERRA`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L93) **binary_expression** `m_nServiceProvider == SP_TERRA \|\| m_nServiceProvider == SP_MALAYSIA`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L93) **if_statement** `if (m_nServiceProvider == SP_TERRA \|\| m_nServiceProvider == SP_MALAYSIA )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L95) **call_expression** `CCfg::GetInstance()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L95) **call_expression** `CCfg::GetInstance()->GetTerraOdbcName()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L95) **call_expression** `COdbcManager::GetInstance()`
- [L95–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L95-L100) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->OpenTerraDB(CCfg::GetInstance()->GetTerraOdbcName(), CCfg::GetInstance()->GetTerraOdbcUser(), CCfg::GetInstance()->GetTerraOdbcPass(), CCfg::GetInstance()->GetTerraOdbcDatabase(), CCfg::GetInstance()->GetTerraOdbcPoolSize(), CCfg::GetInstance()->GetTerraOdbcResponseTime())`
- [L95–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L95-L100) **call_expression** `COdbcManager::GetInstance()->OpenTerraDB(CCfg::GetInstance()->GetTerraOdbcName(), CCfg::GetInstance()->GetTerraOdbcUser(), CCfg::GetInstance()->GetTerraOdbcPass(), CCfg::GetInstance()->GetTerraOdbcDatabase(), CCfg::GetInstance()->GetTerraOdbcPoolSize(), CCfg::GetInstance()->GetTerraOdbcResponseTime())`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L96) **call_expression** `CCfg::GetInstance()`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L96) **call_expression** `CCfg::GetInstance()->GetTerraOdbcUser()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L97) **call_expression** `CCfg::GetInstance()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L97) **call_expression** `CCfg::GetInstance()->GetTerraOdbcPass()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L98) **call_expression** `CCfg::GetInstance()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L98) **call_expression** `CCfg::GetInstance()->GetTerraOdbcDatabase()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L99) **call_expression** `CCfg::GetInstance()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L99) **call_expression** `CCfg::GetInstance()->GetTerraOdbcPoolSize()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L100) **call_expression** `CCfg::GetInstance()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L100) **call_expression** `CCfg::GetInstance()->GetTerraOdbcResponseTime()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L102) **binary_expression** `nRetCode == DB_ERROR`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L102) **if_statement** `if (nRetCode == DB_ERROR)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L104) **call_expression** `CConsoleMessage::GetInstance()`
- [L104–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L104-L105) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"))`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L105) **call_expression** `_T("<string>")`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L106) **assignment_expression** `m_bIsRunning = false`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L107) **return_statement** `return NET_ERROR;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L112) **binary_expression** `m_nServiceProvider == SP_GLOBAL`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L112) **if_statement** `if (m_nServiceProvider == SP_GLOBAL)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L114) **call_expression** `COdbcManager::GetInstance()`
- [L114–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L114-L120) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->OpenGspDB( CCfg::GetInstance()->GetGspOdbcName(), CCfg::GetInstance()->GetGspOdbcUser(), CCfg::GetInstance()->GetGspOdbcPass(), CCfg::GetInstance()->GetGspOdbcDatabase(), CCfg::GetInstance()->GetGspOdbcPoolSize(), CCfg::GetInstance()->GetGspOdbcResponseTime())`
- [L114–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L114-L120) **call_expression** `COdbcManager::GetInstance()->OpenGspDB( CCfg::GetInstance()->GetGspOdbcName(), CCfg::GetInstance()->GetGspOdbcUser(), CCfg::GetInstance()->GetGspOdbcPass(), CCfg::GetInstance()->GetGspOdbcDatabase(), CCfg::GetInstance()->GetGspOdbcPoolSize(), CCfg::GetInstance()->GetGspOdbcResponseTime())`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L115) **call_expression** `CCfg::GetInstance()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L115) **call_expression** `CCfg::GetInstance()->GetGspOdbcName()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L116) **call_expression** `CCfg::GetInstance()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L116) **call_expression** `CCfg::GetInstance()->GetGspOdbcUser()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L117) **call_expression** `CCfg::GetInstance()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L117) **call_expression** `CCfg::GetInstance()->GetGspOdbcPass()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L118) **call_expression** `CCfg::GetInstance()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L118) **call_expression** `CCfg::GetInstance()->GetGspOdbcDatabase()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L119) **call_expression** `CCfg::GetInstance()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L119) **call_expression** `CCfg::GetInstance()->GetGspOdbcPoolSize()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L120) **call_expression** `CCfg::GetInstance()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L120) **call_expression** `CCfg::GetInstance()->GetGspOdbcResponseTime()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L122) **binary_expression** `nRetCode == DB_ERROR`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L122) **if_statement** `if (nRetCode == DB_ERROR)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L124) **call_expression** `CConsoleMessage::GetInstance()`
- [L124–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L124-L125) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"))`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L125) **call_expression** `_T("<string>")`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L126) **assignment_expression** `m_bIsRunning = false`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L127) **return_statement** `return NET_ERROR;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L132) **binary_expression** `m_nServiceProvider == SP_THAILAND`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L132) **if_statement** `if (m_nServiceProvider == SP_THAILAND)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L134) **call_expression** `CCfg::GetInstance()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L134) **call_expression** `CCfg::GetInstance()->GetTerraOdbcName()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L134) **call_expression** `COdbcManager::GetInstance()`
- [L134–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L134-L139) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->OpenThaiDB(CCfg::GetInstance()->GetTerraOdbcName(), CCfg::GetInstance()->GetTerraOdbcUser(), CCfg::GetInstance()->GetTerraOdbcPass(), CCfg::GetInstance()->GetTerraOdbcDatabase(), CCfg::GetInstance()->GetTerraOdbcPoolSize(), CCfg::GetInstance()->GetTerraOdbcResponseTime())`
- [L134–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L134-L139) **call_expression** `COdbcManager::GetInstance()->OpenThaiDB(CCfg::GetInstance()->GetTerraOdbcName(), CCfg::GetInstance()->GetTerraOdbcUser(), CCfg::GetInstance()->GetTerraOdbcPass(), CCfg::GetInstance()->GetTerraOdbcDatabase(), CCfg::GetInstance()->GetTerraOdbcPoolSize(), CCfg::GetInstance()->GetTerraOdbcResponseTime())`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L135) **call_expression** `CCfg::GetInstance()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L135) **call_expression** `CCfg::GetInstance()->GetTerraOdbcUser()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L136) **call_expression** `CCfg::GetInstance()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L136) **call_expression** `CCfg::GetInstance()->GetTerraOdbcPass()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L137) **call_expression** `CCfg::GetInstance()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L137) **call_expression** `CCfg::GetInstance()->GetTerraOdbcDatabase()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L138) **call_expression** `CCfg::GetInstance()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L138) **call_expression** `CCfg::GetInstance()->GetTerraOdbcPoolSize()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L139) **call_expression** `CCfg::GetInstance()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L139) **call_expression** `CCfg::GetInstance()->GetTerraOdbcResponseTime()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L141) **binary_expression** `nRetCode == DB_ERROR`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L141) **if_statement** `if (nRetCode == DB_ERROR)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L144) **call_expression** `CConsoleMessage::GetInstance()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L144) **call_expression** `CConsoleMessage::GetInstance()->WriteDatabase( _T("<string>") )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L144) **call_expression** `_T("<string>")`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L145) **assignment_expression** `m_bIsRunning = false`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L146) **return_statement** `return NET_ERROR;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L150) **call_expression** `CConsoleMessage::GetInstance()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L150) **call_expression** `CConsoleMessage::GetInstance()->WriteDatabase( _T("<string>") )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L150) **call_expression** `_T("<string>")`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L154) **call_expression** `StartDatabaseThread()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L154) **return_statement** `return StartDatabaseThread();`


### CSessionServer::Start — [L158–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L158-L196)

`int CSessionServer::Start()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L160) **assignment_expression** `m_bIsRunning = true`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L162) **binary_expression** `StartCfg() == NET_ERROR`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L162) **call_expression** `StartCfg()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L162) **if_statement** `if (StartCfg() == NET_ERROR)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L162) **return_statement** `return NET_CFG_LOADERROR;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L163) **binary_expression** `StartIOCPList() == NET_ERROR`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L163) **call_expression** `StartIOCPList()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L163) **if_statement** `if (StartIOCPList() == NET_ERROR)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L163) **return_statement** `return NET_ERROR;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L164) **binary_expression** `StartMsgManager() == NET_ERROR`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L164) **call_expression** `StartMsgManager()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L164) **if_statement** `if (StartMsgManager() == NET_ERROR)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L164) **return_statement** `return NET_ERROR;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L165) **binary_expression** `StartIOCP() == NET_ERROR`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L165) **call_expression** `StartIOCP()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L165) **if_statement** `if (StartIOCP() == NET_ERROR)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L165) **return_statement** `return NET_ERROR;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L166) **binary_expression** `StartClientManager()== NET_ERROR`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L166) **call_expression** `StartClientManager()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L166) **if_statement** `if (StartClientManager()== NET_ERROR)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L166) **return_statement** `return NET_ERROR;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L167) **binary_expression** `StartDbManager() == NET_ERROR`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L167) **call_expression** `StartDbManager()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L167) **if_statement** `if (StartDbManager() == NET_ERROR)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L167) **return_statement** `return NET_ERROR;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L168) **binary_expression** `StartWorkThread() == NET_ERROR`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L168) **call_expression** `StartWorkThread()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L168) **if_statement** `if (StartWorkThread() == NET_ERROR)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L168) **return_statement** `return NET_ERROR;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L169) **binary_expression** `StartUpdateThread() == NET_ERROR`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L169) **call_expression** `StartUpdateThread()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L169) **if_statement** `if (StartUpdateThread() == NET_ERROR)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L169) **return_statement** `return NET_ERROR;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L170) **binary_expression** `StartListenThread() == NET_ERROR`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L170) **call_expression** `StartListenThread()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L170) **if_statement** `if (StartListenThread() == NET_ERROR)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L170) **return_statement** `return NET_ERROR;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L172) **call_expression** `CConsoleMessage::GetInstance()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L172) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L173) **call_expression** `CConsoleMessage::GetInstance()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L173) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L174) **call_expression** `CConsoleMessage::GetInstance()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L174) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L176) **assignment_expression** `m_nStatus = S_SERVER_RUNING`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L178) **call_expression** `CIPFilter::GetInstance()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L178) **call_expression** `CIPFilter::GetInstance()->SetServer( this )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L179) **call_expression** `CConsoleMessage::GetInstance()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L179) **call_expression** `CIPFilter::GetInstance()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L179) **call_expression** `CIPFilter::GetInstance()->SetConsole( CConsoleMessage::GetInstance() )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L180) **call_expression** `CIPFilter::GetInstance()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L180) **call_expression** `CIPFilter::GetInstance()->ListLoad()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L181) **call_expression** `CCfg::GetInstance()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L181) **call_expression** `CCfg::GetInstance()->GetServerIP()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L181) **call_expression** `CIPFilter::GetInstance()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L181) **call_expression** `CIPFilter::GetInstance()->AddIPKnown( CCfg::GetInstance()->GetServerIP() )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L183) **call_expression** `CCfg::GetInstance()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L183) **call_expression** `CCfg::GetInstance()->GetServerName()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L183) **init_declarator** `* szServerName = CCfg::GetInstance()->GetServerName()`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L184) **if_statement** `if ( szServerName )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L185) **call_expression** `SetWindowText( m_hWnd, szServerName )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L188) **if_statement** `if ( m_pClientManager )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L190) **call_expression** `m_pClientManager->IPClear()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L191) **call_expression** `CCfg::GetInstance()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L191) **call_expression** `CCfg::GetInstance()->GetIPClientMax()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L191) **call_expression** `m_pClientManager->IPSetClientMax( CCfg::GetInstance()->GetIPClientMax() )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L192) **call_expression** `CCfg::GetInstance()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L192) **call_expression** `CCfg::GetInstance()->GetServerIP()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L192) **call_expression** `m_pClientManager->IPAddExcluded( CCfg::GetInstance()->GetServerIP() )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L195) **return_statement** `return NET_OK;`


### CSessionServer::Stop — [L198–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L198-L253)

`int CSessionServer::Stop()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L201) **call_expression** `CConsoleMessage::GetInstance()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L201) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"))`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L201) **call_expression** `_T("<string>")`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L203) **init_declarator** `dwExitCode = 0`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L205) **call_expression** `EnterCriticalSection(&m_CriticalSection)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L206) **assignment_expression** `m_bIsRunning = false`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L207) **call_expression** `LeaveCriticalSection(&m_CriticalSection)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L209) **if_statement** `if( m_bUseEventThread )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L211) **call_expression** `::SetEvent( m_hUpdateQuitEvent )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L213) **call_expression** `::WaitForSingleObject( m_hUpdateThread, INFINITE )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L214) **call_expression** `SAFE_CLOSE_HANDLE( m_hUpdateQuitEvent )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L216) **call_expression** `Sleep( 1000 )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L220) **call_expression** `StopListenThread()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L221) **call_expression** `StopIOCPList()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L222) **call_expression** `StopWorkThread()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L223) **call_expression** `StopIOCP()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L225) **call_expression** `CloseAllClient()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L228) **call_expression** `SAFE_DELETE(m_pClientManager)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L230) **call_expression** `SAFE_DELETE(m_pRecvIOCP)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L231) **call_expression** `SAFE_DELETE(m_pSendIOCP)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L232) **call_expression** `CConsoleMessage::GetInstance()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L232) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L234) **call_expression** `SAFE_DELETE(m_pRecvMsgManager)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L235) **call_expression** `CConsoleMessage::GetInstance()`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L235) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L238) **call_expression** `COdbcManager::GetInstance()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L238) **call_expression** `COdbcManager::GetInstance()->ReleaseInstance()`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L239) **call_expression** `CConsoleMessage::GetInstance()`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L239) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L241) **call_expression** `CCfg::GetInstance()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L241) **call_expression** `CCfg::GetInstance()->ReleaseInstance()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L242) **call_expression** `CConsoleMessage::GetInstance()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L242) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L244) **call_expression** `CConsoleMessage::GetInstance()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L244) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L245) **call_expression** `CConsoleMessage::GetInstance()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L245) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L246) **call_expression** `CConsoleMessage::GetInstance()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L246) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L248) **assignment_expression** `m_nStatus = S_SERVER_STOP`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L250) **call_expression** `CIPFilter::GetInstance()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L250) **call_expression** `CIPFilter::GetInstance()->ListSave()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L252) **return_statement** `return NET_OK;`


### CSessionServer::Pause — [L255–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L255-L267)

`int CSessionServer::Pause()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L257) **call_expression** `::closesocket(m_sServer)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L258) **assignment_expression** `m_sServer = INVALID_SOCKET`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L259) **call_expression** `CloseAllClient()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L260) **assignment_expression** `m_nStatus = S_SERVER_PAUSE`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L262) **call_expression** `CConsoleMessage::GetInstance()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L262) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L263) **call_expression** `CConsoleMessage::GetInstance()`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L263) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L264) **call_expression** `CConsoleMessage::GetInstance()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L264) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L266) **return_statement** `return NET_OK;`


### CSessionServer::Resume — [L269–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L269-L290)

`int CSessionServer::Resume()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L271) **binary_expression** `StartListenThread() == NET_OK`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L271) **call_expression** `StartListenThread()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L271) **if_statement** `if (StartListenThread() == NET_OK)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L273) **assignment_expression** `m_nStatus = S_SERVER_RUNING`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L275) **call_expression** `CConsoleMessage::GetInstance()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L275) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L276) **call_expression** `CConsoleMessage::GetInstance()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L276) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L277) **call_expression** `CConsoleMessage::GetInstance()`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L277) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L279) **return_statement** `return NET_OK;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L284) **call_expression** `CConsoleMessage::GetInstance()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L284) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L285) **call_expression** `CConsoleMessage::GetInstance()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L285) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L286) **call_expression** `CConsoleMessage::GetInstance()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L286) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L288) **return_statement** `return NET_ERROR;`


### CSessionServer::ReStart — [L292–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L292-L297)

`int CSessionServer::ReStart()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L294) **call_expression** `Stop()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L295) **call_expression** `Start()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L296) **return_statement** `return NET_OK;`


### CSessionServer::CloseAllClient — [L299–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L299-L305)

`void CSessionServer::CloseAllClient()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L301) **binary_expression** `dwNum<(DWORD) m_nMaxClient`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L301) **cast_expression** `(DWORD) m_nMaxClient`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L301) **for_statement** `for (DWORD dwNum=0; dwNum<(DWORD) m_nMaxClient; ++dwNum)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L301) **init_declarator** `dwNum=0`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L301) **update_expression** `++dwNum`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L303) **call_expression** `CloseClient(dwNum)`


### CSessionServer::CloseClient — [L308–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L308-L367)

`void CSessionServer::CloseClient(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L311) **binary_expression** `m_pClientManager->GetSvrType(dwClient) == SERVER_AGENT`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L311) **call_expression** `m_pClientManager->GetSvrType(dwClient)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L311) **if_statement** `if( m_pClientManager->GetSvrType(dwClient) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwClient) == SERVER_FIELD \|\| m_pClientManager->GetSvrType(dwClient) == SERVER_LOGIN )`
- [L311–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L311-L312) **binary_expression** `m_pClientManager->GetSvrType(dwClient) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwClient) == SERVER_FIELD`
- [L311–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L311-L313) **binary_expression** `m_pClientManager->GetSvrType(dwClient) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwClient) == SERVER_FIELD \|\| m_pClientManager->GetSvrType(dwClient) == SERVER_LOGIN`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L312) **binary_expression** `m_pClientManager->GetSvrType(dwClient) == SERVER_FIELD`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L312) **call_expression** `m_pClientManager->GetSvrType(dwClient)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L313) **binary_expression** `m_pClientManager->GetSvrType(dwClient) == SERVER_LOGIN`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L313) **call_expression** `m_pClientManager->GetSvrType(dwClient)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L315) **call_expression** `m_pClientManager->GetSvrInfo( dwClient )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L315) **init_declarator** `gsi = m_pClientManager->GetSvrInfo( dwClient )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L317) **binary_expression** `dwL < m_nMaxClient`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L317) **for_statement** `for (DWORD dwL = NET_RESERVED_SLOT; dwL < m_nMaxClient; dwL++)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L317) **init_declarator** `dwL = NET_RESERVED_SLOT`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L317) **update_expression** `dwL++`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L319) **binary_expression** `m_pClientManager->GetSvrType(dwL) == 0`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L319) **binary_expression** `m_pClientManager->IsOnline(dwL) && (m_pClientManager->GetSvrType(dwL) == 0)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L319) **call_expression** `m_pClientManager->GetSvrType(dwL)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L319) **call_expression** `m_pClientManager->IsOnline(dwL)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L319) **if_statement** `if (m_pClientManager->IsOnline(dwL) && (m_pClientManager->GetSvrType(dwL) == 0))`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L322) **assignment_expression** `nsi.nmg.nType = NET_MSG_SVR_CLOSECLIENT`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L323) **assignment_expression** `nsi.gsi = gsi`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L324) **call_expression** `SendClient( dwL, &nsi )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L325) **call_expression** `CConsoleMessage::GetInstance()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L325) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", gsi.szServerIP, gsi.nServerGroup, gsi.nServerType)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L330) **binary_expression** `m_pClientManager->IsGameServer(dwClient) == true`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L330) **call_expression** `m_pClientManager->IsGameServer(dwClient)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L330) **if_statement** `if (m_pClientManager->IsGameServer(dwClient) == true) // Agent 서버라면`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L333) **call_expression** `m_pClientManager->GetSvrGrp(dwClient)`
- [L333–334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L333-L334) **call_expression** `m_pClientManager->UserEraseServer(m_pClientManager->GetSvrGrp(dwClient), m_pClientManager->GetSvrNum(dwClient))`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L334) **call_expression** `m_pClientManager->GetSvrNum(dwClient)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L336) **call_expression** `m_pClientManager->GetSvrGrp(dwClient)`
- [L336–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L336-L337) **init_declarator** `* pAction = new CUserLogoutSvr(m_pClientManager->GetSvrGrp(dwClient), m_pClientManager->GetSvrNum(dwClient))`
- [L336–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L336-L337) **new_expression** `new CUserLogoutSvr(m_pClientManager->GetSvrGrp(dwClient), m_pClientManager->GetSvrNum(dwClient))`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L337) **call_expression** `m_pClientManager->GetSvrNum(dwClient)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L338) **call_expression** `COdbcManager::GetInstance()`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L338) **call_expression** `COdbcManager::GetInstance()->AddLogJob((CDbAction*) pAction)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L338) **cast_expression** `(CDbAction*) pAction`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L341) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L341) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L341) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L342) **binary_expression** `m_vecTracingData.size() != 0`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L342) **call_expression** `m_vecTracingData.size()`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L342) **if_statement** `if( m_vecTracingData.size() != 0 && m_pClientManager->GetSvrType(dwClient) != SERVER_AGENT && m_pClientManager->GetSvrType(dwClient) != SERVER_FIELD )`
- [L342–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L342-L343) **binary_expression** `m_vecTracingData.size() != 0 && m_pClientManager->GetSvrType(dwClient) != SERVER_AGENT`
- [L342–344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L342-L344) **binary_expression** `m_vecTracingData.size() != 0 && m_pClientManager->GetSvrType(dwClient) != SERVER_AGENT && m_pClientManager->GetSvrType(dwClient) != SERVER_FIELD`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L343) **binary_expression** `m_pClientManager->GetSvrType(dwClient) != SERVER_AGENT`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L343) **call_expression** `m_pClientManager->GetSvrType(dwClient)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L344) **binary_expression** `m_pClientManager->GetSvrType(dwClient) != SERVER_FIELD`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L344) **call_expression** `m_pClientManager->GetSvrType(dwClient)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L346) **binary_expression** `i < m_pClientManager->GetMaxClient()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L346) **call_expression** `m_pClientManager->GetMaxClient()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L346) **for_statement** `for (int i=0; i < m_pClientManager->GetMaxClient(); ++i)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L346) **init_declarator** `i=0`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L346) **update_expression** `++i`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L349) **binary_expression** `m_pClientManager->IsOnline(i) == true`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L349) **call_expression** `m_pClientManager->IsOnline(i)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L349) **if_statement** `if (m_pClientManager->IsOnline(i) == true )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L352) **call_expression** `SendClient(i, &msg)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L354) **call_expression** `CConsoleMessage::GetInstance()`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L354) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"))`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L354) **call_expression** `_T("<string>")`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L364) **call_expression** `m_pClientManager->CloseClient(dwClient)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L366) **call_expression** `MsgSndCurSvrInfoToAll()`


### CSessionServer::Send — [L369–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L369-L371)

`void CSessionServer::Send(DWORD dwClient, LPPER_IO_OPERATION_DATA PerIoData, DWORD dwSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CSessionServer::UserInsert — [L373–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L373-L383)

`void CSessionServer::UserInsert(CString strUsrID, LPCNT_USR_INFO pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L375) **binary_expression** `pData == NULL`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L375) **if_statement** `if (pData == NULL)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L377) **return_statement** `return;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L381) **call_expression** `m_pClientManager->UserInsert(strUsrID, pData)`


### CSessionServer::SendClient — [L385–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L385-L395)

`int CSessionServer::SendClient(DWORD dwClient, LPVOID pBuffer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L387) **binary_expression** `pBuffer == NULL`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L387) **if_statement** `if (pBuffer == NULL)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L389) **return_statement** `return NET_ERROR;`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L393) **call_expression** `m_pClientManager->SendClient2(dwClient, pBuffer)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L393) **return_statement** `return m_pClientManager->SendClient2(dwClient, pBuffer);`


### CSessionServer::ExecuteCommand — [L396–618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L396-L618)

`int CSessionServer::ExecuteCommand(char* strCmd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L398) **binary_expression** `strCmd == NULL`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L398) **if_statement** `if (strCmd == NULL)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L398) **return_statement** `return NET_ERROR;`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L402) **init_declarator** `seps[] = "<string>"`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L403) **init_declarator** `*token = NULL`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L406) **assignment_expression** `token = strtok(strCmd, seps)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L406) **call_expression** `strtok(strCmd, seps)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L407) **while_statement** `while (token)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L411) **binary_expression** `strcmp(token, "<string>") == 0`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L411) **call_expression** `strcmp(token, "<string>")`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L411) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L413) **assignment_expression** `token = strtok(NULL, seps )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L413) **call_expression** `strtok(NULL, seps )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L414) **if_statement** `if (token)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L417) **binary_expression** `strcmp(token, "<string>") == 0`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L417) **call_expression** `strcmp(token, "<string>")`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L417) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L418) **call_expression** `MsgReqAllSvrFullInfo()`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L419) **binary_expression** `strcmp(token, "<string>") == 0`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L419) **call_expression** `strcmp(token, "<string>")`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L419) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L420) **call_expression** `MsgReqAllSvrCurInfo()`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L421) **return_statement** `return 0;`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L425) **return_statement** `return 0;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L428) **binary_expression** `strcmp(token, "<string>") == 0`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L428) **call_expression** `strcmp(token, "<string>")`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L428) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L431) **return_statement** `return 0;`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L433) **binary_expression** `strcmp(token, "<string>") == 0`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L433) **call_expression** `strcmp(token, "<string>")`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L433) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L436) **assignment_expression** `token = strtok(NULL, seps)`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L436) **call_expression** `strtok(NULL, seps)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L437) **if_statement** `if (token)`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L439) **binary_expression** `strcmp(token, "<string>") == 0`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L439) **call_expression** `strcmp(token, "<string>")`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L439) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L440) **call_expression** `m_pClientManager->PrintUsrList()`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L442) **return_statement** `return 0;`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L446) **return_statement** `return 0;`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L449) **binary_expression** `strcmp(token, "<string>") == 0`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L449) **call_expression** `strcmp(token, "<string>")`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L449) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L452) **assignment_expression** `token = strtok(NULL, seps)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L452) **call_expression** `strtok(NULL, seps)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L453) **if_statement** `if (token)`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L456) **binary_expression** `strcmp(token, "<string>") == 0`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L456) **call_expression** `strcmp(token, "<string>")`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L456) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L458) **init_declarator** `str[] = "<string>"`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L461) **assignment_expression** `pdest = strstr(strCmd, str)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L461) **call_expression** `strstr(strCmd, str)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L462) **assignment_expression** `result = (int) (pdest - strCmd + 1)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L462) **binary_expression** `pdest - strCmd`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L462) **binary_expression** `pdest - strCmd + 1`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L462) **cast_expression** `(int) (pdest - strCmd + 1)`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L463) **binary_expression** `pdest != NULL`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L463) **if_statement** `if ( pdest != NULL )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L464) **call_expression** `MsgSndChatGlobal(pdest)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L466) **return_statement** `return 0;`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L469) **binary_expression** `strcmp(token, "<string>") == 0`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L469) **call_expression** `strcmp(token, "<string>")`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L469) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L474) **return_statement** `return 0;`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L479) **return_statement** `return 0;`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L483) **binary_expression** `strcmp(token, "<string>") == 0`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L483) **call_expression** `strcmp(token, "<string>")`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L483) **if_statement** `if( strcmp(token, "<string>") == 0 )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L485) **assignment_expression** `g_bProfile = TRUE`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L486) **call_expression** `CConsoleMessage::GetInstance()`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L486) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L487) **return_statement** `return 0;`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L490) **binary_expression** `strcmp(token, "<string>") == 0`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L490) **call_expression** `strcmp(token, "<string>")`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L490) **if_statement** `if( strcmp(token, "<string>") == 0 )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L492) **assignment_expression** `g_bProfile = FALSE`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L493) **call_expression** `CConsoleMessage::GetInstance()`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L493) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L494) **return_statement** `return 0;`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L497) **binary_expression** `strcmp(token, "<string>") == 0`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L497) **call_expression** `strcmp(token, "<string>")`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L497) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L499) **assignment_expression** `token = strtok(NULL, seps)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L499) **call_expression** `strtok(NULL, seps)`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L500) **if_statement** `if (token)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L501) **call_expression** `CIPFilter::GetInstance()`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L501) **call_expression** `CIPFilter::GetInstance()->AddIPBlock( std::string(token), true )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L501) **call_expression** `std::string(token)`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L502) **return_statement** `return 0;`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L504) **return_statement** `return 0;`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L508) **binary_expression** `strcmp(token, "<string>") == 0`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L508) **call_expression** `strcmp(token, "<string>")`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L508) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L510) **assignment_expression** `token = strtok(NULL, seps)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L510) **call_expression** `strtok(NULL, seps)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L511) **if_statement** `if (token)`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L512) **call_expression** `CIPFilter::GetInstance()`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L512) **call_expression** `CIPFilter::GetInstance()->AddIPKnown( std::string(token), true )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L512) **call_expression** `std::string(token)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L513) **return_statement** `return 0;`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L515) **return_statement** `return 0;`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L519) **binary_expression** `strcmp(token, "<string>") == 0`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L519) **call_expression** `strcmp(token, "<string>")`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L519) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L521) **assignment_expression** `token = strtok(NULL, seps)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L521) **call_expression** `strtok(NULL, seps)`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L522) **if_statement** `if (token)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L523) **call_expression** `CIPFilter::GetInstance()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L523) **call_expression** `CIPFilter::GetInstance()->RemoveIPBlock( std::string(token), true )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L523) **call_expression** `std::string(token)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L524) **return_statement** `return 0;`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L526) **return_statement** `return 0;`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L530) **binary_expression** `strcmp(token, "<string>") == 0`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L530) **call_expression** `strcmp(token, "<string>")`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L530) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L532) **assignment_expression** `token = strtok(NULL, seps)`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L532) **call_expression** `strtok(NULL, seps)`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L533) **if_statement** `if (token)`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L534) **call_expression** `CIPFilter::GetInstance()`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L534) **call_expression** `CIPFilter::GetInstance()->RemoveIPKnown( std::string(token), true )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L534) **call_expression** `std::string(token)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L535) **return_statement** `return 0;`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L537) **return_statement** `return 0;`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L541) **binary_expression** `strcmp(token, "<string>") == 0`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L541) **call_expression** `strcmp(token, "<string>")`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L541) **if_statement** `if( strcmp(token, "<string>") == 0 )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L543) **call_expression** `CIPFilter::GetInstance()`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L543) **call_expression** `CIPFilter::GetInstance()->DoListSave()`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L544) **return_statement** `return 0;`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L548) **binary_expression** `strcmp(token, "<string>") == 0`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L548) **call_expression** `strcmp(token, "<string>")`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L548) **if_statement** `if( strcmp(token, "<string>") == 0 )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L550) **if_statement** `if ( m_pClientManager )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L551) **call_expression** `CCfg::GetInstance()`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L551) **call_expression** `CCfg::GetInstance()->GetIPClientMax()`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L551) **call_expression** `m_pClientManager->IPSetClientMax( CCfg::GetInstance()->GetIPClientMax() )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L553) **return_statement** `return 0;`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L556) **binary_expression** `strcmp(token, "<string>") == 0`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L556) **call_expression** `strcmp(token, "<string>")`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L556) **if_statement** `if( strcmp(token, "<string>") == 0 )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L558) **if_statement** `if ( m_pClientManager )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L559) **call_expression** `m_pClientManager->IPSetClientMax(0)`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L561) **return_statement** `return 0;`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L564) **binary_expression** `strcmp(token, "<string>") == 0`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L564) **call_expression** `strcmp(token, "<string>")`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L564) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L566) **assignment_expression** `token = strtok(NULL, seps)`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L566) **call_expression** `strtok(NULL, seps)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L567) **if_statement** `if (token)`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L568) **if_statement** `if ( m_pClientManager )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L569) **call_expression** `m_pClientManager->IPRemove( std::string(token) )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L569) **call_expression** `std::string(token)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L571) **return_statement** `return 0;`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L573) **return_statement** `return 0;`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L577) **binary_expression** `strcmp(token, "<string>") == 0`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L577) **call_expression** `strcmp(token, "<string>")`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L577) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L579) **if_statement** `if ( m_pClientManager )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L580) **call_expression** `m_pClientManager->IPClear()`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L583) **return_statement** `return 0;`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L586) **binary_expression** `strcmp(token, "<string>") == 0`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L586) **call_expression** `strcmp(token, "<string>")`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L586) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L588) **assignment_expression** `token = strtok(NULL, seps)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L588) **call_expression** `strtok(NULL, seps)`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L589) **if_statement** `if (token)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L590) **if_statement** `if ( m_pClientManager )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L591) **call_expression** `m_pClientManager->IPAddExcluded( std::string(token) )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L591) **call_expression** `std::string(token)`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L594) **return_statement** `return 0;`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L596) **return_statement** `return 0;`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L600) **binary_expression** `strcmp(token, "<string>") == 0`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L600) **call_expression** `strcmp(token, "<string>")`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L600) **if_statement** `if (strcmp(token, "<string>") == 0)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L602) **assignment_expression** `token = strtok(NULL, seps)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L602) **call_expression** `strtok(NULL, seps)`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L603) **if_statement** `if (token)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L604) **if_statement** `if ( m_pClientManager )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L605) **call_expression** `m_pClientManager->IPRemoveExcluded( std::string(token) )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L605) **call_expression** `std::string(token)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L608) **return_statement** `return 0;`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L610) **return_statement** `return 0;`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L615) **assignment_expression** `token = strtok(NULL, seps)`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L615) **call_expression** `strtok(NULL, seps)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L617) **return_statement** `return 0;`


### CSessionServer::MsgServerBroadCastIPFilterBlockAdd — [L620–644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L620-L644)

`void CSessionServer::MsgServerBroadCastIPFilterBlockAdd( MSG_LIST* _pMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L622) **call_expression** `reinterpret_cast < NET_IPFILTER_BLOCK_ADD_SESSION* > (_pMsg->Buffer)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L622) **init_declarator** `* netMsg = reinterpret_cast < NET_IPFILTER_BLOCK_ADD_SESSION* > (_pMsg->Buffer)`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L624) **call_expression** `CIPFilter::GetInstance()`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L624) **call_expression** `CIPFilter::GetInstance()->AddIPBlock( std::string( netMsg->szIP ) )`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L624) **call_expression** `std::string( netMsg->szIP )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L627) **binary_expression** `MAX_IP_LENGTH+1`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L627) **call_expression** `StringCchCopy( netMsgToServers.szIP, MAX_IP_LENGTH+1, netMsg->szIP )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L629) **binary_expression** `dwNum<(DWORD) m_nMaxClient`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L629) **cast_expression** `(DWORD) m_nMaxClient`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L629) **for_statement** `for (DWORD dwNum=0; dwNum<(DWORD) m_nMaxClient; ++dwNum)`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L629) **init_declarator** `dwNum=0`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L629) **update_expression** `++dwNum`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L631) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L631) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L631) **if_statement** `if( m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN )`
- [L631–632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L631-L632) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L631–633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L631-L633) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L632) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L632) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L633) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L633) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L635) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L635) **binary_expression** `netMsg->nServerType == NET_SERVER_AGENT`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L635) **binary_expression** `netMsg->nServerType == NET_SERVER_AGENT && m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L635) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L635) **continue_statement** `continue;`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L635) **if_statement** `if ( netMsg->nServerType == NET_SERVER_AGENT && m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L636) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L636) **binary_expression** `netMsg->nServerType == NET_SERVER_FIELD`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L636) **binary_expression** `netMsg->nServerType == NET_SERVER_FIELD && m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L636) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L636) **continue_statement** `continue;`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L636) **if_statement** `if ( netMsg->nServerType == NET_SERVER_FIELD && m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L637) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L637) **binary_expression** `netMsg->nServerType == NET_SERVER_LOGIN`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L637) **binary_expression** `netMsg->nServerType == NET_SERVER_LOGIN && m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L637) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L637) **continue_statement** `continue;`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L637) **if_statement** `if ( netMsg->nServerType == NET_SERVER_LOGIN && m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L639) **call_expression** `SendClient( dwNum, &netMsgToServers )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L643) **call_expression** `CIPFilter::GetInstance()`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L643) **call_expression** `CIPFilter::GetInstance()->ListSave()`


### CSessionServer::MsgServerBroadCastIPFilterBlockDel — [L646–670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L646-L670)

`void CSessionServer::MsgServerBroadCastIPFilterBlockDel( MSG_LIST* _pMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L648) **call_expression** `reinterpret_cast < NET_IPFILTER_BLOCK_DEL_SESSION* > (_pMsg->Buffer)`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L648) **init_declarator** `* netMsg = reinterpret_cast < NET_IPFILTER_BLOCK_DEL_SESSION* > (_pMsg->Buffer)`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L650) **call_expression** `CIPFilter::GetInstance()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L650) **call_expression** `CIPFilter::GetInstance()->RemoveIPBlock( std::string( netMsg->szIP ) )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L650) **call_expression** `std::string( netMsg->szIP )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L653) **binary_expression** `MAX_IP_LENGTH+1`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L653) **call_expression** `StringCchCopy( netMsgToServers.szIP, MAX_IP_LENGTH+1, netMsg->szIP )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L655) **binary_expression** `dwNum<(DWORD) m_nMaxClient`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L655) **cast_expression** `(DWORD) m_nMaxClient`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L655) **for_statement** `for (DWORD dwNum=0; dwNum<(DWORD) m_nMaxClient; ++dwNum)`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L655) **init_declarator** `dwNum=0`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L655) **update_expression** `++dwNum`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L657) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L657) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L657) **if_statement** `if( m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN )`
- [L657–658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L657-L658) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L657–659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L657-L659) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L658) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L658) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L659) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L659) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L661) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L661) **binary_expression** `netMsg->nServerType == NET_SERVER_AGENT`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L661) **binary_expression** `netMsg->nServerType == NET_SERVER_AGENT && m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L661) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L661) **continue_statement** `continue;`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L661) **if_statement** `if ( netMsg->nServerType == NET_SERVER_AGENT && m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L662) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L662) **binary_expression** `netMsg->nServerType == NET_SERVER_FIELD`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L662) **binary_expression** `netMsg->nServerType == NET_SERVER_FIELD && m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L662) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L662) **continue_statement** `continue;`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L662) **if_statement** `if ( netMsg->nServerType == NET_SERVER_FIELD && m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L663) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L663) **binary_expression** `netMsg->nServerType == NET_SERVER_LOGIN`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L663) **binary_expression** `netMsg->nServerType == NET_SERVER_LOGIN && m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L663) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L663) **continue_statement** `continue;`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L663) **if_statement** `if ( netMsg->nServerType == NET_SERVER_LOGIN && m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L665) **call_expression** `SendClient( dwNum, &netMsgToServers )`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L669) **call_expression** `CIPFilter::GetInstance()`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L669) **call_expression** `CIPFilter::GetInstance()->ListSave()`


### CSessionServer::MsgServerBroadCastIPFilterKnownAdd — [L672–696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L672-L696)

`void CSessionServer::MsgServerBroadCastIPFilterKnownAdd( MSG_LIST* _pMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L674) **call_expression** `reinterpret_cast < NET_IPFILTER_KNOWN_ADD_SESSION* > (_pMsg->Buffer)`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L674) **init_declarator** `* netMsg = reinterpret_cast < NET_IPFILTER_KNOWN_ADD_SESSION* > (_pMsg->Buffer)`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L676) **call_expression** `CIPFilter::GetInstance()`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L676) **call_expression** `CIPFilter::GetInstance()->AddIPKnown( std::string( netMsg->szIP ) )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L676) **call_expression** `std::string( netMsg->szIP )`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L679) **binary_expression** `MAX_IP_LENGTH+1`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L679) **call_expression** `StringCchCopy( netMsgToServers.szIP, MAX_IP_LENGTH+1, netMsg->szIP )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L681) **binary_expression** `dwNum<(DWORD) m_nMaxClient`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L681) **cast_expression** `(DWORD) m_nMaxClient`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L681) **for_statement** `for (DWORD dwNum=0; dwNum<(DWORD) m_nMaxClient; ++dwNum)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L681) **init_declarator** `dwNum=0`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L681) **update_expression** `++dwNum`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L683) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L683) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L683) **if_statement** `if( m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN )`
- [L683–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L683-L684) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L683–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L683-L685) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L684) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L684) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L685) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L685) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L687) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L687) **binary_expression** `netMsg->nServerType == NET_SERVER_AGENT`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L687) **binary_expression** `netMsg->nServerType == NET_SERVER_AGENT && m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L687) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L687) **continue_statement** `continue;`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L687) **if_statement** `if ( netMsg->nServerType == NET_SERVER_AGENT && m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L688) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L688) **binary_expression** `netMsg->nServerType == NET_SERVER_FIELD`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L688) **binary_expression** `netMsg->nServerType == NET_SERVER_FIELD && m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L688) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L688) **continue_statement** `continue;`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L688) **if_statement** `if ( netMsg->nServerType == NET_SERVER_FIELD && m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L689) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L689) **binary_expression** `netMsg->nServerType == NET_SERVER_LOGIN`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L689) **binary_expression** `netMsg->nServerType == NET_SERVER_LOGIN && m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L689) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L689) **continue_statement** `continue;`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L689) **if_statement** `if ( netMsg->nServerType == NET_SERVER_LOGIN && m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L691) **call_expression** `SendClient( dwNum, &netMsgToServers )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L695) **call_expression** `CIPFilter::GetInstance()`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L695) **call_expression** `CIPFilter::GetInstance()->ListSave()`


### CSessionServer::MsgServerBroadCastIPFilterKnownDel — [L698–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L698-L722)

`void CSessionServer::MsgServerBroadCastIPFilterKnownDel( MSG_LIST* _pMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L700) **call_expression** `reinterpret_cast < NET_IPFILTER_KNOWN_DEL_SESSION* > (_pMsg->Buffer)`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L700) **init_declarator** `* netMsg = reinterpret_cast < NET_IPFILTER_KNOWN_DEL_SESSION* > (_pMsg->Buffer)`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L702) **call_expression** `CIPFilter::GetInstance()`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L702) **call_expression** `CIPFilter::GetInstance()->RemoveIPKnown( std::string( netMsg->szIP ) )`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L702) **call_expression** `std::string( netMsg->szIP )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L705) **binary_expression** `MAX_IP_LENGTH+1`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L705) **call_expression** `StringCchCopy( netMsgToServers.szIP, MAX_IP_LENGTH+1, netMsg->szIP )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L707) **binary_expression** `dwNum<(DWORD) m_nMaxClient`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L707) **cast_expression** `(DWORD) m_nMaxClient`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L707) **for_statement** `for (DWORD dwNum=0; dwNum<(DWORD) m_nMaxClient; ++dwNum)`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L707) **init_declarator** `dwNum=0`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L707) **update_expression** `++dwNum`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L709) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L709) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L709) **if_statement** `if( m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN )`
- [L709–710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L709-L710) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L709–711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L709-L711) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L710) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L710) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L711) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L711) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L713) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L713) **binary_expression** `netMsg->nServerType == NET_SERVER_AGENT`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L713) **binary_expression** `netMsg->nServerType == NET_SERVER_AGENT && m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L713) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L713) **continue_statement** `continue;`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L713) **if_statement** `if ( netMsg->nServerType == NET_SERVER_AGENT && m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L714) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L714) **binary_expression** `netMsg->nServerType == NET_SERVER_FIELD`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L714) **binary_expression** `netMsg->nServerType == NET_SERVER_FIELD && m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L714) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L714) **continue_statement** `continue;`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L714) **if_statement** `if ( netMsg->nServerType == NET_SERVER_FIELD && m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L715) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L715) **binary_expression** `netMsg->nServerType == NET_SERVER_LOGIN`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L715) **binary_expression** `netMsg->nServerType == NET_SERVER_LOGIN && m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L715) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L715) **continue_statement** `continue;`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L715) **if_statement** `if ( netMsg->nServerType == NET_SERVER_LOGIN && m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L717) **call_expression** `SendClient( dwNum, &netMsgToServers )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L721) **call_expression** `CIPFilter::GetInstance()`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L721) **call_expression** `CIPFilter::GetInstance()->ListSave()`


### CSessionServer::MsgServerBroadCastIPFilterBlockAddSelf — [L724–740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L724-L740)

`void CSessionServer::MsgServerBroadCastIPFilterBlockAddSelf( std::string _strIP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L727) **binary_expression** `MAX_IP_LENGTH+1`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L727) **call_expression** `StringCchCopy( netMsgToServers.szIP, MAX_IP_LENGTH+1, _strIP.c_str() )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L727) **call_expression** `_strIP.c_str()`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L729) **binary_expression** `dwNum<(DWORD) m_nMaxClient`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L729) **cast_expression** `(DWORD) m_nMaxClient`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L729) **for_statement** `for (DWORD dwNum=0; dwNum<(DWORD) m_nMaxClient; ++dwNum)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L729) **init_declarator** `dwNum=0`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L729) **update_expression** `++dwNum`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L731) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L731) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L731) **if_statement** `if( m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN )`
- [L731–732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L731-L732) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L731–733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L731-L733) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_AGENT \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD \|\| m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L732) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_FIELD`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L732) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L733) **binary_expression** `m_pClientManager->GetSvrType(dwNum) == SERVER_LOGIN`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L733) **call_expression** `m_pClientManager->GetSvrType(dwNum)`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L735) **call_expression** `SendClient( dwNum, &netMsgToServers )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L739) **call_expression** `CIPFilter::GetInstance()`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.cpp#L739) **call_expression** `CIPFilter::GetInstance()->ListSave()`
