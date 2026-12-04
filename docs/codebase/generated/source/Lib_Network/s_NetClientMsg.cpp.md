# RanSource/Lib_Network/s_NetClientMsg.cpp

Source: [RanSource/Lib_Network/s_NetClientMsg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp)

- Encoding: `cp949`; lines: 503
- Parsed function definitions: 32; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L9) `s_NetClient.h` — relative-exact: [RanSource/Lib_Network/s_NetClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClient.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L10) `s_CClientConsoleMsg.h` — relative-exact: [RanSource/Lib_Network/s_CClientConsoleMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L11) `stdlib.h` — external/unresolved
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L12) `GLContrlMsg.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLContrlMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlMsg.h)

## Types, fields, declarations, enumerators and macros
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L15-L16) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L14) `#ifdef _DEBUG`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L15) `#define new DEBUG_NEW`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L16) `#endif`

## Function list
- [L19–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L19-L45) `void CNetClient::MessageProcess()` → [`MessageProcess`](../../symbols/78.md#sym-7860c4b033da4bc884ff7eeaf9b09f4a52904a01)
- [L47–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L47-L67) `void CNetClient::MessageProcessLogin(NET_MSG_GENERIC* nmg)` → [`MessageProcessLogin`](../../symbols/e4.md#sym-e40a2370c07dfba7ebf9edc5e44645fe4d10f507)
- [L69–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L69-L102) `void CNetClient::MessageProcessGame(NET_MSG_GENERIC* nmg)` → [`MessageProcessGame`](../../symbols/67.md#sym-673dd5386943bac1b6d3aef7456841078e36ce00)
- [L108–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L108-L126) `int CNetClient::MsgConnectClientToField(NET_MSG_GENERIC* nmg)` → [`MsgConnectClientToField`](../../symbols/af.md#sym-af31ff363ace4a81b822812f6a91bf1a4d9ec7ff)
- [L128–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L128-L132) `void CNetClient::MsgRandomNum(NET_MSG_GENERIC* nmg)` → [`MsgRandomNum`](../../symbols/11.md#sym-11ccdc73261fbe542083908eaee8d34700bdd43e)
- [L135–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L135-L144) `void CNetClient::MsgCryptKey(NET_MSG_GENERIC* nmg)` → [`MsgCryptKey`](../../symbols/bf.md#sym-bf6ebc27672cf624fb3427c61f8ccc67b3f6b6d5)
- [L147–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L147-L156) `int CNetClient::MsgVersionInfo(NET_MSG_GENERIC* nmg)` → [`MsgVersionInfo`](../../symbols/f7.md#sym-f756a029fe9e552757a9ba57bfa18847de14ba17)
- [L159–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L159-L169) `int CNetClient::MsgEncryptKey(NET_MSG_GENERIC* nmg)` → [`MsgEncryptKey`](../../symbols/9d.md#sym-9d05d290445bc6511859913ec17e8c8a6f5c222f)
- [L171–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L171-L181) `void CNetClient::MsgChaBAInfo(NET_MSG_GENERIC* nmg)` → [`MsgChaBAInfo`](../../symbols/56.md#sym-5660ace08e1104d47e65233330df4530a4466fee)
- [L183–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L183-L186) `void CNetClient::MsgGameSvrInfoEnd(NET_MSG_GENERIC* nmg)` → [`MsgGameSvrInfoEnd`](../../symbols/46.md#sym-46ecd5e3e59f8496c421f1ffa4ae83dbc9555892)
- [L192–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L192-L208) `void CNetClient::MsgGameSvrInfo(NET_MSG_GENERIC* nmg)` → [`MsgGameSvrInfo`](../../symbols/c8.md#sym-c81244330993c335e514e264ed22c9630d46dedb)
- [L211–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L211-L221) `void CNetClient::MsgNewVersionDown()` → [`MsgNewVersionDown`](../../symbols/d0.md#sym-d0cf7c1defe5b560ce80b59d18b8297ed4ce0634)
- [L223–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L223-L232) `void CNetClient::RegisterNewAccount(void)` → [`RegisterNewAccount`](../../symbols/92.md#sym-924364a2e914d68471f1cfbb40653079625404e9)
- [L235–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L235-L245) `void CNetClient::MsgLoginFeedBack(NET_MSG_GENERIC* nmg)` → [`MsgLoginFeedBack`](../../symbols/79.md#sym-7998c3d9c76011046f636df8731ae05bce9d38aa)
- [L248–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L248-L255) `void CNetClient::MsgChat(NET_MSG_GENERIC* nmg)` → [`MsgChat`](../../symbols/d4.md#sym-d4a4df72470e7a994a77d9710873561b49980413)
- [L261–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L261-L268) `int CNetClient::SndChaBasicInfo(int nChaNum)` → [`SndChaBasicInfo`](../../symbols/6e.md#sym-6e1de90ef9d12b71750bde69107079644b2ea272)
- [L271–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L271-L279) `int CNetClient::SndVersion(int nGameProgramVer, int nPatchProgramVer)` → [`SndVersion`](../../symbols/b8.md#sym-b81a7753867345bce7145a15703c3a9492d54672)
- [L281–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L281-L303) `int CNetClient::SndHeartbeat()` → [`SndHeartbeat`](../../symbols/f6.md#sym-f66bdc36020cfc59c602aa4fb267d323186660bc)
- [L305–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L305-L311) `int CNetClient::SndVersion(void)` → [`SndVersion`](../../symbols/b8.md#sym-b81a7753867345bce7145a15703c3a9492d54672)
- [L314–334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L314-L334) `int CNetClient::SndReqServerInfo(void)` → [`SndReqServerInfo`](../../symbols/fc.md#sym-fcaa169a74d9c1d35ff0e4ad761e6431a93fb452)
- [L336–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L336-L341) `int CNetClient::SndChaAllBasicInfo()` → [`SndChaAllBasicInfo`](../../symbols/be.md#sym-be39b190d5bc229906b0c018840bb6dc9c767572)
- [L344–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L344-L366) `int CNetClient::SndCreateChaInfo( int nIndex, WORD wSchool, WORD wFace, WORD wHair, WORD wHairColor, WORD wSex, float fScaleRange, const char* strChaName )` → [`SndCreateChaInfo`](../../symbols/37.md#sym-37bf863dca37cdb44b0917844a3659af7898660d)
- [L369–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L369-L378) `int CNetClient::SndRequestUserInfo(void)` → [`SndRequestUserInfo`](../../symbols/b1.md#sym-b1a7a61df56827f2fe7deb045c5cd05c085aeedb)
- [L384–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L384-L388) `int CNetClient::SndRequestRandomKey(void)` → [`SndRequestRandomKey`](../../symbols/7e.md#sym-7ef3cf36c9156792ff540395de9d2cc098322c44)
- [L392–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L392-L399) `int CNetClient::SndGameJoin(int nChaNum)` → [`SndGameJoin`](../../symbols/c7.md#sym-c7cce293df1cfc31c00cb3469300f4b18d07947a)
- [L402–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L402-L415) `int CNetClient::SndChatNormal (const char* szName, const char* szMsg, SITEMLINK* pItemLink )` → [`SndChatNormal`](../../symbols/e2.md#sym-e234a3bb9e59c4609d61699164f78306153fad60)
- [L418–430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L418-L430) `int CNetClient::SndChatParty ( const char* szMsg, SITEMLINK* pItemLink )` → [`SndChatParty`](../../symbols/31.md#sym-317ae98c41ff29ffeba436d253c54f7e4e215304)
- [L433–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L433-L446) `int CNetClient::SndChatPrivate( const char* szName, const char* szMsg, SITEMLINK* pItemLink )` → [`SndChatPrivate`](../../symbols/9e.md#sym-9e2f028d8eeec3ffe3a5be6aeb5a0c63fb6604f7)
- [L449–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L449-L461) `int CNetClient::SndChatGuild( const char* szMsg, SITEMLINK* pItemLink )` → [`SndChatGuild`](../../symbols/d8.md#sym-d82f4c7225262fd2d6b271ad54dc02e1dd804c6c)
- [L464–476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L464-L476) `int CNetClient::SndChatAlliance( const char* szMsg, SITEMLINK* pItemLink )` → [`SndChatAlliance`](../../symbols/0a.md#sym-0ad07d46e6c2b3d5368943c17427248d6204f674)
- [L479–491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L479-L491) `int CNetClient::SndChatRegional( const char* szMsg, SITEMLINK* pItemLink )` → [`SndChatRegional`](../../symbols/d4.md#sym-d412522c888663ca31b2f147d27f076031000404)
- [L496–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L496-L502) `int CNetClient::SndEventLottery(const char* szLotteryName)` → [`SndEventLottery`](../../symbols/68.md#sym-6817e0c29f0b2de0567398e7dde1e08e2d7bfedc)

### CNetClient::MessageProcess — [L19–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L19-L45)

`void CNetClient::MessageProcess()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L21) **init_declarator** `* pNmg = NULL`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L22) **while_statement** `while (true)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L24) **assignment_expression** `pNmg = (NET_MSG_GENERIC*) IsValid()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L24) **call_expression** `IsValid()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L24) **cast_expression** `(NET_MSG_GENERIC*) IsValid()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L25) **binary_expression** `NULL == pNmg`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L25) **if_statement** `if (NULL == pNmg)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L26) **break_statement** `break;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L28) **switch_statement** `switch (m_nClientNetState)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L30) **case_statement** `case NET_STATE_LOGIN`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L31) **call_expression** `MessageProcessLogin(pNmg)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L32) **break_statement** `break;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L33) **case_statement** `case NET_STATE_AGENT`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L34) **case_statement** `case NET_STATE_FIELD`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L35) **case_statement** `case NET_STATE_BOARD`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L36) **call_expression** `MessageProcessGame(pNmg)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L37) **break_statement** `break;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L38) **case_statement** `case NET_STATE_CTRL`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L39) **break_statement** `break;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L40) **case_statement** `default`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L41) **break_statement** `break;`

### CNetClient::MessageProcessLogin — [L47–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L47-L67)

`void CNetClient::MessageProcessLogin(NET_MSG_GENERIC* nmg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L49) **switch_statement** `switch(nmg->nType)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L52) **case_statement** `case NET_MSG_SND_GAME_SVR`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L53) **call_expression** `MsgGameSvrInfo(nmg)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L54) **break_statement** `break;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L55) **case_statement** `case NET_MSG_SND_GAME_SVR_END`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L56) **call_expression** `MsgGameSvrInfoEnd(nmg)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L57) **break_statement** `break;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L58) **case_statement** `case NET_MSG_VERSION_INFO`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L59) **call_expression** `MsgVersionInfo(nmg)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L60) **break_statement** `break;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L61) **case_statement** `case NET_MSG_SND_ENCRYPT_KEY`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L62) **call_expression** `MsgEncryptKey(nmg)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L63) **break_statement** `break;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L64) **case_statement** `default`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L65) **break_statement** `break;`

### CNetClient::MessageProcessGame — [L69–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L69-L102)

`void CNetClient::MessageProcessGame(NET_MSG_GENERIC* nmg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L71) **switch_statement** `switch (nmg->nType)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L74) **case_statement** `case NET_MSG_VERSION_INFO`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L75) **call_expression** `MsgVersionInfo(nmg)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L76) **break_statement** `break;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L77) **case_statement** `case NET_MSG_SND_CRYT_KEY`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L78) **call_expression** `MsgCryptKey(nmg)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L79) **break_statement** `break;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L80) **case_statement** `case NET_MSG_RANDOM_NUM`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L81) **call_expression** `MsgRandomNum(nmg)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L82) **break_statement** `break;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L83) **case_statement** `case NET_MSG_HEARTBEAT_CLIENT_REQ`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L84) **call_expression** `SndHeartbeat()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L85) **break_statement** `break;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L86) **case_statement** `case NET_MSG_CONNECT_CLIENT_FIELD`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L87) **call_expression** `MsgConnectClientToField(nmg)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L88) **break_statement** `break;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L89) **case_statement** `case NET_MSG_SND_ENCRYPT_KEY`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L90) **call_expression** `MsgEncryptKey(nmg)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L91) **break_statement** `break;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L92) **case_statement** `default`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L95) **binary_expression** `nmg->nType > NET_MSG_LOBBY`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L95) **if_statement** `if ( nmg->nType > NET_MSG_LOBBY )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L97) **call_expression** `m_pGlobalStage->MsgProcess ( nmg )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L97) **if_statement** `if ( m_pGlobalStage )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L100) **break_statement** `break;`

### CNetClient::MsgConnectClientToField — [L108–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L108-L126)

`int CNetClient::MsgConnectClientToField(NET_MSG_GENERIC* nmg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L111) **cast_expression** `(NET_CONNECT_CLIENT_TO_FIELD*) nmg`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L111) **init_declarator** `* pMsgConnect = (NET_CONNECT_CLIENT_TO_FIELD*) nmg`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L113) **assignment_expression** `nRetCode = ConnectFieldServer ( pMsgConnect->szServerIP, pMsgConnect->nServicePort )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L113) **call_expression** `ConnectFieldServer ( pMsgConnect->szServerIP, pMsgConnect->nServicePort )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L114) **binary_expression** `nRetCode != NET_OK`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L114) **if_statement** `if ( nRetCode != NET_OK )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L114) **return_statement** `return NET_ERROR;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L116) **call_expression** `SetGaeaID (pMsgConnect->dwGaeaID)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L117) **call_expression** `m_pNetField->SetGaeaID(pMsgConnect->dwGaeaID)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L120) **assignment_expression** `MsgIdentity.emType = pMsgConnect->emType`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L121) **assignment_expression** `MsgIdentity.dwGaeaID = pMsgConnect->dwGaeaID`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L122) **assignment_expression** `MsgIdentity.dwSlotFieldAgent = pMsgConnect->dwSlotFieldAgent`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L123) **assignment_expression** `MsgIdentity.ck = m_ck`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L125) **call_expression** `SendToFieldNormal ( (char*) &MsgIdentity, MsgIdentity.nmg.dwSize)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L125) **cast_expression** `(char*) &MsgIdentity`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L125) **return_statement** `return SendToFieldNormal ( (char*) &MsgIdentity, MsgIdentity.nmg.dwSize);`

### CNetClient::MsgRandomNum — [L128–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L128-L132)

`void CNetClient::MsgRandomNum(NET_MSG_GENERIC* nmg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L130) **cast_expression** `(NET_RANDOMPASS_NUMBER*) nmg`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L130) **init_declarator** `* pMsg = (NET_RANDOMPASS_NUMBER*) nmg`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L131) **assignment_expression** `m_nRandomNumber = pMsg->nRandomNumber`

### CNetClient::MsgCryptKey — [L135–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L135-L144)

`void CNetClient::MsgCryptKey(NET_MSG_GENERIC* nmg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L138) **assignment_expression** `nck = reinterpret_cast<NET_CRYPT_KEY*> (nmg)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L138) **call_expression** `reinterpret_cast<NET_CRYPT_KEY*> (nmg)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L141) **assignment_expression** `m_ck.nKey = 1`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L142) **assignment_expression** `m_ck.nKeyDirection = 1`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L143) **assignment_expression** `m_bKeyReceived = TRUE`

### CNetClient::MsgVersionInfo — [L147–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L147-L156)

`int CNetClient::MsgVersionInfo(NET_MSG_GENERIC* nmg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L150) **assignment_expression** `ncv = reinterpret_cast<NET_CLIENT_VERSION*> (nmg)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L150) **call_expression** `reinterpret_cast<NET_CLIENT_VERSION*> (nmg)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L152) **assignment_expression** `m_nGameProgramVer = ncv->nGameProgramVer`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L153) **assignment_expression** `m_nPatchProgramVer = ncv->nPatchProgramVer`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L155) **return_statement** `return 0;`

### CNetClient::MsgEncryptKey — [L159–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L159-L169)

`int CNetClient::MsgEncryptKey(NET_MSG_GENERIC* nmg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L162) **assignment_expression** `ncv = reinterpret_cast<NET_ENCRYPT_KEY*> (nmg)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L162) **call_expression** `reinterpret_cast<NET_ENCRYPT_KEY*> (nmg)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L164) **binary_expression** `ENCRYPT_KEY+1`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L164) **call_expression** `StringCchCopy(m_szEncryptKey, ENCRYPT_KEY+1, ncv->szEncryptKey)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L165) **binary_expression** `ENCRYPT_KEY+1`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L165) **call_expression** `StringCchCopy(m_szEncryptKeyHeart, ENCRYPT_KEY+1, ncv->szEncryptKey)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L167) **return_statement** `return 0;`

