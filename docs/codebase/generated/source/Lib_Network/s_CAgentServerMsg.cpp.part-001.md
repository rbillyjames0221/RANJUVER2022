# RanSource/Lib_Network/s_CAgentServerMsg.cpp — part 1

[Back to file index](s_CAgentServerMsg.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L2) `s_CAgentServer.h` — relative-exact: [RanSource/Lib_Network/s_CAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServer.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L3) `../Lib_Engine/Common/StringUtils.h` — relative-exact: [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L4) `RanFilter.h` — basename-candidate: [RanSource/Lib_Engine/Utils/RanFilter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RanFilter.h)


## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L7-L8) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L6) `#ifdef _DEBUG`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L7) `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L8) `#endif`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L663) `#if defined(TH_PARAM)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L665) `#endif`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L668) `#if defined(MYE_PARAM) \|\| defined(MY_PARAM)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L670) `#endif`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L683) `#ifdef CH_PARAM_USEGAIN`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L739) `#endif`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L745) `#if defined(VN_PARAM)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L801) `#endif`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L831) `#if defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L837) `#endif`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1158) `#ifdef TH_PARAM`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1169) `#endif`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1171) `#ifdef VN_PARAM`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1181) `#endif`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1556) `#if defined(VN_PARAM)`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1573) `#endif`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1660) `#if defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1665) `#endif`


