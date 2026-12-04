# RanSource/Lib_Network/s_CSessionServerMsg.cpp — part 1

[Back to file index](s_CSessionServerMsg.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L15) `s_CSessionServer.h` — relative-exact: [RanSource/Lib_Network/s_CSessionServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L16) `s_CIPFilter.h` — relative-exact: [RanSource/Lib_Network/s_CIPFilter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CIPFilter.h)


## Types, fields, declarations, enumerators and macros
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L19-L20) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L18) `#ifdef _DEBUG`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L19) `#define new DEBUG_NEW`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L20) `#endif`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L72) `#if defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L79) `#endif`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L421) `#if defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L434) `#endif`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L522) `#if defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L536) `#endif`


## Function list
- [L22–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L22-L105) `int CSessionServer::MsgProcess(MSG_LIST* pMsg)` → [`MsgProcess`](../../symbols/68.md#sym-6844d119ecb933e271afac4f8aa7003cf541e4d8)
- [L107–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L107-L113) `void CSessionServer::MsgServerHeartbeatAnswer( MSG_LIST* pMsg )` → [`MsgServerHeartbeatAnswer`](../../symbols/29.md#sym-296204a0b72cea476ab075813fc3d3953c13c42f)
- [L115–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L115-L129) `int CSessionServer::FindServer(CString strIP, int nPort)` → [`FindServer`](../../symbols/dc.md#sym-dc977d3775b82622e51a73d6e87ed5c5d04fbd3d)
- [L131–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L131-L162) `int CSessionServer::FindServer(int nSvrType, int nSvrGrp, int nSvrNum, int nFieldNum)` → [`FindServer`](../../symbols/dc.md#sym-dc977d3775b82622e51a73d6e87ed5c5d04fbd3d)
- [L164–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L164-L169) `int CSessionServer::MsgSndServerStateChange(int nClient, int nState)` → [`MsgSndServerStateChange`](../../symbols/ac.md#sym-ac8245630333a2b5cd3130f1d995c9f8793aec49)
- [L171–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L171-L219) `void CSessionServer::MsgTracingChar(MSG_LIST* pMsg, bool bAll )` → [`MsgTracingChar`](../../symbols/90.md#sym-90b93c2718aaf1c8d177f7a7c01a99436cc398f9)
- [L223–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L223-L258) `void CSessionServer::MsgChatProcess(MSG_LIST* pMsg)` → [`MsgChatProcess`](../../symbols/36.md#sym-36d60d84aad2816e426fd07b1ef9e7919ea85e01)
- [L261–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L261-L285) `void CSessionServer::MsgSndChatCtrlGlobal(MSG_LIST* pMsg)` → [`MsgSndChatCtrlGlobal`](../../symbols/43.md#sym-43e28898e78b8041c46f1f5997bd8368396a1396)
- [L288–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L288-L312) `void CSessionServer::MsgSndChatCtrlGlobal2(MSG_LIST* pMsg)` → [`MsgSndChatCtrlGlobal2`](../../symbols/25.md#sym-25cf3672a3bb9a14950d240948764d9350bf8540)
- [L314–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L314-L320) `void CSessionServer::MsgSndSvrInfoReset(DWORD dwClient)` → [`MsgSndSvrInfoReset`](../../symbols/39.md#sym-39472ddb42bf7e021feae22717de32d723e6a392)
- [L323–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L323-L355) `void CSessionServer::MsgSndCurSvrInfo(DWORD dwClient)` → [`MsgSndCurSvrInfo`](../../symbols/04.md#sym-047477da350cc6dd3e8bac31f335e356e15c2bca)
- [L357–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L357-L377) `void CSessionServer::MsgSndChatGlobal(char* szChatMsg)` → [`MsgSndChatGlobal`](../../symbols/4e.md#sym-4ee81a37ba16b255ba7340c45caf401f5ca4d6ec)
- [L380–435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L380-L435) `void CSessionServer::MsgSndAllSvrInfo(MSG_LIST* pMsg)` → [`MsgSndAllSvrInfo`](../../symbols/8d.md#sym-8dd4540daea4f455aeaabec5bc0dc9d35521d823)
- [L448–479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L448-L479) `void CSessionServer::SetSvrInfo(DWORD dwClient, G_SERVER_INFO *gsi)` → [`SetSvrInfo`](../../symbols/33.md#sym-3345fdd8f12b0adf41a7877619ee013d1d10156f)
- [L483–537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L483-L537) `void CSessionServer::MsgServerInfo(MSG_LIST* pMsg)` → [`MsgServerInfo`](../../symbols/ee.md#sym-ee60e1547fd6aadd98b2b74013a62a45f8f7177e)
- [L539–556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L539-L556) `void CSessionServer::MsgEncryptKey(MSG_LIST* pMsg)` → [`MsgEncryptKey`](../../symbols/9d.md#sym-9d05d290445bc6511859913ec17e8c8a6f5c222f)
- [L558–563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L558-L563) `void CSessionServer::MsgSndEncryptKey( DWORD dwClient )` → [`MsgSndEncryptKey`](../../symbols/9e.md#sym-9ea6aa9f98fe53ccb20426d549ccd971ee32c00b)
- [L568–579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L568-L579) `void CSessionServer::MsgSndCurSvrInfoToAll(void)` → [`MsgSndCurSvrInfoToAll`](../../symbols/03.md#sym-0364600140fd7e2110785c12751318075d6d684b)
- [L583–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L583-L589) `void CSessionServer::MsgServerCurInfo(MSG_LIST* pMsg)` → [`MsgServerCurInfo`](../../symbols/05.md#sym-05bd886b8d3c4017d58e0eaf13c254e968d1f305)
- [L593–599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L593-L599) `void CSessionServer::MsgServerChannelInfo(MSG_LIST* pMsg)` → [`MsgServerChannelInfo`](../../symbols/f7.md#sym-f7d49495ed19022c24ad68e8f03887dc6dbbbcf0)
- [L601–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L601-L654) `void CSessionServer::SetChannelInfo(NET_SERVER_CHANNEL_INFO* pMsg)` → [`SetChannelInfo`](../../symbols/87.md#sym-87b52428ec13909fba171e6bbf8ae0bc13e0f5bc)
- [L656–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L656-L665) `void CSessionServer::MsgReqAllSvrFullInfo(void)` → [`MsgReqAllSvrFullInfo`](../../symbols/ea.md#sym-ea84a9ef0137974d8c2cd49c23475f4aeefdb0cb)
- [L667–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L667-L673) `void CSessionServer::MsgReqSvrFullInfo(DWORD dwClient)` → [`MsgReqSvrFullInfo`](../../symbols/d8.md#sym-d88c8829854aae687cdf75fc3a26cbe303b81a06)
- [L675–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L675-L684) `void CSessionServer::MsgReqAllSvrCurInfo(void)` → [`MsgReqAllSvrCurInfo`](../../symbols/99.md#sym-999801b858ca41871c47fd0a2a55bbb807334746)
- [L686–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L686-L692) `void CSessionServer::MsgReqSvrCurInfo(DWORD dwClient)` → [`MsgReqSvrCurInfo`](../../symbols/65.md#sym-65c8d987083f45ddfdaf2844a313941e5fd86b53)
- [L695–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L695-L698) `void CSessionServer::MsgGameJoinOK(MSG_LIST* pMsg)` → [`MsgGameJoinOK`](../../symbols/63.md#sym-630e72c80b8c2c276a8e7dacb683322543b7d66b)
- [L701–705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L701-L705) `int CSessionServer::MsgChaDecrease(MSG_LIST* pMsg)` → [`MsgChaDecrease`](../../symbols/14.md#sym-14cbb7b7a463c01fe4cfa8cfaabf3dca5d1a562f)
- [L708–712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L708-L712) `int CSessionServer::MsgTestChaDecrease(MSG_LIST* pMsg)` → [`MsgTestChaDecrease`](../../symbols/9d.md#sym-9d5d5f58f7989e3a08883b5fb5395b6cf5a07473)
- [L715–719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L715-L719) `int CSessionServer::DaumMsgChaDecrease(MSG_LIST* pMsg)` → [`DaumMsgChaDecrease`](../../symbols/7c.md#sym-7c522ffb01e3f3fdc511208c8c08c56fec3c4bd9)
- [L722–726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L722-L726) `int CSessionServer::DaumMsgTestChaDecrease(MSG_LIST* pMsg)` → [`DaumMsgTestChaDecrease`](../../symbols/b4.md#sym-b46f9189757c8309eb7d9757392b19f8207c1c29)
- [L729–733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L729-L733) `int CSessionServer::MsgChaIncrease(MSG_LIST* pMsg)` → [`MsgChaIncrease`](../../symbols/76.md#sym-76fc28836a4aa40c83c73685238137bd29936396)
- [L736–739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L736-L739) `int CSessionServer::MsgTestChaIncrease (MSG_LIST* pMsg)` → [`MsgTestChaIncrease`](../../symbols/ee.md#sym-ee32f3960dee52c964ecf1855a2b924cdb5d7fea)
- [L742–745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L742-L745) `int CSessionServer::DaumMsgChaIncrease (MSG_LIST* pMsg)` → [`DaumMsgChaIncrease`](../../symbols/bc.md#sym-bc1c609f7faa32c9dde3e420f694677e42c452bf)
- [L748–751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L748-L751) `int CSessionServer::DaumMsgTestChaIncrease (MSG_LIST* pMsg)` → [`DaumMsgTestChaIncrease`](../../symbols/53.md#sym-53bd823abb0a5abcc1d8004614843bb15524f874)
- [L753–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L753-L784) `void CSessionServer::MsgSvrCmdProcess(MSG_LIST* pMsg)` → [`MsgSvrCmdProcess`](../../symbols/7b.md#sym-7b75271971f6e52eb6e345648f385fcb7468dced)


### CSessionServer::MsgProcess — [L22–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L22-L105)

`int CSessionServer::MsgProcess(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L24) **binary_expression** `pMsg == NULL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L24) **if_statement** `if (pMsg == NULL)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L24) **return_statement** `return NET_ERROR;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L26) **call_expression** `reinterpret_cast<NET_MSG_GENERIC*> (pMsg->Buffer)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L26) **init_declarator** `* nmg = reinterpret_cast<NET_MSG_GENERIC*> (pMsg->Buffer)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L28) **switch_statement** `switch (nmg->nType)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L30) **case_statement** `case NET_MSG_HEARTBEAT_SERVER_ANS`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L31) **call_expression** `m_pClientManager->SetHeartBeat( pMsg->dwClient )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L32) **break_statement** `break;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L34) **case_statement** `case NET_MSG_HEARTBEAT_SERVER_REQ`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L35) **call_expression** `MsgServerHeartbeatAnswer( pMsg )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L36) **break_statement** `break;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L38) **case_statement** `case NET_MSG_SND_FULL_SVR_INFO`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L39) **call_expression** `MsgServerInfo(pMsg)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L40) **break_statement** `break;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L42) **case_statement** `case NET_MSG_REQ_ALL_SVR_INFO`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L43) **call_expression** `MsgSndAllSvrInfo(pMsg)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L44) **break_statement** `break;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L46) **case_statement** `case NET_MSG_REQ_SVR_INFO`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L47) **call_expression** `MsgSndCurSvrInfo(pMsg->dwClient)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L48) **break_statement** `break;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L50) **case_statement** `case NET_MSG_SND_CUR_STATE`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L51) **call_expression** `MsgServerCurInfo(pMsg)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L52) **break_statement** `break;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L54) **case_statement** `case NET_MSG_SND_CHANNEL_STATE`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L55) **call_expression** `MsgServerChannelInfo(pMsg)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L56) **break_statement** `break;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L58) **case_statement** `case NET_MSG_GAME_JOIN_OK`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L59) **call_expression** `MsgGameJoinOK(pMsg)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L60) **break_statement** `break;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L62) **case_statement** `case NET_MSG_CHAT`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L63) **call_expression** `MsgChatProcess(pMsg)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L64) **break_statement** `break;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L65) **case_statement** `case NET_MSG_SVR_CMD`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L66) **call_expression** `MsgSvrCmdProcess(pMsg)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L67) **break_statement** `break;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L68) **case_statement** `case NET_MSG_SND_ENCRYPT_KEY`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L69) **call_expression** `MsgEncryptKey(pMsg)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L70) **break_statement** `break;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L72) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L72) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L72) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L73) **case_statement** `case NET_MSG_UPDATE_TRACING_ALL`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L74) **call_expression** `MsgTracingChar(pMsg,TRUE)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L75) **break_statement** `break;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L76) **case_statement** `case NET_MSG_UPDATE_TRACING_CHARACTER`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L77) **call_expression** `MsgTracingChar(pMsg,FALSE)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L78) **break_statement** `break;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L81) **case_statement** `case NET_MSG_IPFILTER_BLOCK_ADD_SESSION`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L82) **call_expression** `MsgServerBroadCastIPFilterBlockAdd( pMsg )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L83) **break_statement** `break;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L85) **case_statement** `case NET_MSG_IPFILTER_BLOCK_DEL_SESSION`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L86) **call_expression** `MsgServerBroadCastIPFilterBlockDel( pMsg )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L87) **break_statement** `break;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L89) **case_statement** `case NET_MSG_IPFILTER_KNOWN_ADD_SESSION`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L90) **call_expression** `MsgServerBroadCastIPFilterKnownAdd( pMsg )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L91) **break_statement** `break;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L93) **case_statement** `case NET_MSG_IPFILTER_KNOWN_DEL_SESSION`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L94) **call_expression** `MsgServerBroadCastIPFilterKnownDel( pMsg )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L95) **break_statement** `break;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L97) **case_statement** `case NET_MSG_IPFILTER_LISTSAVE`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L98) **call_expression** `CIPFilter::GetInstance()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L98) **call_expression** `CIPFilter::GetInstance()->ListSave()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L99) **break_statement** `break;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L101) **case_statement** `default`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L102) **break_statement** `break;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L104) **return_statement** `return 0;`


### CSessionServer::MsgServerHeartbeatAnswer — [L107–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L107-L113)

`void CSessionServer::MsgServerHeartbeatAnswer( MSG_LIST* pMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L110) **init_declarator** `dwClient = pMsg->dwClient`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L112) **call_expression** `SendClient( dwClient, &msg )`


### CSessionServer::FindServer — [L115–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L115-L129)

`int CSessionServer::FindServer(CString strIP, int nPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L117) **call_expression** `m_pClientManager->GetMaxClient()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L117) **init_declarator** `nMaxClient = m_pClientManager->GetMaxClient()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L119) **binary_expression** `i<nMaxClient`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L119) **for_statement** `for (int i=0; i<nMaxClient; ++i)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L119) **init_declarator** `i=0`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L119) **update_expression** `++i`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L121) **binary_expression** `m_pClientManager->IsOnline((DWORD) i) == true`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L121) **call_expression** `m_pClientManager->IsOnline((DWORD) i)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L121) **cast_expression** `(DWORD) i`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L121) **if_statement** `if ((m_pClientManager->IsOnline((DWORD) i) == true) && (strcmp(strIP, m_pClientManager->GetClientIP((DWORD)i)) == 0) && (nPort == m_pClientManager->GetSvrServicePort((DWORD)i)))`
- [L121–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L121-L122) **binary_expression** `(m_pClientManager->IsOnline((DWORD) i) == true) && (strcmp(strIP, m_pClientManager->GetClientIP((DWORD)i)) == 0)`
- [L121–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L121-L123) **binary_expression** `(m_pClientManager->IsOnline((DWORD) i) == true) && (strcmp(strIP, m_pClientManager->GetClientIP((DWORD)i)) == 0) && (nPort == m_pClientManager->GetSvrServicePort((DWORD)i))`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L122) **binary_expression** `strcmp(strIP, m_pClientManager->GetClientIP((DWORD)i)) == 0`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L122) **call_expression** `m_pClientManager->GetClientIP((DWORD)i)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L122) **call_expression** `strcmp(strIP, m_pClientManager->GetClientIP((DWORD)i))`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L122) **cast_expression** `(DWORD)i`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L123) **binary_expression** `nPort == m_pClientManager->GetSvrServicePort((DWORD)i)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L123) **call_expression** `m_pClientManager->GetSvrServicePort((DWORD)i)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L123) **cast_expression** `(DWORD)i`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L125) **return_statement** `return i;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L128) **return_statement** `return NET_ERROR;`


### CSessionServer::FindServer — [L131–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L131-L162)

`int CSessionServer::FindServer(int nSvrType, int nSvrGrp, int nSvrNum, int nFieldNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L133) **call_expression** `m_pClientManager->GetMaxClient()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L133) **init_declarator** `nMaxClient = m_pClientManager->GetMaxClient()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L135) **binary_expression** `i<nMaxClient`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L135) **for_statement** `for (int i=0; i<nMaxClient; ++i)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L135) **init_declarator** `i=0`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L135) **update_expression** `++i`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L137) **binary_expression** `nSvrType == NET_SERVER_FIELD`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L137) **if_statement** `if (nSvrType == NET_SERVER_FIELD)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L139) **binary_expression** `m_pClientManager->IsOnline((DWORD) i) == true`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L139) **call_expression** `m_pClientManager->IsOnline((DWORD) i)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L139) **cast_expression** `(DWORD) i`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L139) **if_statement** `if ((m_pClientManager->IsOnline((DWORD) i) == true) && (m_pClientManager->GetSvrGrp((DWORD) i) == nSvrGrp) && (m_pClientManager->GetSvrNum((DWORD) i) == nSvrNum) && (m_pClientManager->GetSvrField((DWORD) i) == nFieldNum))`
- [L139–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L139-L140) **binary_expression** `(m_pClientManager->IsOnline((DWORD) i) == true) && (m_pClientManager->GetSvrGrp((DWORD) i) == nSvrGrp)`
- [L139–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L139-L141) **binary_expression** `(m_pClientManager->IsOnline((DWORD) i) == true) && (m_pClientManager->GetSvrGrp((DWORD) i) == nSvrGrp) && (m_pClientManager->GetSvrNum((DWORD) i) == nSvrNum)`
- [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L139-L142) **binary_expression** `(m_pClientManager->IsOnline((DWORD) i) == true) && (m_pClientManager->GetSvrGrp((DWORD) i) == nSvrGrp) && (m_pClientManager->GetSvrNum((DWORD) i) == nSvrNum) && (m_pClientManager->GetSvrField((DWORD) i) == nFieldNum)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L140) **binary_expression** `m_pClientManager->GetSvrGrp((DWORD) i) == nSvrGrp`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L140) **call_expression** `m_pClientManager->GetSvrGrp((DWORD) i)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L140) **cast_expression** `(DWORD) i`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L141) **binary_expression** `m_pClientManager->GetSvrNum((DWORD) i) == nSvrNum`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L141) **call_expression** `m_pClientManager->GetSvrNum((DWORD) i)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L141) **cast_expression** `(DWORD) i`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L142) **binary_expression** `m_pClientManager->GetSvrField((DWORD) i) == nFieldNum`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L142) **call_expression** `m_pClientManager->GetSvrField((DWORD) i)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L142) **cast_expression** `(DWORD) i`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L144) **call_expression** `CConsoleMessage::GetInstance()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L144) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), i)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L144) **call_expression** `_T("<string>")`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L145) **return_statement** `return i;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L150) **binary_expression** `m_pClientManager->IsOnline((DWORD) i) == true`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L150) **call_expression** `m_pClientManager->IsOnline((DWORD) i)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L150) **cast_expression** `(DWORD) i`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L150) **if_statement** `if ((m_pClientManager->IsOnline((DWORD) i) == true) && (m_pClientManager->GetSvrGrp((DWORD) i) == nSvrGrp) && (m_pClientManager->GetSvrNum((DWORD) i) == nSvrNum) && (m_pClientManager->GetSvrType((DWORD) i) == nSvrType))`
- [L150–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L150-L151) **binary_expression** `(m_pClientManager->IsOnline((DWORD) i) == true) && (m_pClientManager->GetSvrGrp((DWORD) i) == nSvrGrp)`
- [L150–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L150-L152) **binary_expression** `(m_pClientManager->IsOnline((DWORD) i) == true) && (m_pClientManager->GetSvrGrp((DWORD) i) == nSvrGrp) && (m_pClientManager->GetSvrNum((DWORD) i) == nSvrNum)`
- [L150–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L150-L153) **binary_expression** `(m_pClientManager->IsOnline((DWORD) i) == true) && (m_pClientManager->GetSvrGrp((DWORD) i) == nSvrGrp) && (m_pClientManager->GetSvrNum((DWORD) i) == nSvrNum) && (m_pClientManager->GetSvrType((DWORD) i) == nSvrType)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L151) **binary_expression** `m_pClientManager->GetSvrGrp((DWORD) i) == nSvrGrp`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L151) **call_expression** `m_pClientManager->GetSvrGrp((DWORD) i)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L151) **cast_expression** `(DWORD) i`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L152) **binary_expression** `m_pClientManager->GetSvrNum((DWORD) i) == nSvrNum`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L152) **call_expression** `m_pClientManager->GetSvrNum((DWORD) i)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L152) **cast_expression** `(DWORD) i`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L153) **binary_expression** `m_pClientManager->GetSvrType((DWORD) i) == nSvrType`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L153) **call_expression** `m_pClientManager->GetSvrType((DWORD) i)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L153) **cast_expression** `(DWORD) i`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L155) **call_expression** `CConsoleMessage::GetInstance()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L155) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), i)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L155) **call_expression** `_T("<string>")`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L156) **return_statement** `return i;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L160) **call_expression** `CConsoleMessage::GetInstance()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L160) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"))`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L160) **call_expression** `_T("<string>")`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L161) **return_statement** `return NET_ERROR;`