### CNetClient::MsgChaBAInfo — [L171–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L171-L181)

`void CNetClient::MsgChaBAInfo(NET_MSG_GENERIC* nmg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L174) **assignment_expression** `ncbi = (NET_CHA_BBA_INFO*) nmg`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L174) **cast_expression** `(NET_CHA_BBA_INFO*) nmg`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L176) **binary_expression** `i < ncbi->nChaSNum`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L176) **for_statement** `for (int i=0; i < ncbi->nChaSNum; i++)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L176) **init_declarator** `i=0`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L176) **update_expression** `i++`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L178) **call_expression** `SndChaBasicInfo(ncbi->nChaNum[i])`

### CNetClient::MsgGameSvrInfoEnd — [L183–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L183-L186)

`void CNetClient::MsgGameSvrInfoEnd(NET_MSG_GENERIC* nmg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L185) **assignment_expression** `m_bGameServerInfoEnd = TRUE`

### CNetClient::MsgGameSvrInfo — [L192–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L192-L208)

`void CNetClient::MsgGameSvrInfo(NET_MSG_GENERIC* nmg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L194) **binary_expression** `nmg == NULL`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L194) **if_statement** `if (nmg == NULL)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L194) **return_statement** `return;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L196) **init_declarator** `* ncil = NULL`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L197) **assignment_expression** `ncil = reinterpret_cast<NET_CUR_INFO_LOGIN*> (nmg)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L197) **call_expression** `reinterpret_cast<NET_CUR_INFO_LOGIN*> (nmg)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L199) **binary_expression** `(ncil->gscil.nServerGroup >= MAX_SERVER_GROUP) \|\| (ncil->gscil.nServerNumber >= MAX_CHANNEL_NUMBER)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L199) **binary_expression** `ncil->gscil.nServerGroup >= MAX_SERVER_GROUP`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L199) **binary_expression** `ncil->gscil.nServerNumber >= MAX_CHANNEL_NUMBER`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L199) **if_statement** `if ((ncil->gscil.nServerGroup >= MAX_SERVER_GROUP) \|\| (ncil->gscil.nServerNumber >= MAX_CHANNEL_NUMBER))`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L201) **return_statement** `return;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L205) **assignment_expression** `m_sGame[ncil->gscil.nServerGroup][ncil->gscil.nServerNumber] = ncil->gscil`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L206) **call_expression** `TRACE(_T("<string>"))`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L206) **call_expression** `_T("<string>")`