## Function list
- [L10–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L10-L17) `int CAgentServer::InsertMsg(int nClient, void* pMsg)` → [`InsertMsg`](../../symbols/c8.md#sym-c818362871dd8f6f21a94cbfce52bbb9f9abafa8)
- [L19–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L19-L382) `int CAgentServer::MsgProcess(MSG_LIST* pMsg)` → [`MsgProcess`](../../symbols/68.md#sym-6844d119ecb933e271afac4f8aa7003cf541e4d8)
- [L384–411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L384-L411) `void CAgentServer::ServerMsgProcess(MSG_LIST* pMsg)` → [`ServerMsgProcess`](../../symbols/ef.md#sym-ef9e572eb1a452b18f8e9364ff364b5a76994b6a)
- [L413–505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L413-L505) `void CAgentServer::OtherMsgProcess(MSG_LIST* pMsg)` → [`OtherMsgProcess`](../../symbols/1a.md#sym-1a55865ce423c240ceed4ba1a086846db56c9dba)
- [L507–518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L507-L518) `void CAgentServer::MsgSndRandomNumber( DWORD dwClient )` → [`MsgSndRandomNumber`](../../symbols/bf.md#sym-bfb5f326ca22fe1561f09754e7ebee55f02c86f0)
- [L520–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L520-L534) `void CAgentServer::MsgSndCryptKey(DWORD dwClient)` → [`MsgSndCryptKey`](../../symbols/3c.md#sym-3ce892234527b6b1a76c5e8eb9a053b2e54ca754)
- [L538–549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L538-L549) `void CAgentServer::MsgSndChatNormal(DWORD dwClient, const char* szName, const char* szMsg)` → [`MsgSndChatNormal`](../../symbols/69.md#sym-697986c2781cca370c9d8379ab49ce0305c03ac2)
- [L553–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L553-L616) `void CAgentServer::MsgGameJoin(MSG_LIST* pMsg)` → [`MsgGameJoin`](../../symbols/19.md#sym-19f9b1a1e80cf8603636f4e48ac9c9e25784e07c)
- [L618–858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L618-L858) `void CAgentServer::MsgAgentReqJoin(MSG_LIST* pMsg)` → [`MsgAgentReqJoin`](../../symbols/29.md#sym-293859df337aebd4419ce6781d6d2af525fbf349)
- [L863–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L863-L891) `int CAgentServer::MsgLobbyCharJoinField(MSG_LIST* pMsg)` → [`MsgLobbyCharJoinField`](../../symbols/f6.md#sym-f647a4e89b9018e4c5786513dba9644689ca0848)
- [L897–967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L897-L967) `void CAgentServer::MsgSndChaBasicBAInfo(MSG_LIST* pMsg)` → [`MsgSndChaBasicBAInfo`](../../symbols/3d.md#sym-3db47bc29e80222ada294a686e60bb518d16ff30)
- [L969–977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L969-L977) `void CAgentServer::MsgSndChaBasicBAInfoBack(NET_CHA_BBA_INFO* pStruct, DWORD dwClient, const char* szUserIP, USHORT uPort)` → [`MsgSndChaBasicBAInfoBack`](../../symbols/d7.md#sym-d719286b1d15c258b719a52014de3a74540ee4e6)
- [L979–1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L979-L1004) `void CAgentServer::MsgSndChaBasicInfo(DWORD dwClient, int nChaNum)` → [`MsgSndChaBasicInfo`](../../symbols/8e.md#sym-8ea9ba40486266c082e710ce5cf4d3df6e46e847)
- [L1006–1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1006-L1020) `void CAgentServer::MsgSndChaBasicInfoBack(GLMSG::SNETLOBBY_CHARINFO* snci, DWORD dwClient, const char* szUserIP, USHORT uPort)` → [`MsgSndChaBasicInfoBack`](../../symbols/d0.md#sym-d057f69f819ee2c74aa1906e6b893c67063df545)
- [L1022–1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1022-L1040) `void CAgentServer::MsgSndChaBasicInfo(MSG_LIST* pMsg)` → [`MsgSndChaBasicInfo`](../../symbols/8e.md#sym-8ea9ba40486266c082e710ce5cf4d3df6e46e847)
- [L1042–1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1042-L1052) `void CAgentServer::MsgSndChatGlobal(char* szChatMsg)` → [`MsgSndChatGlobal`](../../symbols/4e.md#sym-4ee81a37ba16b255ba7340c45caf401f5ca4d6ec)
- [L1054–1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1054-L1064) `void CAgentServer::MsgVersion(MSG_LIST* pMsg)` → [`MsgVersion`](../../symbols/c1.md#sym-c1a202450e336e5371c18572c964d63cbebe881d)
- [L1067–1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1067-L1255) `void CAgentServer::MsgCreateCharacter( MSG_LIST* pMsg )` → [`MsgCreateCharacter`](../../symbols/c9.md#sym-c9adc92ab004b38981a440fa40840b4ed0e17389)
- [L1257–1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1257-L1419) `void CAgentServer::MsgCreateCharacterBack( int nChaNum, DWORD dwClient, DWORD dwUserNum, const char* szUserIP, USHORT uPort )` → [`MsgCreateCharacterBack`](../../symbols/88.md#sym-8875186fa605cf298fce0af7525543be8e29c10f)
- [L1421–1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1421-L1433) `void CAgentServer::MsgSndLoginInfoToField(DWORD dwClient)` → [`MsgSndLoginInfoToField`](../../symbols/07.md#sym-070a2d0f7c216152a5fe27c1c875c677506f7021)
- [L1435–1460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1435-L1460) `void CAgentServer::MsgFieldSvrOutFb (NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID)` → [`MsgFieldSvrOutFb`](../../symbols/be.md#sym-beb62e2e0aa373b0d52bb1f1e606875da34498e2)
- [L1462–1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1462-L1487) `void CAgentServer::MsgReBirthOutFb (NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID)` → [`MsgReBirthOutFb`](../../symbols/58.md#sym-58b8ddbf6cbc5c96d67e39e86392a454c731b481)
- [L1489–1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1489-L1499) `void CAgentServer::MsgReCallFb ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )` → [`MsgReCallFb`](../../symbols/54.md#sym-54919e7d94b76859f92547f763e45cdfbcb1282e)
- [L1501–1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1501-L1511) `void CAgentServer::MsgTeleportFb ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )` → [`MsgTeleportFb`](../../symbols/f4.md#sym-f4a41561ab9cc7557f0b949a14c67be2b9a387f0)
- [L1513–1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1513-L1523) `void CAgentServer::MsgPremiumSetFb ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )` → [`MsgPremiumSetFb`](../../symbols/ac.md#sym-ac222f7c8850ae192df4ba7c60fcd5e97ed8713d)
- [L1525–1533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1525-L1533) `void CAgentServer::MsgGmPkMode ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )` → [`MsgGmPkMode`](../../symbols/f8.md#sym-f8a54856f751c9b73fcc40be74561e65df8143ea)
- [L1535–1552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1535-L1552) `void CAgentServer::MsgGmwherePcMap ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )` → [`MsgGmwherePcMap`](../../symbols/9e.md#sym-9e0e6c95614b8c9270168efb23269b61cc33ebd7)
- [L1554–1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1554-L1576) `void CAgentServer::MsgVietTimeReset ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID )` → [`MsgVietTimeReset`](../../symbols/71.md#sym-717dc25bb1b2c4a172a1cae7f044f8d75e6a6808)
- [L1585–1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1585-L1609) `void CAgentServer::MsgLogPungPungCheckBack(int nResult, DWORD dwClient, const char* szUserIP, USHORT uPort)` → [`MsgLogPungPungCheckBack`](../../symbols/b0.md#sym-b0dd58818f9e455acc05789934688a148e1e30ba)
- [L1624–1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1624-L1634) `void CAgentServer::MsgLogLotteryBack(int nResult, DWORD dwClient, const char* szUserIP, USHORT uPort)` → [`MsgLogLotteryBack`](../../symbols/f3.md#sym-f3a8f7d521c7f82d1d7bbed216739e264c3c50c7)
- [L1636–1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1636-L1644) `void CAgentServer::MsgApexData( MSG_LIST* pMsg )` → [`MsgApexData`](../../symbols/90.md#sym-90e58943f18c875c355125c84e8ab9990cda148b)
- [L1647–1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1647-L1654) `void CAgentServer::MsgApexReturn( MSG_LIST* pMsg )` → [`MsgApexReturn`](../../symbols/1e.md#sym-1e5067ad482b7c78804155fbfa5b5b022e69f18d)
- [L1657–1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L1657-L1666) `void CAgentServer::MsgTracingLogPrint( MSG_LIST* pMsg )` → [`MsgTracingLogPrint`](../../symbols/4a.md#sym-4af2e819a263c9a0f0b11f28df61f123b0d15f2b)


### CAgentServer::InsertMsg — [L10–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L10-L17)

`int CAgentServer::InsertMsg(int nClient, void* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L12) **binary_expression** `NULL != pMsg`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L12) **if_statement** `if (NULL != pMsg)`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L13) **cast_expression** `(NET_MSG_GENERIC*) pMsg`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L13) **init_declarator** `* pNmg = (NET_MSG_GENERIC*) pMsg`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L14) **call_expression** `m_pRecvMsgManager->MsgQueueInsert(nClient, pNmg, pNmg->dwSize)`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L16) **return_statement** `return 0;`


### CAgentServer::MsgProcess — [L19–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L19-L382)

`int CAgentServer::MsgProcess(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L21) **binary_expression** `pMsg == NULL`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L21) **if_statement** `if (pMsg == NULL)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L21) **return_statement** `return 0;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L23) **init_declarator** `dwClient=0`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L23) **init_declarator** `dwGaeaID=0`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L24) **cast_expression** `(NET_MSG_GENERIC*) pMsg->Buffer`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L24) **init_declarator** `* nmg = (NET_MSG_GENERIC*) pMsg->Buffer`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L25) **assignment_expression** `dwClient = pMsg->dwClient`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L26) **assignment_expression** `dwGaeaID = m_pClientManager->GetGaeaID ( dwClient )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L26) **call_expression** `m_pClientManager->GetGaeaID ( dwClient )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L29) **binary_expression** `(dwClient < NET_RESERVED_SLOT) && (dwClient >= 0)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L29) **binary_expression** `dwClient < NET_RESERVED_SLOT`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L29) **binary_expression** `dwClient >= 0`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L29) **if_statement** `if ( (dwClient < NET_RESERVED_SLOT) && (dwClient >= 0) )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L31) **call_expression** `ServerMsgProcess( pMsg )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L32) **return_statement** `return NET_OK;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L35) **switch_statement** `switch (nmg->nType)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L37) **case_statement** `case NET_MSG_HEARTBEAT_CLIENT_ANS`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L39) **cast_expression** `( NET_HEARTBEAT_CLIENT_ANS* ) nmg`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L39) **init_declarator** `* nmg2 = ( NET_HEARTBEAT_CLIENT_ANS* ) nmg`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L40) **call_expression** `m_pClientManager->GetEncKey( pMsg->dwClient )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L40) **init_declarator** `* szEncKey = m_pClientManager->GetEncKey( pMsg->dwClient )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L41) **binary_expression** `_tcslen( szEncKey ) > 0`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L41) **call_expression** `_tcslen( szEncKey )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L41) **if_statement** `if ( _tcslen( szEncKey ) > 0 )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L43) **binary_expression** `ENCRYPT_KEY+1`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L44) **binary_expression** `sizeof(TCHAR) * ENCRYPT_KEY`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L44) **binary_expression** `sizeof(TCHAR) * ENCRYPT_KEY+1`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L44) **call_expression** `memcpy( szEncryptKey, nmg2->szEnCrypt, sizeof(TCHAR) * ENCRYPT_KEY+1 )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L44) **sizeof_expression** `sizeof(TCHAR)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L46) **binary_expression** `ENCRYPT_KEY+1`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L46) **call_expression** `m_Tea.decrypt (szEncryptKey, ENCRYPT_KEY+1)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L47) **call_expression** `_tcscmp( szEncryptKey, szEncKey )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L47) **if_statement** `if ( _tcscmp( szEncryptKey, szEncKey ) )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L49) **call_expression** `CConsoleMessage::GetInstance()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L49) **call_expression** `_T("<string>")`
- [L49–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L49-L50) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), szEncryptKey, szEncKey, m_pClientManager->GetUserID( pMsg->dwClient ), pMsg->dwClient )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L50) **call_expression** `m_pClientManager->GetUserID( pMsg->dwClient )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L51) **break_statement** `break;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L55) **call_expression** `m_pClientManager->SetEncKey( pMsg->dwClient, nmg2->szEnCrypt )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L56) **call_expression** `m_pClientManager->SetHeartBeat( pMsg->dwClient )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L58) **break_statement** `break;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L62) **break_statement** `break;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L62) **call_expression** `MsgLogIn( pMsg )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L62) **case_statement** `case NET_MSG_LOGIN_2`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L64) **break_statement** `break;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L64) **call_expression** `ChinaMsgLogin( pMsg )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L64) **case_statement** `case CHINA_NET_MSG_LOGIN`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L66) **break_statement** `break;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L66) **call_expression** `ThaiMsgLogin( pMsg )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L66) **case_statement** `case THAI_NET_MSG_LOGIN`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L67) **break_statement** `break;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L67) **call_expression** `DaumMsgLogin( pMsg )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L67) **case_statement** `case DAUM_NET_MSG_LOGIN`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L68) **break_statement** `break;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L68) **call_expression** `TerraMsgLogin( pMsg )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L68) **case_statement** `case TERRA_NET_MSG_LOGIN`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L69) **break_statement** `break;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L69) **call_expression** `GspMsgLogin( pMsg )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L69) **case_statement** `case GSP_NET_MSG_LOGIN`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L70) **break_statement** `break;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L70) **call_expression** `ExciteMsgLogin( pMsg )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L70) **case_statement** `case EXCITE_NET_MSG_LOGIN`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L72) **break_statement** `break;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L72) **call_expression** `JapanMsgLogin( pMsg )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L72) **case_statement** `case JAPAN_NET_MSG_LOGIN`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L73) **break_statement** `break;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L73) **call_expression** `GsMsgLogin( pMsg )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L73) **case_statement** `case GS_NET_MSG_LOGIN`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L76) **break_statement** `break;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L76) **call_expression** `DaumMsgPassCheck( pMsg )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L76) **case_statement** `case DAUM_NET_MSG_PASSCHECK`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L78) **break_statement** `break;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L78) **call_expression** `TerraMsgPassCheck( pMsg )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L78) **case_statement** `case TERRA_NET_MSG_PASSCHECK`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L81) **break_statement** `break;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L81) **call_expression** `ExciteMsgPassCheck( pMsg )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L81) **case_statement** `case EXCITE_NET_MSG_PASSCHECK`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L84) **break_statement** `break;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L84) **call_expression** `MsgCreateCharacter( pMsg )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L84) **case_statement** `case NET_MSG_CHA_NEW`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L85) **break_statement** `break;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L85) **call_expression** `MsgSndRandomNumber( dwClient )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L85) **case_statement** `case NET_MSG_REQ_RAND_KEY`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L87) **break_statement** `break;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L87) **call_expression** `MsgSndChaBasicBAInfo (pMsg)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L87) **case_statement** `case NET_MSG_REQ_CHA_BAINFO`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L89) **break_statement** `break;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L89) **call_expression** `MsgSndChaBasicInfo(pMsg)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L89) **case_statement** `case NET_MSG_REQ_CHA_BINFO`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L91) **break_statement** `break;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L91) **call_expression** `MsgSndChaDelInfo( pMsg )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L91) **case_statement** `case NET_MSG_CHA_DEL`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L92) **break_statement** `break;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L92) **call_expression** `DaumMsgSndChaDelInfo(pMsg)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L92) **case_statement** `case DAUM_NET_MSG_CHA_DEL`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L93) **break_statement** `break;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L93) **call_expression** `TerraMsgSndChaDelInfo(pMsg)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L93) **case_statement** `case TERRA_NET_MSG_CHA_DEL`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L94) **break_statement** `break;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L94) **call_expression** `ExciteMsgSndChaDelInfo(pMsg)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L94) **case_statement** `case EXCITE_NET_MSG_CHA_DEL`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L95) **break_statement** `break;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L95) **call_expression** `GspMsgSndChaDelInfo( pMsg )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L95) **case_statement** `case GSP_NET_MSG_CHA_DEL`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L96) **break_statement** `break;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L96) **call_expression** `JapanMsgSndChaDelInfo(pMsg)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L96) **case_statement** `case JAPAN_NET_MSG_CHA_DEL`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L97) **break_statement** `break;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L97) **call_expression** `GsMsgSndChaDelInfo(pMsg)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L97) **case_statement** `case GS_NET_MSG_CHA_DEL`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L100) **break_statement** `break;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L100) **call_expression** `MsgGameJoin(pMsg)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L100) **case_statement** `case NET_MSG_LOBBY_GAME_JOIN`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L102) **break_statement** `break;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L102) **call_expression** `MsgAgentReqJoin(pMsg)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L102) **case_statement** `case NET_MSG_AGENT_REQ_JOIN`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L104) **break_statement** `break;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L104) **call_expression** `MsgLobbyCharJoinField(pMsg)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L104) **case_statement** `case MET_MSG_GAME_JOIN_FIELDSVR_FB`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L106) **break_statement** `break;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L106) **call_expression** `MsgApexData(pMsg)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L106) **case_statement** `case NET_MSG_APEX_DATA`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L108) **break_statement** `break;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L108) **call_expression** `MsgApexReturn(pMsg)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L108) **case_statement** `case NET_MSG_APEX_RETURN`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L111) **break_statement** `break;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L111) **call_expression** `MsgGameGuardAnswer(pMsg)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L111) **case_statement** `case NET_MSG_GAMEGUARD_ANSWER`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L113) **break_statement** `break;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L113) **call_expression** `MsgGameGuardAnswerFirst( pMsg )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L113) **case_statement** `case NET_MSG_GAMEGUARD_ANSWER_1`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L115) **break_statement** `break;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L115) **call_expression** `MsgGameGuardAnswerSecond( pMsg )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L115) **case_statement** `case NET_MSG_GAMEGUARD_ANSWER_2`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L117) **break_statement** `break;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L117) **call_expression** `MsgTracingLogPrint( pMsg )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L117) **case_statement** `case NET_MSG_LOG_UPDATE_TRACING_CHARACTER`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L120) **break_statement** `break;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L120) **call_expression** `RegisterInit( pMsg )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L120) **case_statement** `case NET_MSG_REGISTER_INIT`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L121) **break_statement** `break;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L121) **call_expression** `RegisterAction( pMsg )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L121) **case_statement** `case NET_MSG_REGISTER_ACTION`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L123) **case_statement** `case NET_MSG_GCTRL_ACTSTATE`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L124) **case_statement** `case NET_MSG_CHAT`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L125) **case_statement** `case NET_MSG_GCTRL_REQ_REBIRTH`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L126) **case_statement** `case NET_MSG_GCTRL_REQ_RECALL_AG`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L127) **case_statement** `case NET_MSG_REQ_MUST_LEAVE_MAP_AG`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L128) **case_statement** `case NET_MSG_GCTRL_REQ_TELEPORT_AG`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L129) **case_statement** `case NET_MSG_GCTRL_REGEN_GATE_FB`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L130) **case_statement** `case NET_MSG_GCTRL_CREATE_INSTANT_MAP_FB`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L131) **case_statement** `case NET_MSG_GCTRL_REQ_GATEOUT_FB`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L132) **case_statement** `case NET_MSG_GCTRL_REQ_REBIRTH_FB`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L133) **case_statement** `case NET_MSG_GCTRL_REQ_SERVER_CLUB_BATTLE_REMAIN_AG`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L134) **case_statement** `case NET_MSG_GCTRL_REQ_SERVER_CLUB_DEATHMATCH_REMAIN_AG`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L136) **case_statement** `case NET_MSG_GCTRL_PARTY_LURE`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L137) **case_statement** `case NET_MSG_GCTRL_PARTY_LURE_TAR_ANS`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L138) **case_statement** `case NET_MSG_GCTRL_PARTY_SECEDE`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L139) **case_statement** `case NET_MSG_GCTRL_PARTY_AUTHORITY`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L140) **case_statement** `case NET_MSG_GCTRL_PARTY_DISSOLVE`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L142) **case_statement** `case NET_MSG_GCTRL_CONFRONT`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L143) **case_statement** `case NET_MSG_GCTRL_CONFRONT_ANS`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L144) **case_statement** `case NET_MSG_GCTRL_CONFRONT_END2_AGT`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L145) **case_statement** `case NET_MSG_GCTRL_CONFRONT_FB`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L147) **case_statement** `case NET_MSG_GCTRL_CLUB_NEW_2AGT`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L148) **case_statement** `case NET_MSG_GCTRL_CLUB_NEW_DB2AGT`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L149) **case_statement** `case NET_MSG_GCTRL_CLUB_RANK_2AGT`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L150) **case_statement** `case NET_MSG_GCTRL_CLUB_MEMBER_DB2DEL`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L151) **case_statement** `case NET_MSG_CHARPOS_FROMDB2AGT`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L153) **case_statement** `case NET_MSG_GCTRL_CLUB_DISSOLUTION`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L154) **case_statement** `case NET_MSG_GCTRL_CLUB_MEMBER_REQ_2AGT`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L155) **case_statement** `case NET_MSG_GCTRL_CLUB_MEMBER_DEL`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L156) **case_statement** `case NET_MSG_GCTRL_CLUB_MEMBER_SECEDE`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L157) **case_statement** `case NET_MSG_GCTRL_CLUB_AUTHORITY_REQ`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L158) **case_statement** `case NET_MSG_GCTRL_CLUB_AUTHORITY_REQ_ANS`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L159) **case_statement** `case NET_MSG_GCTRL_CLUB_MARK_INFO`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L160) **case_statement** `case NET_MSG_GCTRL_CLUB_MARK_CHANGE`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L162) **case_statement** `case NET_MSG_GCTRL_CLUB_COMMISSION`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L163) **case_statement** `case NET_MSG_GCTRL_CLUB_NOTICE_REQ`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L164) **case_statement** `case NET_MSG_GCTRL_CLUB_SUBMASTER`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L166) **case_statement** `case NET_MSG_REQ_FRIENDLIST`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L167) **case_statement** `case NET_MSG_REQ_FRIENDADD`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L168) **case_statement** `case NET_MSG_REQ_FRIENDADD_ANS`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L169) **case_statement** `case NET_MSG_REQ_FRIENDDEL`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L170) **case_statement** `case NET_MSG_REQ_FRIENDBLOCK`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L172) **case_statement** `case NET_MSG_GCTRL_2_FRIEND_REQ`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L174) **case_statement** `case NET_MSG_SERVER_CTRL_WEATHER`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L175) **case_statement** `case NET_MSG_SERVER_CTRL_WEATHER2`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L176) **case_statement** `case NET_MSG_SERVER_CTRL_GENITEMHOLD`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L177) **case_statement** `case NET_MSG_SERVER_CTRL_TIME`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L178) **case_statement** `case NET_MSG_SERVER_CTRL_MONTH`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L183) **case_statement** `case NET_MSG_GM_EVENT_ITEM_GEN`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L184) **case_statement** `case NET_MSG_GM_EVENT_ITEM_GEN_END`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L186) **case_statement** `case NET_MSG_GM_EVENT_MONEY_GEN`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L187) **case_statement** `case NET_MSG_GM_EVENT_MONEY_GEN_END`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L189) **case_statement** `case NET_MSG_GM_EVENT_EXP`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L190) **case_statement** `case NET_MSG_GM_EVENT_EXP_END`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L192) **case_statement** `case NET_MSG_GM_EVENT_EX`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L193) **case_statement** `case NET_MSG_GM_EVENT_EX_END`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L195) **case_statement** `case NET_MSG_GM_LIMIT_EVENT_BEGIN`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L196) **case_statement** `case NET_MSG_GM_LIMIT_EVENT_END`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L197) **case_statement** `case NET_MSG_GM_LIMIT_EVENT_RESTART`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L198) **case_statement** `case NET_MSG_GM_LIMIT_EVENT_TIME_REQ`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L200) **case_statement** `case NET_MSG_CYBERCAFECLASS_UPDATE`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L202) **case_statement** `case NET_MSG_GM_VIEWWORKEVENT`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L205) **case_statement** `case NET_MSG_GM_BIGHEAD`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L206) **case_statement** `case NET_MSG_GM_BIGHAND`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L207) **case_statement** `case NET_MSG_GM_MOVE2GATE`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L208) **case_statement** `case NET_MSG_GM_MOVE2MAPPOS`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L209) **case_statement** `case NET_MSG_GM_SHOWMETHEMONEY`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L210) **case_statement** `case NET_MSG_GM_SET_PRIVATE_MARKET`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L211) **case_statement** `case NET_MSG_GM_SET_MEGAPHONE`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L212) **case_statement** `case NET_MSG_GM_FREEPK`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L213) **case_statement** `case NET_MSG_GM_VIEWALLPLAYER`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L214) **case_statement** `case NET_MSG_GM_GENCHAR`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L215) **case_statement** `case NET_MSG_GM_MOVE2CHAR`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L216) **case_statement** `case NET_MSG_GM_MOB_GEN`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L217) **case_statement** `case NET_MSG_GM_MOB_GEN_EX`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L218) **case_statement** `case NET_MSG_GM_MOB_DEL_EX`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L219) **case_statement** `case NET_MSG_GM_MOB_DEL`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L220) **case_statement** `case NET_MSG_GM_MOB_LEVEL`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L221) **case_statement** `case NET_MSG_GM_MOB_LEVEL_CLEAR`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L222) **case_statement** `case NET_MSG_GM_WHERE_NPC`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L223) **case_statement** `case NET_MSG_GM_PRINT_CROWLIST`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L225) **case_statement** `case NET_MSG_GM_GETWHISPERMSG`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L226) **case_statement** `case NET_MSG_GCTRL_REQ_TAXI`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L228) **case_statement** `case NET_MSG_GM_CHAT_BLOCK_UACCOUNT`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L229) **case_statement** `case NET_MSG_GM_CHAT_BLOCK_CHARNAME`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L230) **case_statement** `case NET_MSG_GM_CHAT_BLOCK_CHARID`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L231) **case_statement** `case NET_MSG_GM_CHAR_INFO_4NAME`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L232) **case_statement** `case NET_MSG_GM_CHAR_INFO_4CHARID`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L234) **case_statement** `case NET_MSG_USER_CHAR_INFO_4NAME`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L236) **case_statement** `case NET_MSG_BLOCK_DETECTED`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L237) **case_statement** `case NET_MSG_GM_KICK_USER`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L239) **case_statement** `case NET_MSG_CHAT_LOUDSPEAKER_AGT`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L240) **case_statement** `case NET_MSG_GCTRL_INVEN_RENAME_AGTBRD`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L241) **case_statement** `case NET_MSG_SMS_PHONE_NUMBER_AGTBRD`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L243) **case_statement** `case NET_MSG_GCTRL_CLUB_ALLIANCE_REQ`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L244) **case_statement** `case NET_MSG_GCTRL_CLUB_ALLIANCE_REQ_ANS`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L245) **case_statement** `case NET_MSG_GCTRL_CLUB_ALLIANCE_DEL_REQ`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L246) **case_statement** `case NET_MSG_GCTRL_CLUB_ALLIANCE_SEC_REQ`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L247) **case_statement** `case NET_MSG_GCTRL_CLUB_ALLIANCE_DIS_REQ`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L249) **case_statement** `case NET_MSG_GCTRL_CLUB_BATTLE_REQ`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L250) **case_statement** `case NET_MSG_GCTRL_CLUB_BATTLE_REQ_ANS`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L251) **case_statement** `case NET_MSG_GCTRL_CLUB_BATTLE_ARMISTICE_REQ`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L252) **case_statement** `case NET_MSG_GCTRL_CLUB_BATTLE_ARMISTICE_REQ_ANS`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L253) **case_statement** `case NET_MSG_GCTRL_CLUB_BATTLE_SUBMISSION_REQ`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L255) **case_statement** `case NET_MSG_GCTRL_ALLIANCE_BATTLE_REQ`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L256) **case_statement** `case NET_MSG_GCTRL_ALLIANCE_BATTLE_REQ_ANS`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L257) **case_statement** `case NET_MSG_GCTRL_ALLIANCE_BATTLE_ARMISTICE_REQ`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L258) **case_statement** `case NET_MSG_GCTRL_ALLIANCE_BATTLE_ARMISTICE_REQ_ANS`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L259) **case_statement** `case NET_MSG_GCTRL_ALLIANCE_BATTLE_SUBMISSION_REQ`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L261) **case_statement** `case NET_MSG_GCTRL_UPDATE_STARTCALL`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L263) **case_statement** `case NET_MSG_SMS_SEND`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L264) **case_statement** `case NET_MSG_SMS_SEND_FROM_DB`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L266) **case_statement** `case NET_MSG_GM_WARNING_MSG`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L267) **case_statement** `case NET_MSG_GCTRL_PUTON_CHANGE_AG`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L270) **case_statement** `case NET_MSG_REQ_FRIEND_CLUB_OPEN`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L272) **case_statement** `case NET_MSG_MARKET_CHECKTIME`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L274) **case_statement** `case NET_MSG_GM_CHAR_GETPROC`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L275) **case_statement** `case NET_MSG_GM_CHAR_GETPROC_UPDATE`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L276) **case_statement** `case NET_MSG_GM_CHAR_GETPROC_UPDATE_COMPLETE`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L278) **case_statement** `case NET_QBOX_OPTION_REQ_AG`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L279) **case_statement** `case NET_MSG_REQ_ATTENDLIST`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L280) **case_statement** `case NET_MSG_REQ_ATTENDANCE`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L283) **case_statement** `case NET_MSG_GCTRL_PING_PACKET`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L286) **case_statement** `case NET_MSG_GM_MOVE2_MAPPOS`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L288) **case_statement** `case NET_MSG_DROPCHAR_TOAGENT`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L290) **case_statement** `case NET_MSG_GCTRL_DEATHTIMER_AG`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L293) **case_statement** `case NET_MSG_GCTRL_TYRANNY_C2A_REGISTER_REQ`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L294) **case_statement** `case NET_MSG_GCTRL_TYRANNY_C2A_REJOIN_REQ`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L295) **case_statement** `case NET_MSG_GCTRL_TYRANNY_C2A_MAPEXIT_REQ`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L296) **case_statement** `case NET_MSG_GCTRL_TYRANNY_C2A_TOWER_INFO_REQ`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L299) **case_statement** `case NET_MSG_GCTRL_SCHOOLWARS_C2A_REGISTER_REQ`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L300) **case_statement** `case NET_MSG_GCTRL_SCHOOLWARS_C2A_REJOIN_REQ`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L301) **case_statement** `case NET_MSG_GCTRL_SCHOOLWARS_C2A_MAPEXIT_REQ`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L302) **case_statement** `case NET_MSG_GCTRL_SCHOOLWARS_C2A_SCORE_INFO_REQ`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L305) **case_statement** `case NET_MSG_GCTRL_CAPTURE_THE_FLAG_C2A_REGISTER_REQ`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L306) **case_statement** `case NET_MSG_GCTRL_CAPTURE_THE_FLAG_C2A_REJOIN_REQ`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L307) **case_statement** `case NET_MSG_GCTRL_CAPTURE_THE_FLAG_C2A_MAPEXIT_REQ`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L308) **case_statement** `case NET_MSG_GCTRL_CAPTURE_THE_FLAG_C2A_SCORE_INFO_REQ`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L309) **case_statement** `case NET_MSG_SPEEDHACK_DETECTED`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L313) **init_declarator** `dwAgentClient = dwClient`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L314) **call_expression** `m_pClientManager->GetMaxClient()`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L314) **cast_expression** `(DWORD) m_pClientManager->GetMaxClient()`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L314) **init_declarator** `dwMAX_CLIENT = (DWORD) m_pClientManager->GetMaxClient()`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L315) **assignment_expression** `dwAgentClient -= dwMAX_CLIENT`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L315) **binary_expression** `dwMAX_CLIENT <= dwAgentClient`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L315) **if_statement** `if ( dwMAX_CLIENT <= dwAgentClient )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L317) **call_expression** `GLAgentServer::GetInstance()`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L317) **call_expression** `GLAgentServer::GetInstance().MsgProcess ( nmg, dwAgentClient, dwGaeaID )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L319) **break_statement** `break;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L322) **break_statement** `break;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L322) **call_expression** `MsgGmwherePcMap ( nmg, dwClient, dwGaeaID )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L322) **case_statement** `case NET_MSG_GM_WHERE_PC_MAP`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L323) **break_statement** `break;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L323) **call_expression** `MsgGmPkMode ( nmg, dwClient, dwGaeaID )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L323) **case_statement** `case NET_MSG_SERVER_PLAYERKILLING_MODE`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L325) **break_statement** `break;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L325) **call_expression** `MsgVietTimeReset( nmg, dwClient, dwGaeaID )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L325) **case_statement** `case NET_MSG_VIETNAM_TIME_RESET`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L328) **case_statement** `case NET_MSG_GCTRL_FIELDSVR_OUT_FB`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L330) **binary_expression** `dwClient - m_pClientManager->GetMaxClient()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L330) **call_expression** `m_pClientManager->GetMaxClient()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L330) **init_declarator** `dwAgentClient = dwClient - m_pClientManager->GetMaxClient()`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L331) **call_expression** `MsgFieldSvrOutFb ( nmg, dwAgentClient, dwGaeaID )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L333) **break_statement** `break;`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L335) **case_statement** `case NET_MSG_GCTRL_REBIRTH_OUT_FB`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L337) **binary_expression** `dwClient - m_pClientManager->GetMaxClient()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L337) **call_expression** `m_pClientManager->GetMaxClient()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L337) **init_declarator** `dwAgentClient = dwClient - m_pClientManager->GetMaxClient()`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L338) **call_expression** `MsgReBirthOutFb ( nmg, dwAgentClient, dwGaeaID )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L340) **break_statement** `break;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L342) **case_statement** `case NET_MSG_GCTRL_REQ_RECALL_FB`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L344) **binary_expression** `dwClient - m_pClientManager->GetMaxClient()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L344) **call_expression** `m_pClientManager->GetMaxClient()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L344) **init_declarator** `dwAgentClient = dwClient - m_pClientManager->GetMaxClient()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L345) **call_expression** `MsgReCallFb ( nmg, dwAgentClient, dwGaeaID )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L347) **break_statement** `break;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L348) **case_statement** `case NET_MSG_GCTRL_REQ_TELEPORT_FB`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L350) **binary_expression** `dwClient - m_pClientManager->GetMaxClient()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L350) **call_expression** `m_pClientManager->GetMaxClient()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L350) **init_declarator** `dwAgentClient = dwClient - m_pClientManager->GetMaxClient()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L351) **call_expression** `MsgTeleportFb ( nmg, dwAgentClient, dwGaeaID )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L353) **break_statement** `break;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L354) **case_statement** `case NET_MSG_GCTRL_INVEN_PREMIUMSET_FB`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L356) **binary_expression** `dwClient - m_pClientManager->GetMaxClient()`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L356) **call_expression** `m_pClientManager->GetMaxClient()`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L356) **init_declarator** `dwAgentClient = dwClient - m_pClientManager->GetMaxClient()`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L357) **call_expression** `MsgPremiumSetFb ( nmg, dwAgentClient, dwGaeaID )`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L359) **break_statement** `break;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L361) **case_statement** `default`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L363) **binary_expression** `nmg->nType==NET_MSG_GCTRL_GOTO`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L363) **if_statement** `if (nmg->nType==NET_MSG_GCTRL_GOTO )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L365) **init_declarator** `bOk = FALSE`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L368) **binary_expression** `pMsg->dwClient >= (DWORD) m_nMaxClient`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L368) **cast_expression** `(DWORD) m_nMaxClient`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L368) **if_statement** `if (pMsg->dwClient >= (DWORD) m_nMaxClient)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L371) **binary_expression** `pMsg->dwClient-m_nMaxClient`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L371) **call_expression** `m_pClientManager->Send(pMsg->dwClient-m_nMaxClient, (LPVOID) pMsg->Buffer)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L371) **cast_expression** `(LPVOID) pMsg->Buffer`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L376) **binary_expression** `pMsg->dwClient+m_nMaxClient`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L376) **call_expression** `m_pClientManager->Send(pMsg->dwClient+m_nMaxClient, (LPVOID) pMsg->Buffer)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L376) **cast_expression** `(LPVOID) pMsg->Buffer`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L379) **break_statement** `break;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L381) **return_statement** `return 0;`