### CSessionServer::MsgSndServerStateChange — [L164–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L164-L169)

`int CSessionServer::MsgSndServerStateChange(int nClient, int nState)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L167) **assignment_expression** `sTemp.nCmdType = nState`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L168) **call_expression** `SendClient(static_cast <DWORD> (nClient), static_cast <LPVOID> (&sTemp))`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L168) **call_expression** `static_cast <DWORD> (nClient)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L168) **call_expression** `static_cast <LPVOID> (&sTemp)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L168) **return_statement** `return SendClient(static_cast <DWORD> (nClient), static_cast <LPVOID> (&sTemp));`


### CSessionServer::MsgTracingChar — [L171–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L171-L219)

`void CSessionServer::MsgTracingChar(MSG_LIST* pMsg, bool bAll )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L173) **binary_expression** `pMsg == NULL`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L173) **if_statement** `if( pMsg == NULL )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L173) **return_statement** `return;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L175) **if_statement** `if( bAll )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L177) **call_expression** `m_vecTracingData.clear()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L178) **call_expression** `reinterpret_cast <NET_UPDATE_TRACINGCHAR_ALL*> (pMsg->Buffer)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L178) **init_declarator** `* msg = reinterpret_cast <NET_UPDATE_TRACINGCHAR_ALL*> (pMsg->Buffer)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L180) **assignment_expression** `i = 0`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L180) **binary_expression** `i < MAX_TRACING_NUM`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L180) **for_statement** `for( i = 0; i < MAX_TRACING_NUM; i++ )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L180) **update_expression** `i++`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L182) **binary_expression** `msg->tracingData[i].dwUserNum == 0`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L182) **binary_expression** `msg->tracingData[i].dwUserNum == 0 && msg->tracingData[i].strAccount.size() == 0`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L182) **binary_expression** `msg->tracingData[i].strAccount.size() == 0`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L182) **break_statement** `break;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L182) **call_expression** `msg->tracingData[i].strAccount.size()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L182) **if_statement** `if( msg->tracingData[i].dwUserNum == 0 && msg->tracingData[i].strAccount.size() == 0 )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L183) **call_expression** `m_vecTracingData.push_back(msg->tracingData[i])`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L187) **call_expression** `m_pClientManager->GetMaxClient()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L187) **init_declarator** `nMaxClient = m_pClientManager->GetMaxClient()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L188) **binary_expression** `i<nMaxClient`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L188) **for_statement** `for (int i=0; i<nMaxClient; ++i)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L188) **init_declarator** `i=0`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L188) **update_expression** `++i`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L190) **binary_expression** `i == pMsg->dwClient`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L190) **continue_statement** `continue;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L190) **if_statement** `if( i == pMsg->dwClient )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L192) **binary_expression** `m_pClientManager->IsOnline((DWORD) i) == true`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L192) **call_expression** `m_pClientManager->IsOnline((DWORD) i)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L192) **cast_expression** `(DWORD) i`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L192) **if_statement** `if( m_pClientManager->IsOnline((DWORD) i) == true )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L194) **call_expression** `SendClient((DWORD) i, msg)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L194) **cast_expression** `(DWORD) i`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L199) **call_expression** `reinterpret_cast <NET_UPDATE_TRACINGCHAR*> (pMsg->Buffer)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L199) **init_declarator** `* msg = reinterpret_cast <NET_UPDATE_TRACINGCHAR*> (pMsg->Buffer)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L201) **assignment_expression** `m_vecTracingData[msg->updateNum] = msg->tracingData`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L204) **call_expression** `m_pClientManager->GetMaxClient()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L204) **init_declarator** `nMaxClient = m_pClientManager->GetMaxClient()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L205) **binary_expression** `i<nMaxClient`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L205) **for_statement** `for (int i=0; i<nMaxClient; ++i)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L205) **init_declarator** `i=0`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L205) **update_expression** `++i`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L208) **binary_expression** `m_pClientManager->IsOnline((DWORD) i) == true`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L208) **call_expression** `m_pClientManager->IsOnline((DWORD) i)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L208) **cast_expression** `(DWORD) i`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L208) **if_statement** `if( m_pClientManager->IsOnline((DWORD) i) == true && m_pClientManager->GetSvrType(i) != SERVER_AGENT && m_pClientManager->GetSvrType(i) != SERVER_FIELD )`
- [L208–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L208-L209) **binary_expression** `m_pClientManager->IsOnline((DWORD) i) == true && m_pClientManager->GetSvrType(i) != SERVER_AGENT`
- [L208–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L208-L210) **binary_expression** `m_pClientManager->IsOnline((DWORD) i) == true && m_pClientManager->GetSvrType(i) != SERVER_AGENT && m_pClientManager->GetSvrType(i) != SERVER_FIELD`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L209) **binary_expression** `m_pClientManager->GetSvrType(i) != SERVER_AGENT`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L209) **call_expression** `m_pClientManager->GetSvrType(i)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L210) **binary_expression** `m_pClientManager->GetSvrType(i) != SERVER_FIELD`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L210) **call_expression** `m_pClientManager->GetSvrType(i)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L212) **call_expression** `SendClient((DWORD) i, msg)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L212) **cast_expression** `(DWORD) i`


### CSessionServer::MsgChatProcess — [L223–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L223-L258)

`void CSessionServer::MsgChatProcess(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L225) **binary_expression** `pMsg == NULL`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L225) **if_statement** `if (pMsg == NULL)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L225) **return_statement** `return;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L227) **cast_expression** `(NET_CHAT*) pMsg->Buffer`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L227) **init_declarator** `* nc = (NET_CHAT*) pMsg->Buffer`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L229) **call_expression** `CConsoleMessage::GetInstance()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L229) **call_expression** `CConsoleMessage::GetInstance()->WriteConsole(_T("<string>"))`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L229) **call_expression** `_T("<string>")`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L231) **switch_statement** `switch (nc->emType)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L233) **case_statement** `case CHAT_TYPE_NORMAL`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L234) **break_statement** `break;`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L235) **case_statement** `case CHAT_TYPE_PARTY`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L236) **break_statement** `break;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L237) **case_statement** `case CHAT_TYPE_PRIVATE`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L238) **break_statement** `break;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L239) **case_statement** `case CHAT_TYPE_GUILD`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L240) **break_statement** `break;`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L242) **case_statement** `case CHAT_TYPE_CTRL_GLOBAL2`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L243) **call_expression** `MsgSndChatCtrlGlobal2(pMsg)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L244) **break_statement** `break;`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L245) **case_statement** `case CHAT_TYPE_GLOBAL`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L246) **case_statement** `case CHAT_TYPE_CTRL_GLOBAL`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L247) **call_expression** `MsgSndChatCtrlGlobal(pMsg)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L248) **break_statement** `break;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L249) **case_statement** `default`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L250) **break_statement** `break;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L254) **binary_expression** `nc->emType == CHAT_TYPE_GLOBAL`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L254) **if_statement** `if( nc->emType == CHAT_TYPE_GLOBAL )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L256) **assignment_expression** `test = 0`


### CSessionServer::MsgSndChatCtrlGlobal — [L261–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L261-L285)

`void CSessionServer::MsgSndChatCtrlGlobal(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L263) **binary_expression** `pMsg == NULL`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L263) **if_statement** `if (pMsg == NULL)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L263) **return_statement** `return;`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L265) **call_expression** `CConsoleMessage::GetInstance()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L265) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"))`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L265) **call_expression** `_T("<string>")`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L267) **call_expression** `reinterpret_cast<NET_CHAT_CTRL*> (pMsg->Buffer)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L267) **init_declarator** `* ncc = reinterpret_cast<NET_CHAT_CTRL*> (pMsg->Buffer)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L270) **call_expression** `m_pClientManager->FindServer(ncc->szServerIP, ncc->nServicePort)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L270) **init_declarator** `dwClient = m_pClientManager->FindServer(ncc->szServerIP, ncc->nServicePort)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L271) **binary_expression** `dwClient == NET_ERROR`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L271) **if_statement** `if (dwClient == NET_ERROR) // 해당 서버를 찾지 못함`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L273) **call_expression** `CConsoleMessage::GetInstance()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L273) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L274) **return_statement** `return;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L279) **assignment_expression** `nc.nmg.nType = NET_MSG_CHAT`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L280) **assignment_expression** `nc.emType = CHAT_TYPE_GLOBAL`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L281) **binary_expression** `GLOBAL_CHAT_MSG_SIZE+1`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L281) **call_expression** `::StringCchCopy(nc.szChatMsg, GLOBAL_CHAT_MSG_SIZE+1, ncc->szChatMsg)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L282) **call_expression** `SendClient(dwClient , &nc)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L284) **call_expression** `CConsoleMessage::GetInstance()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L284) **call_expression** `CConsoleMessage::GetInstance()->Write(nc.szChatMsg)`