### CNetClient::MsgNewVersionDown — [L211–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L211-L221)

`void CNetClient::MsgNewVersionDown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CNetClient::RegisterNewAccount — [L223–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L223-L232)

`void CNetClient::RegisterNewAccount(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CNetClient::MsgLoginFeedBack — [L235–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L235-L245)

`void CNetClient::MsgLoginFeedBack(NET_MSG_GENERIC* nmg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L238) **assignment_expression** `nlfd = (NET_LOGIN_FEEDBACK_DATA *) nmg`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L238) **cast_expression** `(NET_LOGIN_FEEDBACK_DATA *) nmg`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L240) **assignment_expression** `m_nGameProgramVer = nlfd->nGameProgramVer`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L241) **assignment_expression** `m_nPatchProgramVer = nlfd->nPatchProgramVer`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L243) **call_expression** `CDebugSet::ToView ( "<string>", nlfd->nResult )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L244) **call_expression** `m_pGlobalStage->MsgProcess ( nmg )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L244) **if_statement** `if ( m_pGlobalStage )`

### CNetClient::MsgChat — [L248–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L248-L255)

`void CNetClient::MsgChat(NET_MSG_GENERIC* nmg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CNetClient::SndChaBasicInfo — [L261–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L261-L268)

`int CNetClient::SndChaBasicInfo(int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L264) **assignment_expression** `ncbi.nmg.nType = NET_MSG_REQ_CHA_BINFO`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L265) **assignment_expression** `ncbi.nChaNum = nChaNum`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L267) **call_expression** `Send((char *) &ncbi)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L267) **cast_expression** `(char *) &ncbi`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L267) **return_statement** `return Send((char *) &ncbi);`