### CAgentServer::ServerMsgProcess — [L384–411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L384-L411)

`void CAgentServer::ServerMsgProcess(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L386) **binary_expression** `pMsg == NULL`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L386) **if_statement** `if (pMsg == NULL)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L386) **return_statement** `return;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L388) **init_declarator** `dwClient = pMsg->dwClient`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L389) **cast_expression** `(NET_MSG_GENERIC *) pMsg->Buffer`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L389) **init_declarator** `*nmg = (NET_MSG_GENERIC *) pMsg->Buffer`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L391) **binary_expression** `nmg == NULL`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L391) **if_statement** `if (nmg == NULL)`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L391) **return_statement** `return;`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L402) **switch_statement** `switch ( dwClient )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L404) **case_statement** `case NET_RESERVED_SESSION`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L405) **call_expression** `SessionMsgProcess( pMsg )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L406) **break_statement** `break;`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L407) **case_statement** `default`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L408) **call_expression** `OtherMsgProcess( pMsg )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L409) **break_statement** `break;`


### CAgentServer::OtherMsgProcess — [L413–505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L413-L505)

`void CAgentServer::OtherMsgProcess(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L415) **binary_expression** `pMsg == NULL`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L415) **if_statement** `if (pMsg == NULL)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L415) **return_statement** `return;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L417) **init_declarator** `dwClient = pMsg->dwClient`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L418) **cast_expression** `(NET_MSG_GENERIC *) pMsg->Buffer`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L418) **init_declarator** `*nmg = (NET_MSG_GENERIC *) pMsg->Buffer`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L420) **binary_expression** `nmg == NULL`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L420) **if_statement** `if (nmg == NULL)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L420) **return_statement** `return;`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L422) **switch_statement** `switch (nmg->nType)`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L424) **case_statement** `case NET_MSG_HEARTBEAT_SERVER_ANS`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L425) **call_expression** `m_pClientManager->SetHeartBeat( dwClient )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L426) **break_statement** `break;`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L427) **case_statement** `case NET_MSG_GCTRL_REQ_GATEOUT`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L428) **case_statement** `case NET_MSG_GCTRL_REQ_GENITEM_AGT`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L429) **case_statement** `case NET_MSG_FIELDSVR_CHARCHK_FB`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L430) **case_statement** `case NET_MSG_SERVER_GENERALCHAT`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L431) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_BEGIN`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L432) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_BEGIN_REFUSE`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L433) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_OVER_ARMISTICE`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L434) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_OVER_ARMISTICE_RESULT`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L435) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_OVER_DRAW`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L436) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_OVER_SUBMISSION`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L437) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_OVER_WIN`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L438) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_RESULT`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L439) **case_statement** `case NET_MSG_CLUB_BATTLE_BEGIN`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L440) **case_statement** `case NET_MSG_CLUB_BATTLE_BEGIN_REFUSE`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L441) **case_statement** `case NET_MSG_CLUB_BATTLE_OVER_ARMISTICE`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L442) **case_statement** `case NET_MSG_CLUB_BATTLE_OVER_ARMISTICE_RESULT`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L443) **case_statement** `case NET_MSG_CLUB_BATTLE_OVER_DRAW`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L444) **case_statement** `case NET_MSG_CLUB_BATTLE_OVER_SUBMISSION`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L445) **case_statement** `case NET_MSG_CLUB_BATTLE_OVER_WIN`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L446) **case_statement** `case NET_MSG_CLUB_BATTLE_RESULT`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L447) **case_statement** `case NET_MSG_CLUB_DEATHMATCH_END_RANKING`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L448) **case_statement** `case NET_MSG_EMCONFRONT_END_CDRAWN`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L449) **case_statement** `case NET_MSG_EMCONFRONT_END_CWIN`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L450) **case_statement** `case NET_MSG_EMCONFRONT_END_PDRAWN`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L451) **case_statement** `case NET_MSG_EMCONFRONT_END_PWIN`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L452) **case_statement** `case NET_MSG_EMCONFRONT_START_PARTY`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L453) **case_statement** `case NET_MSG_EMCROWACT_KNOCK`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L454) **case_statement** `case NET_MSG_EMCROWACT_REPULSE`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L455) **case_statement** `case NET_MSG_EMGUIDCLUB_CERTIFIED`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L456) **case_statement** `case NET_MSG_BRIGHT_EVENT_MSG`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L457) **case_statement** `case NET_MSG_GCTRL_CONFRONTPTY_CHECKMBR_AGT`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L458) **case_statement** `case NET_MSG_GCTRL_CONFRONTCLB_CHECKMBR_AGT`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L459) **case_statement** `case NET_MSG_GCTRL_CLUB_CERTIFIED_AGT`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L460) **case_statement** `case NET_MSG_GCTRL_CLUB_INCOME_MONEY_AGT`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L461) **case_statement** `case NET_MSG_GCTRL_CLUB_INCOME_UP`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L463) **case_statement** `case NET_MSG_GCTRL_2_FRIEND_AG`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L464) **case_statement** `case NET_MSG_GM_MOVE2CHAR_AG`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L465) **case_statement** `case NET_MSG_GM_CHAR_INFO_FLD_FB`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L466) **case_statement** `case NET_MSG_USER_CHAR_INFO_FLD_FB`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L467) **case_statement** `case NET_MSG_GCTRL_CLUB_CD_CERTIFY_ING_BRD`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L468) **case_statement** `case NET_MSG_GCTRL_CLUB_CD_CERTIFY_BRD`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L469) **case_statement** `case NET_MSG_GCTRL_CLUB_BATTLE_KILL_UPDATE_AGT`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L470) **case_statement** `case NET_MSG_GCTRL_CLUB_BATTLE_LAST_KILL_UPDATE_AGT`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L471) **case_statement** `case NET_MSG_GCTRL_REQ_TAXI_NPCPOS_FB`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L472) **case_statement** `case NET_MSG_GCTRL_CREATE_INSTANT_MAP_REQ`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L473) **case_statement** `case NET_MSG_GCTRL_CREATE_INSTANT_MAP_DEL`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L474) **case_statement** `case NET_MSG_GCTRL_NPC_COMMISSION`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L477) **case_statement** `case NET_MSG_GCTRL_TYRANNY_F2A_BATTLEINFO_PC`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L478) **case_statement** `case NET_MSG_GCTRL_TYRANNY_F2A_RANKINFO_PC`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L479) **case_statement** `case NET_MSG_GCTRL_TYRANNY_F2A_TOWER_CAPTURE`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L480) **case_statement** `case NET_MSG_GCTRL_TYRANNY_F2A_TOWER_SCORE`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L483) **case_statement** `case NET_MSG_GCTRL_ACTIVITY_NOTIFY_AGENT`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L486) **case_statement** `case NET_MSG_GCTRL_SCHOOLWARS_F2A_BATTLEINFO_PC`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L487) **case_statement** `case NET_MSG_GCTRL_SCHOOLWARS_F2A_SCORE_UPDATE`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L488) **case_statement** `case NET_MSG_GCTRL_SCHOOLWARS_F2A_RANKINFO_PC`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L491) **case_statement** `case NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2A_BATTLEINFO_PC`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L492) **case_statement** `case NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2A_RANKINFO_PC`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L493) **case_statement** `case NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2A_KILL_UPDATE`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L494) **case_statement** `case NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2A_CAPTURE_UPDATE`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L495) **case_statement** `case NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2A_FLAG_HOLD`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L498) **case_statement** `case NET_MSG_GCTRL_REQ_CLOSE_CLIENT_AGT`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L499) **call_expression** `GLAgentServer::GetInstance()`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L499) **call_expression** `GLAgentServer::GetInstance().MsgProcess( nmg, dwClient, GAEAID_NULL )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L500) **break_statement** `break;`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L502) **case_statement** `default`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L503) **break_statement** `break;`