### CSessionServer::MsgSndChatCtrlGlobal2 — [L288–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L288-L312)

`void CSessionServer::MsgSndChatCtrlGlobal2(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L290) **binary_expression** `pMsg == NULL`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L290) **if_statement** `if (pMsg == NULL)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L290) **return_statement** `return;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L292) **call_expression** `CConsoleMessage::GetInstance()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L292) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"))`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L292) **call_expression** `_T("<string>")`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L294) **call_expression** `reinterpret_cast <NET_CHAT_CTRL2*> (pMsg->Buffer)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L294) **init_declarator** `* ncc = reinterpret_cast <NET_CHAT_CTRL2*> (pMsg->Buffer)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L297) **call_expression** `m_pClientManager->FindServer(NET_SERVER_AGENT, ncc->nSvrGrp, 0, 0)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L297) **init_declarator** `dwClient = m_pClientManager->FindServer(NET_SERVER_AGENT, ncc->nSvrGrp, 0, 0)`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L298) **binary_expression** `dwClient == NET_ERROR`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L298) **if_statement** `if (dwClient == NET_ERROR) // 해당 서버를 찾지 못함`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L300) **call_expression** `CConsoleMessage::GetInstance()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L300) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"))`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L300) **call_expression** `_T("<string>")`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L301) **return_statement** `return;`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L306) **assignment_expression** `nc.nmg.nType = NET_MSG_CHAT`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L307) **assignment_expression** `nc.emType = CHAT_TYPE_GLOBAL`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L308) **binary_expression** `GLOBAL_CHAT_MSG_SIZE+1`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L308) **call_expression** `::StringCchCopy(nc.szChatMsg, GLOBAL_CHAT_MSG_SIZE+1, ncc->szChatMsg)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L309) **call_expression** `SendClient(dwClient , &nc)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L311) **call_expression** `CConsoleMessage::GetInstance()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L311) **call_expression** `CConsoleMessage::GetInstance()->Write(nc.szChatMsg)`