### CNetClient::SndVersion — [L271–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L271-L279)

`int CNetClient::SndVersion(int nGameProgramVer, int nPatchProgramVer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L274) **assignment_expression** `ncv.nmg.nType = NET_MSG_VERSION_INFO`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L275) **assignment_expression** `ncv.nPatchProgramVer = nPatchProgramVer`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L276) **assignment_expression** `ncv.nGameProgramVer = nGameProgramVer`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L278) **call_expression** `Send(reinterpret_cast<char *> (&ncv))`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L278) **call_expression** `reinterpret_cast<char *> (&ncv)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L278) **return_statement** `return Send(reinterpret_cast<char *> (&ncv));`

### CNetClient::SndHeartbeat — [L281–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L281-L303)

`int CNetClient::SndHeartbeat()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L285) **switch_statement** `switch ( m_nClientNetState )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L287) **case_statement** `case NET_STATE_LOGIN`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L288) **call_expression** `Send( reinterpret_cast<char *> (&msg), msg.nmg.dwSize )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L288) **call_expression** `reinterpret_cast<char *> (&msg)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L288) **return_statement** `return Send( reinterpret_cast<char *> (&msg), msg.nmg.dwSize );`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L289) **case_statement** `case NET_STATE_AGENT`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L291) **binary_expression** `ENCRYPT_KEY+1`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L291) **call_expression** `m_Tea.encrypt (m_szEncryptKeyHeart, ENCRYPT_KEY+1)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L294) **binary_expression** `ENCRYPT_KEY+1`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L294) **call_expression** `memcpy( msg.szEnCrypt, m_szEncryptKeyHeart, ENCRYPT_KEY+1 )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L296) **call_expression** `SendToAgent( reinterpret_cast<char *> (&msg), msg.nmg.dwSize )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L296) **call_expression** `reinterpret_cast<char *> (&msg)`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L296) **return_statement** `return SendToAgent( reinterpret_cast<char *> (&msg), msg.nmg.dwSize );`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L298) **case_statement** `case NET_STATE_FIELD`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L299) **call_expression** `SendToField( reinterpret_cast<char *> (&msg), msg.nmg.dwSize )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L299) **call_expression** `reinterpret_cast<char *> (&msg)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L299) **return_statement** `return SendToField( reinterpret_cast<char *> (&msg), msg.nmg.dwSize );`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L300) **case_statement** `default`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L301) **return_statement** `return 0;`

### CNetClient::SndVersion — [L305–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L305-L311)

`int CNetClient::SndVersion(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L310) **call_expression** `SndVersion( m_nGameProgramVer, m_nPatchProgramVer )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L310) **return_statement** `return SndVersion( m_nGameProgramVer, m_nPatchProgramVer );`

### CNetClient::SndReqServerInfo — [L314–334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L314-L334)

`int CNetClient::SndReqServerInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L317) **binary_expression** `i<MAX_SERVER_GROUP`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L317) **for_statement** `for ( int i=0; i<MAX_SERVER_GROUP; i++)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L317) **init_declarator** `i=0`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L317) **update_expression** `i++`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L319) **binary_expression** `j<MAX_SERVER_NUMBER`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L319) **for_statement** `for ( int j=0; j<MAX_SERVER_NUMBER; j++)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L319) **init_declarator** `j=0`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L319) **update_expression** `j++`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L321) **call_expression** `::SecureZeroMemory(&m_sGame[i][j], sizeof(G_SERVER_CUR_INFO_LOGIN))`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L321) **sizeof_expression** `sizeof(G_SERVER_CUR_INFO_LOGIN)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L325) **assignment_expression** `m_bGameServerInfoEnd = FALSE`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L330) **assignment_expression** `nSize = sizeof(NET_MSG_GENERIC)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L330) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L331) **assignment_expression** `nmg.dwSize = (DWORD) nSize`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L331) **cast_expression** `(DWORD) nSize`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L332) **assignment_expression** `nmg.nType = NET_MSG_REQ_GAME_SVR`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L333) **call_expression** `Send( (char *) &nmg, nSize )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L333) **cast_expression** `(char *) &nmg`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L333) **return_statement** `return Send( (char *) &nmg, nSize );`

### CNetClient::SndChaAllBasicInfo — [L336–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L336-L341)

`int CNetClient::SndChaAllBasicInfo()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L340) **call_expression** `Send((char *) &ncrbi)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L340) **cast_expression** `(char *) &ncrbi`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L340) **return_statement** `return Send((char *) &ncrbi);`

### CNetClient::SndCreateChaInfo — [L344–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L344-L366)

`int CNetClient::SndCreateChaInfo( int nIndex, WORD wSchool, WORD wFace, WORD wHair, WORD wHairColor, WORD wSex, float fScaleRange, const char* strChaName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L356) **assignment_expression** `nnc.nIndex = nIndex`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L357) **assignment_expression** `nnc.wSchool = wSchool`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L358) **assignment_expression** `nnc.wFace = wFace`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L359) **assignment_expression** `nnc.wHair = wHair`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L360) **assignment_expression** `nnc.wHairColor = wHairColor`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L361) **assignment_expression** `nnc.wSex = wSex`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L362) **assignment_expression** `nnc.fScaleRange = fScaleRange`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L363) **binary_expression** `CHR_ID_LENGTH+1`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L363) **call_expression** `::StringCchCopy( nnc.szChaName, CHR_ID_LENGTH+1, strChaName )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L365) **call_expression** `Send((char *) &nnc)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L365) **cast_expression** `(char *) &nnc`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L365) **return_statement** `return Send((char *) &nnc);`