### CAgentServer::MsgSndRandomNumber — [L507–518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L507-L518)

`void CAgentServer::MsgSndRandomNumber( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L509) **call_expression** `m_pClientManager->GetRandomPassNumber( dwClient )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L509) **init_declarator** `nRandomNumber = m_pClientManager->GetRandomPassNumber( dwClient )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L510) **binary_expression** `nRandomNumber <= 0`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L510) **if_statement** `if ( nRandomNumber <= 0 )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L512) **assignment_expression** `nRandomNumber = SERVER_UTIL::makeRandomNumber( MAX_RANDOM_PASSWORD_NUM )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L512) **call_expression** `SERVER_UTIL::makeRandomNumber( MAX_RANDOM_PASSWORD_NUM )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L513) **call_expression** `m_pClientManager->SetRandomPassNumber( dwClient, nRandomNumber )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L516) **assignment_expression** `tempMsg.nRandomNumber = nRandomNumber`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L517) **call_expression** `SendClient(dwClient, &tempMsg)`


### CAgentServer::MsgSndCryptKey — [L520–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L520-L534)

`void CAgentServer::MsgSndCryptKey(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L522) **call_expression** `m_pClientManager->GetNewCryptKey()`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L522) **init_declarator** `ck = m_pClientManager->GetNewCryptKey()`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L524) **call_expression** `m_pClientManager->SetCryptKey(dwClient, ck)`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L527) **assignment_expression** `nck.ck = ck`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L531) **call_expression** `SendClient(dwClient, &nck)`