### CSessionServer::MsgSndSvrInfoReset — [L314–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L314-L320)

`void CSessionServer::MsgSndSvrInfoReset(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L317) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L317) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L318) **assignment_expression** `nmg.nType = NET_MSG_SND_SVR_INFO_RESET`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L319) **call_expression** `SendClient(dwClient, &nmg)`


### CSessionServer::MsgSndCurSvrInfo — [L323–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L323-L355)

`void CSessionServer::MsgSndCurSvrInfo(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L333) **assignment_expression** `m_dwLoginServerID = dwClient`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L336) **assignment_expression** `ncil.nmg.nType = NET_MSG_SND_SVR_INFO`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L338) **binary_expression** `nGroup < MAX_SERVER_GROUP`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L338) **for_statement** `for (int nGroup=0; nGroup < MAX_SERVER_GROUP; ++nGroup)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L338) **init_declarator** `nGroup=0`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L338) **update_expression** `++nGroup`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L340) **binary_expression** `nChannel < MAX_CHANNEL_NUMBER`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L340) **for_statement** `for (int nChannel=0; nChannel < MAX_CHANNEL_NUMBER; ++nChannel)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L340) **init_declarator** `nChannel=0`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L340) **update_expression** `++nChannel`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L342) **binary_expression** `m_sServerChannel[nGroup][nChannel].nServerMaxClient > 0`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L342) **if_statement** `if (m_sServerChannel[nGroup][nChannel].nServerMaxClient > 0)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L344) **assignment_expression** `ncil.gscil = m_sServerChannel[nGroup][nChannel]`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L345) **assignment_expression** `ncil.gscil.nServerNumber = nChannel`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L347) **call_expression** `SendClient(dwClient, &ncil)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L349) **call_expression** `CConsoleMessage::GetInstance()`
- [L349–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L349-L351) **call_expression** `CConsoleMessage::GetInstance()->WriteConsole( _T("<string>"), m_sServerChannel[nGroup][nChannel].szServerIP )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L350) **call_expression** `_T("<string>")`


### CSessionServer::MsgSndChatGlobal — [L357–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L357-L377)

`void CSessionServer::MsgSndChatGlobal(char* szChatMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L359) **binary_expression** `szChatMsg == NULL`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L359) **if_statement** `if (szChatMsg == NULL)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L359) **return_statement** `return;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L362) **assignment_expression** `nc.nmg.nType = NET_MSG_CHAT`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L363) **assignment_expression** `nc.emType = CHAT_TYPE_GLOBAL`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L364) **binary_expression** `CHAT_MSG_SIZE+1`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L364) **call_expression** `::StringCchCopy(nc.szChatMsg, CHAT_MSG_SIZE+1, szChatMsg)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L366) **call_expression** `m_pClientManager->GetMaxClient()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L366) **init_declarator** `nMaxClient = m_pClientManager->GetMaxClient()`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L368) **binary_expression** `i<nMaxClient`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L368) **for_statement** `for (int i=0; i<nMaxClient; ++i)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L368) **init_declarator** `i=0`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L368) **update_expression** `++i`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L371) **binary_expression** `m_pClientManager->IsOnline((DWORD) i) == true`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L371) **call_expression** `m_pClientManager->IsOnline((DWORD) i)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L371) **cast_expression** `(DWORD) i`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L371) **if_statement** `if ((m_pClientManager->IsOnline((DWORD) i) == true) && (m_pClientManager->IsGameServer((DWORD) i) == true))`
- [L371–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L371-L372) **binary_expression** `(m_pClientManager->IsOnline((DWORD) i) == true) && (m_pClientManager->IsGameServer((DWORD) i) == true)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L372) **binary_expression** `m_pClientManager->IsGameServer((DWORD) i) == true`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L372) **call_expression** `m_pClientManager->IsGameServer((DWORD) i)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L372) **cast_expression** `(DWORD) i`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L374) **call_expression** `SendClient((DWORD) i, &nc)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L374) **cast_expression** `(DWORD) i`


### CSessionServer::MsgSndAllSvrInfo — [L380–435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L380-L435)

`void CSessionServer::MsgSndAllSvrInfo(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L382) **binary_expression** `pMsg == NULL`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L382) **if_statement** `if (pMsg == NULL)`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L382) **return_statement** `return;`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L384) **init_declarator** `dwClient = pMsg->dwClient`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L385) **call_expression** `m_pClientManager->GetMaxClient()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L385) **init_declarator** `nMax = m_pClientManager->GetMaxClient()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L389) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L389) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L390) **assignment_expression** `nmg.nType = NET_MSG_SND_ALL_SVR_INFO_S`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L391) **call_expression** `SendClient(dwClient, &nmg)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L395) **init_declarator** `nSize = sizeof(NET_SERVER_INFO)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L395) **sizeof_expression** `sizeof(NET_SERVER_INFO)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L397) **binary_expression** `dwSvr<(DWORD) nMax`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L397) **cast_expression** `(DWORD) nMax`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L397) **for_statement** `for (DWORD dwSvr=0; dwSvr<(DWORD) nMax; ++dwSvr)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L397) **init_declarator** `dwSvr=0`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L397) **update_expression** `++dwSvr`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L399) **binary_expression** `m_pClientManager->IsOnline(dwSvr) == true`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L399) **call_expression** `m_pClientManager->IsOnline(dwSvr)`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L399) **if_statement** `if (m_pClientManager->IsOnline(dwSvr) == true)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L401) **call_expression** `memset(&nsi, 0, nSize)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L402) **assignment_expression** `nsi.nmg.dwSize = nSize`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L403) **assignment_expression** `nsi.nmg.nType = NET_MSG_SND_ALL_SVR_INFO`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L404) **assignment_expression** `nsi.gsi = m_pClientManager->GetSvrInfo(dwSvr)`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L404) **call_expression** `m_pClientManager->GetSvrInfo(dwSvr)`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L405) **call_expression** `SendClient(dwClient, &nsi)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L407) **call_expression** `CConsoleMessage::GetInstance()`
- [L407–411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L407-L411) **call_expression** `CConsoleMessage::GetInstance()->WriteConsole( _T("<string>"), nsi.gsi.szServerIP, nsi.gsi.nControlPort, nsi.gsi.nServerType )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L408) **call_expression** `_T("<string>")`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L416) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L416) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L417) **assignment_expression** `nmg.nType = NET_MSG_SND_ALL_SVR_INFO_E`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L418) **call_expression** `SendClient(dwClient, &nmg)`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L421) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L421) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L421) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L423) **binary_expression** `m_pClientManager->IsOnline(dwClient) == true`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L423) **call_expression** `m_pClientManager->IsOnline(dwClient)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L423) **if_statement** `if( m_pClientManager->IsOnline(dwClient) == true )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L428) **assignment_expression** `i = 0`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L428) **binary_expression** `i < m_vecTracingData.size()`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L428) **call_expression** `m_vecTracingData.size()`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L428) **for_statement** `for( i = 0; i < m_vecTracingData.size(); i++ )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L428) **update_expression** `i++`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L430) **assignment_expression** `msg.tracingData[i] = m_vecTracingData[i]`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L432) **call_expression** `SendClient(dwClient, &msg)`


### CSessionServer::SetSvrInfo — [L448–479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L448-L479)

`void CSessionServer::SetSvrInfo(DWORD dwClient, G_SERVER_INFO *gsi)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L450) **binary_expression** `gsi == NULL`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L450) **if_statement** `if (gsi == NULL)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L450) **return_statement** `return;`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L452) **init_declarator** `nServerGroup = gsi->nServerGroup`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L453) **init_declarator** `nServerChannelNumber = gsi->nServerChannelNumber`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L454) **init_declarator** `nPort = gsi->nServicePort`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L456) **binary_expression** `gsi->nServerType == SERVER_AGENT`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L456) **if_statement** `if (gsi->nServerType == SERVER_AGENT)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L458) **binary_expression** `nChannel < nServerChannelNumber`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L458) **for_statement** `for (int nChannel=0; nChannel < nServerChannelNumber; ++nChannel)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L458) **init_declarator** `nChannel=0`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L458) **update_expression** `++nChannel`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L460) **binary_expression** `MAX_IP_LENGTH+1`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L460) **call_expression** `::StringCchCopy(m_sServerChannel[nServerGroup][nChannel].szServerIP, MAX_IP_LENGTH+1, gsi->szServerIP)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L461) **assignment_expression** `m_sServerChannel[nServerGroup][nChannel].nServicePort = nPort`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L462) **assignment_expression** `m_sServerChannel[nServerGroup][nChannel].nServerGroup = nServerGroup`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L463) **assignment_expression** `m_sServerChannel[nServerGroup][nChannel].nServerNumber = nChannel`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L464) **assignment_expression** `m_sServerChannel[nServerGroup][nChannel].nServerCurrentClient = gsi->nServerCurrentClient`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L465) **assignment_expression** `m_sServerChannel[nServerGroup][nChannel].nServerMaxClient = gsi->nServerChannellMaxClient`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L466) **assignment_expression** `m_sServerChannel[nServerGroup][nChannel].bPK = gsi->bPk`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L470) **call_expression** `m_pClientManager->SetSvrInfo(dwClient, gsi)`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L472) **call_expression** `CConsoleMessage::GetInstance()`
- [L472–478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L472-L478) **call_expression** `CConsoleMessage::GetInstance()->WriteConsole( _T("<string>"), gsi->szServerIP, gsi->nServicePort, gsi->nServerChannellMaxClient, gsi->nServerCurrentClient, gsi->nServerType )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L473) **call_expression** `_T("<string>")`


### CSessionServer::MsgServerInfo — [L483–537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L483-L537)

`void CSessionServer::MsgServerInfo(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L485) **binary_expression** `pMsg == NULL`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L485) **if_statement** `if (pMsg == NULL)`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L485) **return_statement** `return;`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L487) **call_expression** `reinterpret_cast <NET_SERVER_INFO*> (pMsg->Buffer)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L487) **init_declarator** `* nsi = reinterpret_cast <NET_SERVER_INFO*> (pMsg->Buffer)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L488) **call_expression** `SetSvrInfo(pMsg->dwClient, &nsi->gsi)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L491) **call_expression** `MsgSndCurSvrInfoToAll()`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L494) **binary_expression** `nsi->gsi.nServerType == NET_SERVER_FIELD`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L494) **if_statement** `if (nsi->gsi.nServerType == NET_SERVER_FIELD)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L496) **binary_expression** `i < m_pClientManager->GetMaxClient()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L496) **call_expression** `m_pClientManager->GetMaxClient()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L496) **for_statement** `for (int i=0; i < m_pClientManager->GetMaxClient(); ++i)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L496) **init_declarator** `i=0`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L496) **update_expression** `++i`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L499) **binary_expression** `m_pClientManager->IsOnline(i) == true`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L499) **call_expression** `m_pClientManager->IsOnline(i)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L499) **if_statement** `if (m_pClientManager->IsOnline(i) == true && m_pClientManager->GetSvrType(i) == SERVER_AGENT && m_pClientManager->GetSvrGrp(i) == nsi->gsi.nServerGroup && m_pClientManager->GetSvrNum(i) == nsi->gsi.nServerNumber)`
- [L499–500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L499-L500) **binary_expression** `m_pClientManager->IsOnline(i) == true && m_pClientManager->GetSvrType(i) == SERVER_AGENT`
- [L499–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L499-L501) **binary_expression** `m_pClientManager->IsOnline(i) == true && m_pClientManager->GetSvrType(i) == SERVER_AGENT && m_pClientManager->GetSvrGrp(i) == nsi->gsi.nServerGroup`
- [L499–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L499-L502) **binary_expression** `m_pClientManager->IsOnline(i) == true && m_pClientManager->GetSvrType(i) == SERVER_AGENT && m_pClientManager->GetSvrGrp(i) == nsi->gsi.nServerGroup && m_pClientManager->GetSvrNum(i) == nsi->gsi.nServerNumber`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L500) **binary_expression** `m_pClientManager->GetSvrType(i) == SERVER_AGENT`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L500) **call_expression** `m_pClientManager->GetSvrType(i)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L501) **binary_expression** `m_pClientManager->GetSvrGrp(i) == nsi->gsi.nServerGroup`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L501) **call_expression** `m_pClientManager->GetSvrGrp(i)`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L502) **binary_expression** `m_pClientManager->GetSvrNum(i) == nsi->gsi.nServerNumber`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L502) **call_expression** `m_pClientManager->GetSvrNum(i)`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L506) **call_expression** `SendClient(i, &nrf)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L507) **call_expression** `CConsoleMessage::GetInstance()`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L507) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"))`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L507) **call_expression** `_T("<string>")`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L513) **binary_expression** `nsi->gsi.nServerType == NET_SERVER_AGENT`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L513) **if_statement** `if (nsi->gsi.nServerType == NET_SERVER_AGENT)`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L515) **init_declarator** `dwClient = pMsg->dwClient`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L516) **binary_expression** `m_pClientManager->IsOnline(dwClient) == true`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L516) **call_expression** `m_pClientManager->IsOnline(dwClient)`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L516) **if_statement** `if ( m_pClientManager->IsOnline(dwClient) == true )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L518) **call_expression** `MsgSndEncryptKey( dwClient )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L522) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L522) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L522) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L524) **init_declarator** `dwClient = pMsg->dwClient`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L525) **binary_expression** `m_pClientManager->IsOnline(dwClient) == true`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L525) **call_expression** `m_pClientManager->IsOnline(dwClient)`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L525) **if_statement** `if( m_pClientManager->IsOnline(dwClient) == true )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L530) **assignment_expression** `i = 0`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L530) **binary_expression** `i < m_vecTracingData.size()`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L530) **call_expression** `m_vecTracingData.size()`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L530) **for_statement** `for( i = 0; i < m_vecTracingData.size(); i++ )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L530) **update_expression** `i++`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L532) **assignment_expression** `msg.tracingData[i] = m_vecTracingData[i]`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L534) **call_expression** `SendClient(dwClient, &msg)`