### CNetClient::SndRequestUserInfo — [L369–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L369-L378)

`int CNetClient::SndRequestUserInfo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L373) **assignment_expression** `nSize = sizeof(NET_MSG_GENERIC)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L373) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L374) **assignment_expression** `nmg.dwSize = (DWORD) nSize`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L374) **cast_expression** `(DWORD) nSize`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L375) **assignment_expression** `nmg.nType = NET_MSG_REQ_USER_INFO`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L377) **call_expression** `Send((char *) &nmg)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L377) **cast_expression** `(char *) &nmg`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L377) **return_statement** `return Send((char *) &nmg);`

### CNetClient::SndRequestRandomKey — [L384–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L384-L388)

`int CNetClient::SndRequestRandomKey(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L387) **call_expression** `Send((char*) &msg)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L387) **cast_expression** `(char*) &msg`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L387) **return_statement** `return Send((char*) &msg);`

### CNetClient::SndGameJoin — [L392–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L392-L399)

`int CNetClient::SndGameJoin(int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L395) **assignment_expression** `ngj.nmg.nType = NET_MSG_LOBBY_GAME_JOIN`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L396) **assignment_expression** `ngj.nChaNum = nChaNum`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L398) **call_expression** `Send((char*) &ngj)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L398) **cast_expression** `(char*) &ngj`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L398) **return_statement** `return Send((char*) &ngj);`

### CNetClient::SndChatNormal — [L402–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L402-L415)

`int CNetClient::SndChatNormal (const char* szName, const char* szMsg, SITEMLINK* pItemLink )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L405) **assignment_expression** `nc.nmg.nType = NET_MSG_CHAT`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L406) **assignment_expression** `nc.emType = CHAT_TYPE_NORMAL`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L407) **binary_expression** `CHR_ID_LENGTH+1`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L407) **call_expression** `::StringCchCopy(nc.szName, CHR_ID_LENGTH+1, szName)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L408) **binary_expression** `CHAT_MSG_SIZE+1`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L408) **call_expression** `::StringCchCopy(nc.szChatMsg, CHAT_MSG_SIZE+1, szMsg)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L411) **if_statement** `if ( pItemLink )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L412) **assignment_expression** `nc.sItemLink = *pItemLink`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L414) **call_expression** `Send((char*) &nc)`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L414) **cast_expression** `(char*) &nc`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L414) **return_statement** `return Send((char*) &nc);`

### CNetClient::SndChatParty — [L418–430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L418-L430)

`int CNetClient::SndChatParty ( const char* szMsg, SITEMLINK* pItemLink )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L421) **assignment_expression** `nc.nmg.nType = NET_MSG_CHAT`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L422) **assignment_expression** `nc.emType = CHAT_TYPE_PARTY`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L423) **binary_expression** `CHAT_MSG_SIZE+1`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L423) **call_expression** `::StringCchCopy(nc.szChatMsg, CHAT_MSG_SIZE+1, szMsg)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L426) **if_statement** `if ( pItemLink )`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L427) **assignment_expression** `nc.sItemLink = *pItemLink`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L429) **call_expression** `Send((char*) &nc)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L429) **cast_expression** `(char*) &nc`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L429) **return_statement** `return Send((char*) &nc);`