### CAgentServer::MsgSndChatNormal — [L538–549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L538-L549)

`void CAgentServer::MsgSndChatNormal(DWORD dwClient, const char* szName, const char* szMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L540) **binary_expression** `(szName == NULL) \|\| (szMsg == NULL)`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L540) **binary_expression** `szMsg == NULL`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L540) **binary_expression** `szName == NULL`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L540) **if_statement** `if ( (szName == NULL) \|\| (szMsg == NULL) )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L540) **return_statement** `return;`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L543) **assignment_expression** `nc.nmg.nType = NET_MSG_CHAT`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L544) **assignment_expression** `nc.emType = CHAT_TYPE_NORMAL`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L545) **binary_expression** `CHR_ID_LENGTH+1`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L545) **call_expression** `::StringCchCopy(nc.szName, CHR_ID_LENGTH+1, szName)`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L546) **binary_expression** `CHAT_MSG_SIZE+1`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L546) **call_expression** `::StringCchCopy(nc.szChatMsg, CHAT_MSG_SIZE+1, szMsg)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L548) **call_expression** `SendClient(dwClient, (NET_MSG_GENERIC*) &nc)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L548) **cast_expression** `(NET_MSG_GENERIC*) &nc`


### CAgentServer::MsgGameJoin — [L553–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L553-L616)