### CSessionServer::MsgEncryptKey — [L539–556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L539-L556)

`void CSessionServer::MsgEncryptKey(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L541) **binary_expression** `pMsg == NULL`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L541) **if_statement** `if (pMsg == NULL)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L541) **return_statement** `return;`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L543) **call_expression** `reinterpret_cast <NET_ENCRYPT_KEY*> (pMsg->Buffer)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L543) **init_declarator** `* nmg = reinterpret_cast <NET_ENCRYPT_KEY*> (pMsg->Buffer)`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L545) **binary_expression** `ENCRYPT_KEY+1`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L545) **call_expression** `::StringCchCopy( m_szEncrypt, ENCRYPT_KEY+1, nmg->szEncryptKey )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L548) **binary_expression** `dwClient < (DWORD) m_pClientManager->GetMaxClient()`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L548) **call_expression** `m_pClientManager->GetMaxClient()`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L548) **cast_expression** `(DWORD) m_pClientManager->GetMaxClient()`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L548) **for_statement** `for (DWORD dwClient=0; dwClient < (DWORD) m_pClientManager->GetMaxClient(); ++dwClient)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L548) **init_declarator** `dwClient=0`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L548) **update_expression** `++dwClient`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L550) **binary_expression** `m_pClientManager->IsOnline(dwClient) == true`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L550) **call_expression** `m_pClientManager->IsOnline(dwClient)`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L550) **if_statement** `if (m_pClientManager->IsOnline(dwClient) == true && m_pClientManager->GetSvrType(dwClient) == NET_SERVER_AGENT)`
- [L550–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L550-L551) **binary_expression** `m_pClientManager->IsOnline(dwClient) == true && m_pClientManager->GetSvrType(dwClient) == NET_SERVER_AGENT`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L551) **binary_expression** `m_pClientManager->GetSvrType(dwClient) == NET_SERVER_AGENT`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L551) **call_expression** `m_pClientManager->GetSvrType(dwClient)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L553) **call_expression** `MsgSndEncryptKey( dwClient )`