### CNetClient::SndChatPrivate — [L433–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L433-L446)

`int CNetClient::SndChatPrivate( const char* szName, const char* szMsg, SITEMLINK* pItemLink )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L436) **assignment_expression** `nc.nmg.nType = NET_MSG_CHAT`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L437) **assignment_expression** `nc.emType = CHAT_TYPE_PRIVATE`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L438) **binary_expression** `CHR_ID_LENGTH+1`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L438) **call_expression** `::StringCchCopy(nc.szName, CHR_ID_LENGTH+1, szName)`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L439) **binary_expression** `CHAT_MSG_SIZE+1`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L439) **call_expression** `::StringCchCopy(nc.szChatMsg, CHAT_MSG_SIZE+1, szMsg)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L442) **if_statement** `if ( pItemLink )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L443) **assignment_expression** `nc.sItemLink = *pItemLink`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L445) **call_expression** `Send((char*) &nc)`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L445) **cast_expression** `(char*) &nc`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L445) **return_statement** `return Send((char*) &nc);`

### CNetClient::SndChatGuild — [L449–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L449-L461)

`int CNetClient::SndChatGuild( const char* szMsg, SITEMLINK* pItemLink )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L452) **assignment_expression** `nc.nmg.nType = NET_MSG_CHAT`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L453) **assignment_expression** `nc.emType = CHAT_TYPE_GUILD`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L454) **binary_expression** `CHAT_MSG_SIZE+1`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L454) **call_expression** `::StringCchCopy(nc.szChatMsg, CHAT_MSG_SIZE+1, szMsg)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L457) **if_statement** `if ( pItemLink )`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L458) **assignment_expression** `nc.sItemLink = *pItemLink`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L460) **call_expression** `Send((char*) &nc)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L460) **cast_expression** `(char*) &nc`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L460) **return_statement** `return Send((char*) &nc);`