`void CAgentServer::MsgGameJoin(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L555) **binary_expression** `pMsg == NULL`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L555) **if_statement** `if (pMsg == NULL)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L555) **return_statement** `return;`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L557) **init_declarator** `dwClient = pMsg->dwClient`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L560) **binary_expression** `m_bGameGuardInit == true`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L560) **if_statement** `if (m_bGameGuardInit == true && m_bGameGuardAuth == true)`
- [L560–561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L560-L561) **binary_expression** `m_bGameGuardInit == true && m_bGameGuardAuth == true`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L561) **binary_expression** `m_bGameGuardAuth == true`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L563) **binary_expression** `m_pClientManager->nProtectFirstAuthPass( dwClient ) == false`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L563) **call_expression** `m_pClientManager->nProtectFirstAuthPass( dwClient )`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L563) **if_statement** `if ( m_pClientManager->nProtectFirstAuthPass( dwClient ) == false )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L567) **call_expression** `CloseClient(dwClient)`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L568) **return_statement** `return;`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L573) **binary_expression** `m_bHeartBeat == false`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L573) **if_statement** `if (m_bHeartBeat == false)`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L578) **call_expression** `m_pClientManager->nProtectResetAuth(dwClient)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L580) **binary_expression** `m_pClientManager->nProtectSetAuthQuery(dwClient) == true`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L580) **call_expression** `m_pClientManager->nProtectSetAuthQuery(dwClient)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L580) **if_statement** `if (m_pClientManager->nProtectSetAuthQuery(dwClient) == true)`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L583) **assignment_expression** `nga.ggad = m_pClientManager->nProtectGetAuthQuery(dwClient)`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L583) **call_expression** `m_pClientManager->nProtectGetAuthQuery(dwClient)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L584) **call_expression** `SendClient(dwClient, &nga)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L591) **binary_expression** `m_pClientManager->IsAccountPass(dwClient) == false`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L591) **call_expression** `m_pClientManager->IsAccountPass(dwClient)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L591) **if_statement** `if (m_pClientManager->IsAccountPass(dwClient) == false)`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L593) **call_expression** `CConsoleMessage::GetInstance()`
- [L593–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L593-L594) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"))`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L594) **call_expression** `_T("<string>")`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L595) **call_expression** `CloseClient(dwClient)`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L596) **return_statement** `return;`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L599) **call_expression** `reinterpret_cast<NET_GAME_JOIN*> (pMsg->Buffer)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L599) **init_declarator** `* pNgj = reinterpret_cast<NET_GAME_JOIN*> (pMsg->Buffer)`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L601) **binary_expression** `pNgj == NULL`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L601) **if_statement** `if (pNgj == NULL)`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L601) **return_statement** `return;`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L602) **cast_expression** `(DWORD) pNgj->nChaNum`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L602) **init_declarator** `dwChaNum = (DWORD) pNgj->nChaNum`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L603) **call_expression** `m_pClientManager->GetUserNum(dwClient)`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L603) **cast_expression** `(DWORD) m_pClientManager->GetUserNum(dwClient)`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L603) **init_declarator** `dwUserID = (DWORD) m_pClientManager->GetUserNum(dwClient)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L604) **call_expression** `m_pClientManager->GetUserType(dwClient)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L604) **cast_expression** `(DWORD) m_pClientManager->GetUserType(dwClient)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L604) **init_declarator** `dwUserLvl = (DWORD) m_pClientManager->GetUserType(dwClient)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L605) **call_expression** `m_pClientManager->GetPremiumDate(dwClient)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L605) **init_declarator** `tPREMIUM = m_pClientManager->GetPremiumDate(dwClient)`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L606) **call_expression** `m_pClientManager->GetChatBlockDate(dwClient)`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L606) **init_declarator** `tCHATBLOCK = m_pClientManager->GetChatBlockDate(dwClient)`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L609) **call_expression** `m_pClientManager->SetChaNum(dwClient, dwChaNum)`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L613) **init_declarator** `*pDBAction = new CGetChaInfoAndJoin`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L613) **new_expression** `new CGetChaInfoAndJoin`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L614) **call_expression** `pDBAction->Init ( dwClient, dwUserID, dwUserLvl, tPREMIUM, tCHATBLOCK, (DWORD)m_nServerGroup, dwChaNum )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L614) **cast_expression** `(DWORD)m_nServerGroup`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L615) **call_expression** `COdbcManager::GetInstance()`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L615) **call_expression** `COdbcManager::GetInstance()->AddJob ( pDBAction )`


### CAgentServer::MsgAgentReqJoin — [L618–858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L618-L858)