### CSessionServer::MsgSndEncryptKey — [L558–563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L558-L563)

`void CSessionServer::MsgSndEncryptKey( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L561) **binary_expression** `ENCRYPT_KEY+1`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L561) **call_expression** `::StringCchCopy(nmg.szEncryptKey, ENCRYPT_KEY+1, m_szEncrypt )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L562) **call_expression** `SendClient(dwClient, &nmg)`


### CSessionServer::MsgSndCurSvrInfoToAll — [L568–579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L568-L579)

`void CSessionServer::MsgSndCurSvrInfoToAll(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L570) **binary_expression** `dwClient < (DWORD) m_pClientManager->GetMaxClient()`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L570) **call_expression** `m_pClientManager->GetMaxClient()`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L570) **cast_expression** `(DWORD) m_pClientManager->GetMaxClient()`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L570) **for_statement** `for (DWORD dwClient=0; dwClient < (DWORD) m_pClientManager->GetMaxClient(); ++dwClient)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L570) **init_declarator** `dwClient=0`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L570) **update_expression** `++dwClient`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L572) **binary_expression** `m_pClientManager->IsOnline(dwClient) == true`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L572) **call_expression** `m_pClientManager->IsOnline(dwClient)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L572) **if_statement** `if (m_pClientManager->IsOnline(dwClient) == true && m_pClientManager->GetSvrType(dwClient) != NET_SERVER_FIELD)`
- [L572–573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L572-L573) **binary_expression** `m_pClientManager->IsOnline(dwClient) == true && m_pClientManager->GetSvrType(dwClient) != NET_SERVER_FIELD`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L573) **binary_expression** `m_pClientManager->GetSvrType(dwClient) != NET_SERVER_FIELD`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L573) **call_expression** `m_pClientManager->GetSvrType(dwClient)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L575) **call_expression** `MsgSndSvrInfoReset(dwClient)`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L576) **call_expression** `MsgSndCurSvrInfo(dwClient)`


### CSessionServer::MsgServerCurInfo — [L583–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L583-L589)

`void CSessionServer::MsgServerCurInfo(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L585) **binary_expression** `pMsg == NULL`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L585) **if_statement** `if (pMsg == NULL)`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L585) **return_statement** `return;`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L587) **call_expression** `reinterpret_cast <NET_SERVER_CUR_INFO*> (pMsg->Buffer)`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L587) **init_declarator** `* nsci = reinterpret_cast <NET_SERVER_CUR_INFO*> (pMsg->Buffer)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L588) **call_expression** `m_pClientManager->SetSvrCurInfo(pMsg->dwClient, &nsci->gsci)`


### CSessionServer::MsgServerChannelInfo — [L593–599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L593-L599)