### CNetClient::SndChatAlliance — [L464–476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L464-L476)

`int CNetClient::SndChatAlliance( const char* szMsg, SITEMLINK* pItemLink )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L467) **assignment_expression** `nc.nmg.nType = NET_MSG_CHAT`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L468) **assignment_expression** `nc.emType = CHAT_TYPE_ALLIANCE`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L469) **binary_expression** `CHAT_MSG_SIZE+1`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L469) **call_expression** `::StringCchCopy(nc.szChatMsg, CHAT_MSG_SIZE+1, szMsg)`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L472) **if_statement** `if ( pItemLink )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L473) **assignment_expression** `nc.sItemLink = *pItemLink`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L475) **call_expression** `Send((char*) &nc)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L475) **cast_expression** `(char*) &nc`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L475) **return_statement** `return Send((char*) &nc);`

### CNetClient::SndChatRegional — [L479–491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L479-L491)

`int CNetClient::SndChatRegional( const char* szMsg, SITEMLINK* pItemLink )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L482) **assignment_expression** `nc.nmg.nType = NET_MSG_CHAT`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L483) **assignment_expression** `nc.emType = CHAT_TYPE_REGIONAL`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L484) **binary_expression** `CHAT_MSG_SIZE+1`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L484) **call_expression** `::StringCchCopy(nc.szChatMsg, CHAT_MSG_SIZE+1, szMsg)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L487) **if_statement** `if ( pItemLink )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L488) **assignment_expression** `nc.sItemLink = *pItemLink`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L490) **call_expression** `Send((char*) &nc)`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L490) **cast_expression** `(char*) &nc`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L490) **return_statement** `return Send((char*) &nc);`

### CNetClient::SndEventLottery — [L496–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L496-L502)