`void CAgentServer::MsgAgentReqJoin(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L620) **binary_expression** `pMsg == NULL`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L620) **if_statement** `if (pMsg == NULL)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L620) **return_statement** `return;`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L621) **call_expression** `reinterpret_cast<GLMSG::SNETJOIN2AGENTSERVER*> (pMsg->Buffer)`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L621) **init_declarator** `* pNgj = reinterpret_cast<GLMSG::SNETJOIN2AGENTSERVER*> (pMsg->Buffer)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L622) **binary_expression** `pNgj == NULL`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L622) **if_statement** `if (pNgj == NULL)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L622) **return_statement** `return;`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L627) **init_declarator** `pCHAR_DATA ( pNgj->m_pCharAgData )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L628) **call_expression** `pCHAR_DATA.get()`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L628) **if_statement** `if ( !pCHAR_DATA.get() )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L628) **return_statement** `return;`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L628) **unary_expression** `!pCHAR_DATA.get()`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L631) **init_declarator** `dwClientID = pNgj->m_dwClientID`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L632) **call_expression** `m_pClientManager->IsAccountPass(dwClientID)`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L632) **if_statement** `if ( !m_pClientManager->IsAccountPass(dwClientID) )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L632) **return_statement** `return;`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L632) **unary_expression** `!m_pClientManager->IsAccountPass(dwClientID)`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L635) **call_expression** `m_pClientManager->GetChaNum(dwClientID)`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L635) **cast_expression** `(DWORD) m_pClientManager->GetChaNum(dwClientID)`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L635) **init_declarator** `dwCharNum = (DWORD) m_pClientManager->GetChaNum(dwClientID)`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L636) **binary_expression** `dwCharNum!=pCHAR_DATA->m_dwCharID`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L636) **if_statement** `if ( dwCharNum!=pCHAR_DATA->m_dwCharID )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L638) **call_expression** `CConsoleMessage::GetInstance()`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L638) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L638) **call_expression** `_T("<string>")`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L639) **return_statement** `return;`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L643) **binary_expression** `USR_ID_LENGTH+1`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L643) **call_expression** `StringCchCopy(pCHAR_DATA->m_szUserName, USR_ID_LENGTH+1, m_pClientManager->GetUserID(dwClientID))`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L643) **call_expression** `m_pClientManager->GetUserID(dwClientID)`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L644) **call_expression** `m_pClientManager->GetClientIP(dwClientID)`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L644) **call_expression** `strcpy(pCHAR_DATA->m_szIp, m_pClientManager->GetClientIP(dwClientID))`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L646) **call_expression** `m_pClientManager->GetChannel(dwClientID)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L646) **init_declarator** `nChannel = m_pClientManager->GetChannel(dwClientID)`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L648) **call_expression** `CCfg::GetInstance()`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L648) **call_expression** `CCfg::GetInstance()->IsPkChannel ( nChannel )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L648) **init_declarator** `bPKCHANNEL = CCfg::GetInstance()->IsPkChannel ( nChannel )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L650) **binary_expression** `!bPKCHANNEL && (pCHAR_DATA->m_nBright < GLCONST_CHAR::sPK_STATE[0].nPKPOINT)`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L650) **binary_expression** `pCHAR_DATA->m_nBright < GLCONST_CHAR::sPK_STATE[0].nPKPOINT`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L650) **if_statement** `if ( !bPKCHANNEL && (pCHAR_DATA->m_nBright < GLCONST_CHAR::sPK_STATE[0].nPKPOINT) )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L650) **unary_expression** `!bPKCHANNEL`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L654) **assignment_expression** `NetMsgFB.emCharJoinFB = EMCJOIN_FB_PKPOINT`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L655) **call_expression** `m_pClientManager->SendClient( dwClientID, &NetMsgFB )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L656) **return_statement** `return;`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L659) **init_declarator** `dwThaiCCafeClass = 0`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L661) **init_declarator** `nMyCCafeClass = 0`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L664) **assignment_expression** `dwThaiCCafeClass = m_pClientManager->GetThaiClass(dwClientID)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L664) **call_expression** `m_pClientManager->GetThaiClass(dwClientID)`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L668) **binary_expression** `defined(MYE_PARAM) \|\| defined(MY_PARAM)`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L669) **assignment_expression** `nMyCCafeClass = m_pClientManager->GetMyClass(dwClientID)`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L669) **call_expression** `m_pClientManager->GetMyClass(dwClientID)`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L674) **call_expression** `sChinaTime.Init()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L678) **call_expression** `CTime::GetCurrentTime()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L678) **init_declarator** `crtTime = CTime::GetCurrentTime()`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L679) **assignment_expression** `sChinaTime.loginTime = crtTime.GetTime()`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L679) **call_expression** `crtTime.GetTime()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L685) **assignment_expression** `sChinaTime.userAge = m_pClientManager->GetChinaUserAge( dwClientID )`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L685) **call_expression** `m_pClientManager->GetChinaUserAge( dwClientID )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L688) **assignment_expression** `sChinaTime.gameTime = m_pClientManager->GetChinaGameTime(dwClientID)`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L688) **call_expression** `m_pClientManager->GetChinaGameTime(dwClientID)`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L691) **assignment_expression** `sChinaTime.offlineTime = m_pClientManager->GetChinaOfflineTime(dwClientID)`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L691) **call_expression** `m_pClientManager->GetChinaOfflineTime(dwClientID)`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L692) **binary_expression** `sChinaTime.offlineTime % 60`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L692) **binary_expression** `sChinaTime.offlineTime / 60`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L692) **init_declarator** `offlineSpan( 0, sChinaTime.offlineTime / 60, sChinaTime.offlineTime % 60, 0 )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L695) **assignment_expression** `sChinaTime.lastOffLineTime = m_pClientManager->GetLastLoginDate(dwClientID)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L695) **call_expression** `m_pClientManager->GetLastLoginDate(dwClientID)`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L698) **assignment_expression** `sChinaTime.currentGameTime = 0`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L700) **binary_expression** `sChinaTime.lastOffLineTime != 0`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L700) **if_statement** `if( sChinaTime.lastOffLineTime != 0 )`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L702) **init_declarator** `lastOffTime = sChinaTime.lastOffLineTime`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L703) **binary_expression** `(crtTime - lastOffTime) + offlineSpan`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L703) **binary_expression** `crtTime - lastOffTime`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L703) **init_declarator** `totalOffTime = (crtTime - lastOffTime) + offlineSpan`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L704) **binary_expression** `(int)sChinaTime.gameTime % 60`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L704) **binary_expression** `(int)sChinaTime.gameTime / 60`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L704) **cast_expression** `(int)sChinaTime.gameTime`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L704) **init_declarator** `totalGameTime( 0, (int)sChinaTime.gameTime / 60, (int)sChinaTime.gameTime % 60, 0 )`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L706) **binary_expression** `totalOffTime.GetTotalHours() >= 5`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L706) **call_expression** `totalOffTime.GetTotalHours()`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L706) **if_statement** `if( totalOffTime.GetTotalHours() >= 5 ) //if( totalOffTime.GetTotalMinutes() >= 3 )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L709) **assignment_expression** `sChinaTime.offlineTime = 0`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L710) **assignment_expression** `sChinaTime.gameTime = 0`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L711) **assignment_expression** `sChinaTime.lastOffLineTime = 0`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L712) **assignment_expression** `sChinaTime.currentGameTime = 0`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L715) **call_expression** `m_pClientManager->SetChinaOfflineTime(dwClientID, 0 )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L716) **call_expression** `m_pClientManager->SetChinaGameTime(dwClientID, 0 )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L718) **binary_expression** `sChinaTime.userAge != 1`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L718) **binary_expression** `totalGameTime.GetTotalHours() >= 5`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L718) **binary_expression** `totalGameTime.GetTotalHours() >= 5 && sChinaTime.userAge != 1`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L718) **call_expression** `totalGameTime.GetTotalHours()`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L718) **if_statement** `if( totalGameTime.GetTotalHours() >= 5 && sChinaTime.userAge != 1 ) //if( totalGameTime.GetTotalMinutes() >= 1 && sChinaTime.userAge != 1 )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L723) **call_expression** `m_pClientManager->SendClient( dwClientID, &NetMsg )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L724) **return_statement** `return;`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L727) **call_expression** `m_pClientManager->SetChinaOfflineTime(dwClientID, (int)totalOffTime.GetTotalMinutes() )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L727) **call_expression** `totalOffTime.GetTotalMinutes()`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L727) **cast_expression** `(int)totalOffTime.GetTotalMinutes()`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L731) **assignment_expression** `sChinaTime.offlineTime = 0`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L732) **assignment_expression** `sChinaTime.gameTime = 0`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L733) **assignment_expression** `sChinaTime.lastOffLineTime = 0`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L734) **assignment_expression** `sChinaTime.currentGameTime = 0`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L744) **call_expression** `sVietnamTime.Init()`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L747) **assignment_expression** `crtTime = CTime::GetCurrentTime()`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L747) **call_expression** `CTime::GetCurrentTime()`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L748) **assignment_expression** `sVietnamTime.loginTime = crtTime.GetTime()`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L748) **call_expression** `crtTime.GetTime()`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L751) **assignment_expression** `sVietnamTime.gameTime = m_pClientManager->GetVTGameTime(dwClientID)`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L751) **call_expression** `m_pClientManager->GetVTGameTime(dwClientID)`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L754) **assignment_expression** `sVietnamTime.lastOffLineTime = m_pClientManager->GetLastLoginDate(dwClientID)`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L754) **call_expression** `m_pClientManager->GetLastLoginDate(dwClientID)`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L757) **assignment_expression** `sVietnamTime.currentGameTime = 0`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L759) **binary_expression** `sVietnamTime.lastOffLineTime != 0`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L759) **if_statement** `if( sVietnamTime.lastOffLineTime != 0 )`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L761) **init_declarator** `lastOffTime = sVietnamTime.lastOffLineTime`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L763) **init_declarator** `bInitialize = FALSE`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L766) **binary_expression** `lastOffTime.GetYear() != crtTime.GetYear()`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L766) **call_expression** `crtTime.GetYear()`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L766) **call_expression** `lastOffTime.GetYear()`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L766) **if_statement** `if( lastOffTime.GetYear() != crtTime.GetYear() \|\| lastOffTime.GetMonth() != crtTime.GetMonth() \|\| lastOffTime.GetDay() != crtTime.GetDay() )`
- [L766–767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L766-L767) **binary_expression** `lastOffTime.GetYear() != crtTime.GetYear() \|\| lastOffTime.GetMonth() != crtTime.GetMonth()`
- [L766–768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L766-L768) **binary_expression** `lastOffTime.GetYear() != crtTime.GetYear() \|\| lastOffTime.GetMonth() != crtTime.GetMonth() \|\| lastOffTime.GetDay() != crtTime.GetDay()`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L767) **binary_expression** `lastOffTime.GetMonth() != crtTime.GetMonth()`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L767) **call_expression** `crtTime.GetMonth()`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L767) **call_expression** `lastOffTime.GetMonth()`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L768) **binary_expression** `lastOffTime.GetDay() != crtTime.GetDay()`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L768) **call_expression** `crtTime.GetDay()`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L768) **call_expression** `lastOffTime.GetDay()`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L772) **assignment_expression** `bInitialize = TRUE`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L775) **binary_expression** `sVietnamTime.gameTime < 0`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L775) **if_statement** `if( sVietnamTime.gameTime < 0 )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L778) **assignment_expression** `bInitialize = TRUE`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L781) **if_statement** `if( bInitialize )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L783) **assignment_expression** `sVietnamTime.gameTime = 0`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L784) **assignment_expression** `sVietnamTime.lastOffLineTime = 0`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L785) **assignment_expression** `sVietnamTime.currentGameTime = 0`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L787) **call_expression** `m_pClientManager->SetVTGameTime(dwClientID, 0 )`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L791) **assignment_expression** `sVietnamTime.gameTime = 0`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L792) **assignment_expression** `sVietnamTime.lastOffLineTime = 0`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L793) **assignment_expression** `sVietnamTime.currentGameTime = 0`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L795) **call_expression** `m_pClientManager->SetVTGameTime(dwClientID, 0 )`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L799) **assignment_expression** `pCHAR_DATA->m_sVietnamSystem = sVietnamTime`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L803) **binary_expression** `CheckTracingUser( pCHAR_DATA->m_szUserName, pCHAR_DATA->m_dwUserID ) != -1`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L803) **call_expression** `CheckTracingUser( pCHAR_DATA->m_szUserName, pCHAR_DATA->m_dwUserID )`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L803) **if_statement** `if( CheckTracingUser( pCHAR_DATA->m_szUserName, pCHAR_DATA->m_dwUserID ) != -1 )`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L805) **assignment_expression** `pCHAR_DATA->m_bTracingUser = TRUE`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L811) **call_expression** `GLAgentServer::GetInstance()`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L811) **call_expression** `GLAgentServer::GetInstance().CreatePC( pCHAR_DATA.get(), dwClientID, nChannel, dwThaiCCafeClass, sChinaTime, nMyCCafeClass )`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L811) **call_expression** `pCHAR_DATA.get()`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L811) **init_declarator** `pChar = GLAgentServer::GetInstance().CreatePC( pCHAR_DATA.get(), dwClientID, nChannel, dwThaiCCafeClass, sChinaTime, nMyCCafeClass )`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L812) **if_statement** `if ( !pChar )`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L812) **unary_expression** `!pChar`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L816) **assignment_expression** `NetMsgFB.emCharJoinFB = EMCJOIN_FB_ERROR`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L817) **call_expression** `m_pClientManager->SendClient ( dwClientID, &NetMsgFB )`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L819) **call_expression** `CConsoleMessage::GetInstance()`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L819) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L819) **call_expression** `_T("<string>")`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L820) **call_expression** `CConsoleMessage::GetInstance()`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L820) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), dwClientID, nChannel )`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L820) **call_expression** `_T("<string>")`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L821) **call_expression** `CConsoleMessage::GetInstance()`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L821) **call_expression** `_T("<string>")`
- [L821–826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L821-L826) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), pCHAR_DATA->m_szIp, pCHAR_DATA->m_dwCharID, pCHAR_DATA->m_dwUserID, pCHAR_DATA->m_szName, pCHAR_DATA->m_szUserName )`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L827) **return_statement** `return;`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L831) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L831) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L831) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L832) **if_statement** `if( pCHAR_DATA->m_bTracingUser )`
- [L834–835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L834-L835) **call_expression** `CDebugSet::ToTracingFile( pCHAR_DATA->m_szUserName, "<string>", pCHAR_DATA->m_szUserName, pCHAR_DATA->m_szName, pCHAR_DATA->m_szIp, pChar->m_nChannel, pCHAR_DATA->m_dwUserID, pCHAR_DATA->m_dwCharID )`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L841) **call_expression** `m_pClientManager->SetGaeaID( dwClientID, pChar->m_dwGaeaID )`
- [L844–845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L844-L845) **init_declarator** `* pDBAction = new CSetCharacterOnline( m_pClientManager->GetChaNum(dwClientID) )`
- [L844–845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L844-L845) **new_expression** `new CSetCharacterOnline( m_pClientManager->GetChaNum(dwClientID) )`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L845) **call_expression** `m_pClientManager->GetChaNum(dwClientID)`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L846) **call_expression** `COdbcManager::GetInstance()`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L846) **call_expression** `COdbcManager::GetInstance()->AddJob(pDBAction)`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L849) **binary_expression** `pChar != NULL`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L849) **if_statement** `if( pChar != NULL )`
- [L851–853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L851-L853) **init_declarator** `* pAction2 = new CUserUpdateCha( m_pClientManager->GetUserNum( dwClientID), pChar->m_szName )`
- [L851–853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L851-L853) **new_expression** `new CUserUpdateCha( m_pClientManager->GetUserNum( dwClientID), pChar->m_szName )`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L852) **call_expression** `m_pClientManager->GetUserNum( dwClientID)`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L855) **call_expression** `COdbcManager::GetInstance()`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L855) **call_expression** `COdbcManager::GetInstance()->AddUserJob( (CDbAction*) pAction2 )`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L855) **cast_expression** `(CDbAction*) pAction2`