`void CSessionServer::MsgServerChannelInfo(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L595) **binary_expression** `pMsg == NULL`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L595) **if_statement** `if (pMsg == NULL)`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L595) **return_statement** `return;`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L597) **call_expression** `reinterpret_cast <NET_SERVER_CHANNEL_INFO*> (pMsg->Buffer)`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L597) **init_declarator** `* pNsci = reinterpret_cast <NET_SERVER_CHANNEL_INFO*> (pMsg->Buffer)`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L598) **call_expression** `SetChannelInfo(pNsci)`


### CSessionServer::SetChannelInfo — [L601–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L601-L654)

`void CSessionServer::SetChannelInfo(NET_SERVER_CHANNEL_INFO* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L603) **binary_expression** `pMsg == NULL`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L603) **if_statement** `if (pMsg == NULL)`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L603) **return_statement** `return;`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L605) **init_declarator** `nServerGroup = pMsg->nServerGroup`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L606) **init_declarator** `nChannel = pMsg->nChannel`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L607) **init_declarator** `nChannelCurrentUser = pMsg->nChannelCurrentUser`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L608) **init_declarator** `nChannelMaxUser = pMsg->nChannelMaxUser`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L609) **init_declarator** `bPk = pMsg->bPk`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L611) **binary_expression** `nChannel < 0`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L611) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L611) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER \|\| nServerGroup < 0`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L611) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER \|\| nServerGroup < 0 \|\| nServerGroup >= MAX_SERVER_GROUP`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L611) **binary_expression** `nChannel >= MAX_CHANNEL_NUMBER`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L611) **binary_expression** `nServerGroup < 0`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L611) **binary_expression** `nServerGroup >= MAX_SERVER_GROUP`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L611) **if_statement** `if (nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER \|\| nServerGroup < 0 \|\| nServerGroup >= MAX_SERVER_GROUP)`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L613) **return_statement** `return;`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L617) **assignment_expression** `m_sServerChannel[nServerGroup][nChannel].nServerCurrentClient = nChannelCurrentUser`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L618) **assignment_expression** `m_sServerChannel[nServerGroup][nChannel].nServerMaxClient = nChannelMaxUser`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L619) **assignment_expression** `m_sServerChannel[nServerGroup][nChannel].bPK = bPk`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L621) **binary_expression** `m_dwLoginServerID != -1`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L621) **if_statement** `if( m_dwLoginServerID != -1 )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L623) **binary_expression** `(float)nChannelMaxUser * 0.95f`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L623) **binary_expression** `(float)nChannelMaxUser * 0.95f < (float)nChannelCurrentUser`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L623) **cast_expression** `(float)nChannelCurrentUser`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L623) **cast_expression** `(float)nChannelMaxUser`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L623) **if_statement** `if( (float)nChannelMaxUser * 0.95f < (float)nChannelCurrentUser )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L625) **binary_expression** `m_bServerChannelFull[nServerGroup][nChannel] == FALSE`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L625) **if_statement** `if( m_bServerChannelFull[nServerGroup][nChannel] == FALSE )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L627) **assignment_expression** `m_bServerChannelFull[nServerGroup][nChannel] = TRUE`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L630) **assignment_expression** `nmg.nServerGroup = nServerGroup`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L631) **assignment_expression** `nmg.nChannel = nChannel`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L632) **assignment_expression** `nmg.bChannelFull = TRUE`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L633) **assignment_expression** `nmg.nChannelCurrentUser = nChannelCurrentUser`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L635) **call_expression** `SendClient(m_dwLoginServerID, &nmg)`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L639) **binary_expression** `m_bServerChannelFull[nServerGroup][nChannel] == TRUE`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L639) **if_statement** `if( m_bServerChannelFull[nServerGroup][nChannel] == TRUE )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L641) **assignment_expression** `m_bServerChannelFull[nServerGroup][nChannel] = FALSE`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L644) **assignment_expression** `nmg.nServerGroup = nServerGroup`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L645) **assignment_expression** `nmg.nChannel = nChannel`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L646) **assignment_expression** `nmg.bChannelFull = FALSE`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L647) **assignment_expression** `nmg.nChannelCurrentUser = nChannelCurrentUser`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L649) **call_expression** `SendClient(m_dwLoginServerID, &nmg)`


### CSessionServer::MsgReqAllSvrFullInfo — [L656–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L656-L665)

`void CSessionServer::MsgReqAllSvrFullInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L658) **binary_expression** `i<m_pClientManager->GetMaxClient()`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L658) **call_expression** `m_pClientManager->GetMaxClient()`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L658) **for_statement** `for (int i=0; i<m_pClientManager->GetMaxClient(); ++i)`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L658) **init_declarator** `i=0`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L658) **update_expression** `++i`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L660) **binary_expression** `m_pClientManager->IsOnline(i) == true`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L660) **call_expression** `m_pClientManager->IsOnline(i)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L660) **if_statement** `if (m_pClientManager->IsOnline(i) == true)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L662) **call_expression** `MsgReqSvrFullInfo(i)`


### CSessionServer::MsgReqSvrFullInfo — [L667–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L667-L673)

`void CSessionServer::MsgReqSvrFullInfo(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L670) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L670) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L671) **assignment_expression** `nmg.nType = NET_MSG_REQ_FULL_SVR_INFO`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L672) **call_expression** `SendClient(dwClient, &nmg)`


### CSessionServer::MsgReqAllSvrCurInfo — [L675–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L675-L684)

`void CSessionServer::MsgReqAllSvrCurInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L677) **binary_expression** `i<m_pClientManager->GetMaxClient()`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L677) **call_expression** `m_pClientManager->GetMaxClient()`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L677) **for_statement** `for (int i=0; i<m_pClientManager->GetMaxClient(); ++i)`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L677) **init_declarator** `i=0`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L677) **update_expression** `++i`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L679) **binary_expression** `m_pClientManager->IsOnline(i) == true`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L679) **call_expression** `m_pClientManager->IsOnline(i)`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L679) **if_statement** `if (m_pClientManager->IsOnline(i) == true)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L681) **call_expression** `MsgReqSvrCurInfo(i)`


### CSessionServer::MsgReqSvrCurInfo — [L686–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L686-L692)

`void CSessionServer::MsgReqSvrCurInfo(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L689) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC)`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L689) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L690) **assignment_expression** `nmg.nType = NET_MSG_REQ_CUR_STATE`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L691) **call_expression** `SendClient(dwClient, &nmg)`


### CSessionServer::MsgGameJoinOK — [L695–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L695-L698)

`void CSessionServer::MsgGameJoinOK(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CSessionServer::MsgChaDecrease — [L701–705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L701-L705)

`int CSessionServer::MsgChaDecrease(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L704) **return_statement** `return NET_OK;`


### CSessionServer::MsgTestChaDecrease — [L708–712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L708-L712)

`int CSessionServer::MsgTestChaDecrease(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L711) **return_statement** `return NET_OK;`


### CSessionServer::DaumMsgChaDecrease — [L715–719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L715-L719)

`int CSessionServer::DaumMsgChaDecrease(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L718) **return_statement** `return NET_OK;`


### CSessionServer::DaumMsgTestChaDecrease — [L722–726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L722-L726)

`int CSessionServer::DaumMsgTestChaDecrease(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L725) **return_statement** `return NET_OK;`


### CSessionServer::MsgChaIncrease — [L729–733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L729-L733)

`int CSessionServer::MsgChaIncrease(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L732) **return_statement** `return NET_OK;`


### CSessionServer::MsgTestChaIncrease — [L736–739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L736-L739)

`int CSessionServer::MsgTestChaIncrease (MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L738) **return_statement** `return NET_OK;`


### CSessionServer::DaumMsgChaIncrease — [L742–745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L742-L745)

`int CSessionServer::DaumMsgChaIncrease (MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L744) **return_statement** `return NET_OK;`


### CSessionServer::DaumMsgTestChaIncrease — [L748–751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L748-L751)