`int CNetClient::SndEventLottery(const char* szLotteryName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L499) **call_expression** `::StringCchCopy(msg.szLotteryName, 11, szLotteryName)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L501) **call_expression** `Send((char*) &msg)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L501) **cast_expression** `(char*) &msg`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L501) **return_statement** `return Send((char*) &msg);`

## Call-name cross-reference candidates
- [`ConnectFieldServer`](../../symbols/b7.md#sym-b7c1dd50ce084936785ae3727941730e5cbf39ea): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L113)
- [`IsValid`](../../symbols/d7.md#sym-d782a984970357209543199b61c548dc5f4dcaa1): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L24)
- [`MessageProcessGame`](../../symbols/67.md#sym-673dd5386943bac1b6d3aef7456841078e36ce00): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L36)
- [`MessageProcessLogin`](../../symbols/e4.md#sym-e40a2370c07dfba7ebf9edc5e44645fe4d10f507): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L31)
- [`MsgConnectClientToField`](../../symbols/af.md#sym-af31ff363ace4a81b822812f6a91bf1a4d9ec7ff): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L87)
- [`MsgCryptKey`](../../symbols/bf.md#sym-bf6ebc27672cf624fb3427c61f8ccc67b3f6b6d5): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L78)
- [`MsgEncryptKey`](../../symbols/9d.md#sym-9d05d290445bc6511859913ec17e8c8a6f5c222f): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L62), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L90)
- [`MsgGameSvrInfo`](../../symbols/c8.md#sym-c81244330993c335e514e264ed22c9630d46dedb): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L53)
- [`MsgGameSvrInfoEnd`](../../symbols/46.md#sym-46ecd5e3e59f8496c421f1ffa4ae83dbc9555892): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L56)
- [`MsgProcess`](../../symbols/68.md#sym-6844d119ecb933e271afac4f8aa7003cf541e4d8): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L97), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L244)
- [`MsgRandomNum`](../../symbols/11.md#sym-11ccdc73261fbe542083908eaee8d34700bdd43e): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L81)
- [`MsgVersionInfo`](../../symbols/f7.md#sym-f756a029fe9e552757a9ba57bfa18847de14ba17): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L59), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L75)
- [`SecureZeroMemory`](../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L321)
- [`Send`](../../symbols/9b.md#sym-9bc2575c3930437e80555f78757b783c842e8e66): [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L267), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L278), [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L288), [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L333), [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L340), [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L365), [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L377), [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L387), [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L398), [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L414), [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L429), [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L445), [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L460), [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L475), [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L490), [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L501)
- [`SendToAgent`](../../symbols/0e.md#sym-0e12f7d8535d64251021dd317139a0461657ca72): [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L296)
- [`SendToField`](../../symbols/cb.md#sym-cb4694ec131ed26671dad15d9063f9f5a6fc4c6f): [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L299)
- [`SendToFieldNormal`](../../symbols/82.md#sym-82debb30dc2d64ea470a26208f49a639672d8fba): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L125)
- [`SetGaeaID`](../../symbols/43.md#sym-43bca1a4004c0b6930ae16f925bde6670fa5a450): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L116), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L117)
- [`SndChaBasicInfo`](../../symbols/6e.md#sym-6e1de90ef9d12b71750bde69107079644b2ea272): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L178)
- [`SndHeartbeat`](../../symbols/f6.md#sym-f66bdc36020cfc59c602aa4fb267d323186660bc): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L84)
- [`SndVersion`](../../symbols/b8.md#sym-b81a7753867345bce7145a15703c3a9492d54672): [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L310)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L164), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L165), [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L363), [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L407), [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L408), [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L423), [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L438), [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L439), [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L454), [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L469), [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L484), [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L499)
- [`TRACE`](../../symbols/dd.md#sym-ddf8a55c683ee58c6268b4264acb1d703195d588): [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L206)
- [`ToView`](../../symbols/1b.md#sym-1b4a0a91bb71bc7079ba545a11d0ca97d8de9202): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L243)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L206)
- [`encrypt`](../../symbols/dc.md#sym-dc65dfc08b64ac13cf3fcb3e954576bcc619061e): [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L291)
- [`memcpy`](../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L294)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L138), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L150), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L162), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L197), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L278), [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L288), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L296), [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L299)

## Lexical fallback (review macro or parser coverage)
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L47) `void CNetClient::MessageProcessLogin(NET_MSG_GENERIC* nmg)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L69) `void CNetClient::MessageProcessGame(NET_MSG_GENERIC* nmg)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L108) `int CNetClient::MsgConnectClientToField(NET_MSG_GENERIC* nmg)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L128) `void CNetClient::MsgRandomNum(NET_MSG_GENERIC* nmg)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L135) `void CNetClient::MsgCryptKey(NET_MSG_GENERIC* nmg)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L137) `NET_CRYPT_KEY* nck;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L147) `int CNetClient::MsgVersionInfo(NET_MSG_GENERIC* nmg)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L149) `NET_CLIENT_VERSION* ncv;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L159) `int CNetClient::MsgEncryptKey(NET_MSG_GENERIC* nmg)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L161) `NET_ENCRYPT_KEY* ncv;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L171) `void CNetClient::MsgChaBAInfo(NET_MSG_GENERIC* nmg)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L173) `NET_CHA_BBA_INFO* ncbi;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L183) `void CNetClient::MsgGameSvrInfoEnd(NET_MSG_GENERIC* nmg)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L192) `void CNetClient::MsgGameSvrInfo(NET_MSG_GENERIC* nmg)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L203) `else`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L235) `void CNetClient::MsgLoginFeedBack(NET_MSG_GENERIC* nmg)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L237) `NET_LOGIN_FEEDBACK_DATA* nlfd;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L248) `void CNetClient::MsgChat(NET_MSG_GENERIC* nmg)`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L352) `const char* strChaName )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L402) `int CNetClient::SndChatNormal (const char* szName, const char* szMsg, SITEMLINK* pItemLink )`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L418) `int CNetClient::SndChatParty ( const char* szMsg, SITEMLINK* pItemLink )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L433) `int CNetClient::SndChatPrivate( const char* szName, const char* szMsg, SITEMLINK* pItemLink )`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L449) `int CNetClient::SndChatGuild( const char* szMsg, SITEMLINK* pItemLink )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L464) `int CNetClient::SndChatAlliance( const char* szMsg, SITEMLINK* pItemLink )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L479) `int CNetClient::SndChatRegional( const char* szMsg, SITEMLINK* pItemLink )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsg.cpp#L496) `int CNetClient::SndEventLottery(const char* szLotteryName)`