### CAgentServer::MsgLobbyCharJoinField — [L863–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L863-L891)

`int CAgentServer::MsgLobbyCharJoinField(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L865) **binary_expression** `pMsg == NULL`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L865) **if_statement** `if (pMsg == NULL)`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L865) **return_statement** `return NET_ERROR;`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L867) **binary_expression** `pMsg->dwClient - (DWORD) m_nMaxClient`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L867) **cast_expression** `(DWORD) m_nMaxClient`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L867) **init_declarator** `dwClient = pMsg->dwClient - (DWORD) m_nMaxClient`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L868) **cast_expression** `(NET_GAME_JOIN_FIELDSVR_FB*) pMsg->Buffer`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L868) **init_declarator** `* pMsgJoinFB = (NET_GAME_JOIN_FIELDSVR_FB*) pMsg->Buffer`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L870) **binary_expression** `pMsgJoinFB == NULL`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L870) **if_statement** `if (pMsgJoinFB == NULL)`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L870) **return_statement** `return NET_ERROR;`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L872) **call_expression** `m_pClientManager->GetChannel(dwClient)`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L872) **init_declarator** `nChannel = m_pClientManager->GetChannel(dwClient)`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L874) **call_expression** `CCfg::GetInstance()`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L874) **call_expression** `CCfg::GetInstance()->GetFieldServer ( (int) pMsgJoinFB->dwFieldSVR, nChannel )`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L874) **cast_expression** `(int) pMsgJoinFB->dwFieldSVR`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L874) **init_declarator** `* pField = CCfg::GetInstance()->GetFieldServer ( (int) pMsgJoinFB->dwFieldSVR, nChannel )`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L877) **binary_expression** `pMsgJoinFB->dwGaeaID != m_pClientManager->GetGaeaID(dwClient)`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L877) **call_expression** `m_pClientManager->GetGaeaID(dwClient)`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L877) **if_statement** `if ( pMsgJoinFB->dwGaeaID != m_pClientManager->GetGaeaID(dwClient) )`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L877) **return_statement** `return NET_ERROR;`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L878) **call_expression** `m_pClientManager->SetSlotFieldAgent ( dwClient, pMsgJoinFB->dwSlotFieldAgent )`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L881) **assignment_expression** `MsgConnect.dwGaeaID = m_pClientManager->GetGaeaID(dwClient)`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L881) **call_expression** `m_pClientManager->GetGaeaID(dwClient)`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L882) **assignment_expression** `MsgConnect.dwSlotFieldAgent = m_pClientManager->GetSlotFieldAgent(dwClient)`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L882) **call_expression** `m_pClientManager->GetSlotFieldAgent(dwClient)`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L883) **assignment_expression** `MsgConnect.emType = pMsgJoinFB->emType`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L885) **binary_expression** `MAX_IP_LENGTH+1`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L885) **call_expression** `::StringCchCopy( MsgConnect.szServerIP, MAX_IP_LENGTH+1, pField->szServerIP )`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L886) **assignment_expression** `MsgConnect.nServicePort = pField->nServicePort`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L890) **call_expression** `SendClient ( dwClient, &MsgConnect )`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L890) **return_statement** `return SendClient ( dwClient, &MsgConnect );`


### CAgentServer::MsgSndChaBasicBAInfo — [L897–967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L897-L967)

`void CAgentServer::MsgSndChaBasicBAInfo(MSG_LIST* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L899) **binary_expression** `pMsg == NULL`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L899) **if_statement** `if (pMsg == NULL)`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L899) **return_statement** `return;`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L901) **init_declarator** `dwSndBytes = 0`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L902) **init_declarator** `nUserNum = 0`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L903) **init_declarator** `nSvrGrp = 0`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L904) **init_declarator** `nServerChannel = 0`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L906) **init_declarator** `dwClient = pMsg->dwClient`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L909) **binary_expression** `m_pClientManager->IsAccountPass(dwClient) == false`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L909) **call_expression** `m_pClientManager->IsAccountPass(dwClient)`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L909) **if_statement** `if (m_pClientManager->IsAccountPass(dwClient) == false)`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L911) **call_expression** `CConsoleMessage::GetInstance()`
- [L911–912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L911-L912) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"))`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsg.cpp#L912) **call_expression** `_T("<string>")`