`int CSessionServer::DaumMsgTestChaIncrease (MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L750) **return_statement** `return NET_OK;`


### CSessionServer::MsgSvrCmdProcess — [L753–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L753-L784)

`void CSessionServer::MsgSvrCmdProcess(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L755) **binary_expression** `pMsg == NULL`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L755) **if_statement** `if (pMsg == NULL)`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L755) **return_statement** `return;`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L757) **cast_expression** `(NET_SVR_CMD_CHANGE_STATE*) pMsg->Buffer`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L757) **init_declarator** `* pTemp = (NET_SVR_CMD_CHANGE_STATE*) pMsg->Buffer`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L758) **call_expression** `FindServer(pTemp->nSvrType, pTemp->nSvrGrp, pTemp->nSvrNum, pTemp->nSvrField)`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L758) **init_declarator** `nClient = FindServer(pTemp->nSvrType, pTemp->nSvrGrp, pTemp->nSvrNum, pTemp->nSvrField)`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L759) **call_expression** `CConsoleMessage::GetInstance()`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L759) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nClient)`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L760) **binary_expression** `nClient != NET_ERROR`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L760) **if_statement** `if (nClient != NET_ERROR)`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L762) **switch_statement** `switch(pTemp->nCmdType)`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L764) **case_statement** `case NET_MSG_SVR_PAUSE`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L765) **call_expression** `CConsoleMessage::GetInstance()`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L765) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nClient)`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L766) **call_expression** `MsgSndServerStateChange(nClient, NET_MSG_SVR_PAUSE)`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L767) **break_statement** `break;`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L768) **case_statement** `case NET_MSG_SVR_RESUME`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L769) **call_expression** `CConsoleMessage::GetInstance()`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L769) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nClient)`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L770) **call_expression** `MsgSndServerStateChange(nClient, NET_MSG_SVR_RESUME)`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L771) **break_statement** `break;`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L772) **case_statement** `case NET_MSG_SVR_RESTART`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L773) **call_expression** `CConsoleMessage::GetInstance()`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L773) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nClient)`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L774) **call_expression** `MsgSndServerStateChange(nClient, NET_MSG_SVR_RESTART)`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L775) **break_statement** `break;`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L776) **case_statement** `case NET_MSG_SVR_STOP`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L777) **call_expression** `CConsoleMessage::GetInstance()`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L777) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nClient)`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L778) **call_expression** `MsgSndServerStateChange(nClient, NET_MSG_SVR_STOP)`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L779) **break_statement** `break;`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L780) **case_statement** `default`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L781) **break_statement** `break;`


## Call-name cross-reference candidates
- [`FindServer`](../../symbols/dc.md#sym-dc977d3775b82622e51a73d6e87ed5c5d04fbd3d): [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L270), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L297), [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L758)
- [`GetClientIP`](../../symbols/26.md#sym-26595b18e5ce68b67297ea2233e227d878fc774d): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L122)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L98), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L144), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L155), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L160), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L229), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L265), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L273), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L284), [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L292), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L300), [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L311), [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L349), [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L407), [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L472), [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L507), [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L759), [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L765), [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L769), [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L773), [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L777)
- [`GetMaxClient`](../../symbols/4b.md#sym-4b834d6a5964470fa5c629ea16d86771a3e160a2): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L117), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L133), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L187), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L204), [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L366), [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L385), [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L496), [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L548), [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L570), [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L658), [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L677)
- [`GetSvrField`](../../symbols/25.md#sym-25eedb6d6bbbf1457fa09f46a2e4c46b8874273b): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L142)
- [`GetSvrGrp`](../../symbols/a4.md#sym-a4c26f1c100a2dfb3498ee6f125087b8319fadc1): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L140), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L151), [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L501)
- [`GetSvrInfo`](../../symbols/6b.md#sym-6bf628e337a0ef5422b5a03716ff789cab5b85b9): [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L404)
- [`GetSvrNum`](../../symbols/03.md#sym-0300de8c15ca9268dd6c1663ef526d140965e06e): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L141), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L152), [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L502)
- [`GetSvrServicePort`](../../symbols/7e.md#sym-7e550e5653908664307adcfeb368ab730e5e42ab): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L123)
- [`GetSvrType`](../../symbols/e5.md#sym-e59236e7b6f8f2d8337de837b4f97c6f12d822f0): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L153), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L209), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L210), [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L500), [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L551), [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L573)
- [`IsGameServer`](../../symbols/d5.md#sym-d52f372b8fbb304e995ec673875d63af4ba35c86): [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L372)
- [`IsOnline`](../../symbols/08.md#sym-08e225df254df31e8be672c4f626bacc0c758485): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L121), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L139), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L150), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L192), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L208), [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L371), [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L399), [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L423), [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L499), [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L516), [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L525), [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L550), [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L572), [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L660), [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L679)
- [`ListSave`](../../symbols/5c.md#sym-5c96186588b9443b4be88e37848c961922a397ae): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L98)
- [`MsgChatProcess`](../../symbols/36.md#sym-36d60d84aad2816e426fd07b1ef9e7919ea85e01): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L63)
- [`MsgEncryptKey`](../../symbols/9d.md#sym-9d05d290445bc6511859913ec17e8c8a6f5c222f): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L69)
- [`MsgGameJoinOK`](../../symbols/63.md#sym-630e72c80b8c2c276a8e7dacb683322543b7d66b): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L59)
- [`MsgReqSvrCurInfo`](../../symbols/65.md#sym-65c8d987083f45ddfdaf2844a313941e5fd86b53): [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L681)
- [`MsgReqSvrFullInfo`](../../symbols/d8.md#sym-d88c8829854aae687cdf75fc3a26cbe303b81a06): [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L662)
- [`MsgServerBroadCastIPFilterBlockAdd`](../../symbols/99.md#sym-99fd41ce8c112eac3885c358c61315550e5ece3a): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L82)
- [`MsgServerBroadCastIPFilterBlockDel`](../../symbols/fd.md#sym-fd806273ba872efd6d27bcf045622a0242587194): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L86)
- [`MsgServerBroadCastIPFilterKnownAdd`](../../symbols/de.md#sym-de904c987b71e75ec9da54e20bb2fb8e22f47663): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L90)
- [`MsgServerBroadCastIPFilterKnownDel`](../../symbols/f0.md#sym-f0bd44d0bc2a62219559ddbb4ab44918d56368d5): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L94)
- [`MsgServerChannelInfo`](../../symbols/f7.md#sym-f7d49495ed19022c24ad68e8f03887dc6dbbbcf0): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L55)
- [`MsgServerCurInfo`](../../symbols/05.md#sym-05bd886b8d3c4017d58e0eaf13c254e968d1f305): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L51)
- [`MsgServerHeartbeatAnswer`](../../symbols/29.md#sym-296204a0b72cea476ab075813fc3d3953c13c42f): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L35)
- [`MsgServerInfo`](../../symbols/ee.md#sym-ee60e1547fd6aadd98b2b74013a62a45f8f7177e): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L39)
- [`MsgSndAllSvrInfo`](../../symbols/8d.md#sym-8dd4540daea4f455aeaabec5bc0dc9d35521d823): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L43)
- [`MsgSndChatCtrlGlobal`](../../symbols/43.md#sym-43e28898e78b8041c46f1f5997bd8368396a1396): [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L247)
- [`MsgSndChatCtrlGlobal2`](../../symbols/25.md#sym-25cf3672a3bb9a14950d240948764d9350bf8540): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L243)
- [`MsgSndCurSvrInfo`](../../symbols/04.md#sym-047477da350cc6dd3e8bac31f335e356e15c2bca): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L47), [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L576)
- [`MsgSndCurSvrInfoToAll`](../../symbols/03.md#sym-0364600140fd7e2110785c12751318075d6d684b): [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L491)
- [`MsgSndEncryptKey`](../../symbols/9e.md#sym-9ea6aa9f98fe53ccb20426d549ccd971ee32c00b): [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L518), [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L553)
- [`MsgSndServerStateChange`](../../symbols/ac.md#sym-ac8245630333a2b5cd3130f1d995c9f8793aec49): [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L766), [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L770), [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L774), [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L778)
- [`MsgSndSvrInfoReset`](../../symbols/39.md#sym-39472ddb42bf7e021feae22717de32d723e6a392): [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L575)
- [`MsgSvrCmdProcess`](../../symbols/7b.md#sym-7b75271971f6e52eb6e345648f385fcb7468dced): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L66)
- [`MsgTracingChar`](../../symbols/90.md#sym-90b93c2718aaf1c8d177f7a7c01a99436cc398f9): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L74), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L77)
- [`SendClient`](../../symbols/97.md#sym-97a09109a9f0dd60ee7ec7a57a29a782cbf9338d): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L112), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L168), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L194), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L212), [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L282), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L309), [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L319), [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L347), [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L374), [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L391), [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L405), [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L418), [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L432), [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L506), [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L534), [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L562), [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L635), [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L649), [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L672), [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L691)
- [`SetChannelInfo`](../../symbols/87.md#sym-87b52428ec13909fba171e6bbf8ae0bc13e0f5bc): [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L598)
- [`SetHeartBeat`](../../symbols/58.md#sym-588a051f28f16cef69ad5602fdb2d3befbff09e3): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L31)
- [`SetSvrCurInfo`](../../symbols/64.md#sym-641680f57f6018b609830c271a43bf46120539ab): [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L588)
- [`SetSvrInfo`](../../symbols/33.md#sym-3345fdd8f12b0adf41a7877619ee013d1d10156f): [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L470), [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L488)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L281), [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L308), [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L364), [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L460), [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L545), [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServerMsg.cpp#L561)
