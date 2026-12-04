# RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp

Source: [RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp)

- Encoding: `cp949`; lines: 175
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L2) `s_CAgentServer.h` — relative-exact: [RanSource/Lib_Network/s_CAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServer.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L6) `#endif`

## Function list
- [L8–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L8-L41) `void CAgentServer::WriteNprotectLog( DWORD dwClient, DWORD dwResult )` → [`WriteNprotectLog`](../../symbols/a3.md#sym-a32f6e0d9fdd09bd32dfa10403e35207fa252902)
- [L44–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L44-L62) `void CAgentServer::MsgSndGameGuard( DWORD dwClient, NET_GAMEGUARD_AUTH& nga )` → [`MsgSndGameGuard`](../../symbols/b7.md#sym-b7bb638e8029a78880d87b77a91d955ed773537a)
- [L65–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L65-L82) `void CAgentServer::MsgSndGameGuardFirstCheck( DWORD dwClient )` → [`MsgSndGameGuardFirstCheck`](../../symbols/57.md#sym-5729ac97a0e6c0be21b92b1b881c532df328a095)
- [L85–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L85-L100) `void CAgentServer::MsgSndGameGuardSecondCheck( DWORD dwClient )` → [`MsgSndGameGuardSecondCheck`](../../symbols/80.md#sym-807230a556edb0e3b526d4a37df8585008dfcb5d)
- [L103–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L103-L127) `void CAgentServer::MsgGameGuardAnswer( MSG_LIST* pMsg )` → [`MsgGameGuardAnswer`](../../symbols/9d.md#sym-9d973b0075f8ed788dcae0cf27fca4fca1ad5f70)
- [L130–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L130-L151) `void CAgentServer::MsgGameGuardAnswerFirst( MSG_LIST* pMsg )` → [`MsgGameGuardAnswerFirst`](../../symbols/51.md#sym-51c39cb8838bd9011b2defad27b9c1630905ff24)
- [L154–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L154-L175) `void CAgentServer::MsgGameGuardAnswerSecond( MSG_LIST* pMsg )` → [`MsgGameGuardAnswerSecond`](../../symbols/cc.md#sym-ccdb398d677a78fca07ab6fcf2491471fe7464cb)

### CAgentServer::WriteNprotectLog — [L8–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L8-L41)

`void CAgentServer::WriteNprotectLog( DWORD dwClient, DWORD dwResult )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L10) **call_expression** `m_pClientManager->nProtectGetAuthQuery( dwClient )`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L10) **init_declarator** `Query = m_pClientManager->nProtectGetAuthQuery( dwClient )`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L11) **call_expression** `m_pClientManager->nProtectGetAuthAnswer( dwClient )`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L11) **init_declarator** `Answer = m_pClientManager->nProtectGetAuthAnswer( dwClient )`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L13) **init_declarator** `szMsg[MAX_PATH] = {0}`
- [L14–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L14-L27) **call_expression** `StringCchPrintf( szMsg, MAX_PATH, _T("<string>"), m_pClientManager->GetUserID( dwClient ), dwResult, Query.dwIndex, Query.dwValue1, Query.dwValue2, Query.dwValue3, Answer.dwIndex, Answer.dwValue1, Answer.dwValue2, Answer.dwValue3 )`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L17) **call_expression** `_T("<string>")`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L18) **call_expression** `m_pClientManager->GetUserID( dwClient )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L30) **call_expression** `CConsoleMessage::GetInstance()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L30) **call_expression** `CConsoleMessage::GetInstance()->WriteNPROTECT( szMsg )`
- [L34–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L34-L38) **init_declarator** `*pDbAction = new CLogHackProgram( m_pClientManager->GetUserNum( dwClient ), m_pClientManager->GetChaNum( dwClient ), NPROTECT_HACK_NUM, szMsg )`
- [L34–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L34-L38) **new_expression** `new CLogHackProgram( m_pClientManager->GetUserNum( dwClient ), m_pClientManager->GetChaNum( dwClient ), NPROTECT_HACK_NUM, szMsg )`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L35) **call_expression** `m_pClientManager->GetUserNum( dwClient )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L36) **call_expression** `m_pClientManager->GetChaNum( dwClient )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L40) **call_expression** `COdbcManager::GetInstance()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L40) **call_expression** `COdbcManager::GetInstance()->AddLogJob( (CDbAction*) pDbAction )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L40) **cast_expression** `(CDbAction*) pDbAction`

### CAgentServer::MsgSndGameGuard — [L44–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L44-L62)

`void CAgentServer::MsgSndGameGuard( DWORD dwClient, NET_GAMEGUARD_AUTH& nga )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L47) **call_expression** `m_pClientManager->IsOnline( dwClient )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L47) **if_statement** `if (m_pClientManager->IsOnline( dwClient ) && m_pClientManager->nProtectIsFirstCheck( dwClient ) == false)`
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L47-L48) **binary_expression** `m_pClientManager->IsOnline( dwClient ) && m_pClientManager->nProtectIsFirstCheck( dwClient ) == false`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L48) **binary_expression** `m_pClientManager->nProtectIsFirstCheck( dwClient ) == false`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L48) **call_expression** `m_pClientManager->nProtectIsFirstCheck( dwClient )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L50) **call_expression** `m_pClientManager->IsOnline( dwClient )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L50) **if_statement** `if (m_pClientManager->IsOnline( dwClient ) )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L53) **call_expression** `m_pClientManager->nProtectResetAuth( dwClient )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L55) **binary_expression** `m_pClientManager->nProtectSetAuthQuery( dwClient ) == true`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L55) **call_expression** `m_pClientManager->nProtectSetAuthQuery( dwClient )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L55) **if_statement** `if (m_pClientManager->nProtectSetAuthQuery( dwClient ) == true)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L58) **assignment_expression** `nga.ggad = m_pClientManager->nProtectGetAuthQuery( dwClient )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L58) **call_expression** `m_pClientManager->nProtectGetAuthQuery( dwClient )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L59) **call_expression** `SendClient( dwClient, &nga )`

### CAgentServer::MsgSndGameGuardFirstCheck — [L65–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L65-L82)

`void CAgentServer::MsgSndGameGuardFirstCheck( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L67) **binary_expression** `m_bGameGuardAuth == true`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L67) **binary_expression** `m_bGameGuardInit == true`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L67) **binary_expression** `m_bGameGuardInit == true && m_bGameGuardAuth == true`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L67) **if_statement** `if (m_bGameGuardInit == true && m_bGameGuardAuth == true)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L71) **call_expression** `m_pClientManager->nProtectResetAuth(dwClient)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L73) **binary_expression** `m_pClientManager->nProtectSetAuthQuery(dwClient) == true`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L73) **call_expression** `m_pClientManager->nProtectSetAuthQuery(dwClient)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L73) **if_statement** `if (m_pClientManager->nProtectSetAuthQuery(dwClient) == true)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L76) **call_expression** `m_pClientManager->nProtectFirstCheck(dwClient, true)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L78) **assignment_expression** `nga.ggad = m_pClientManager->nProtectGetAuthQuery(dwClient)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L78) **call_expression** `m_pClientManager->nProtectGetAuthQuery(dwClient)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L79) **call_expression** `SendClient(dwClient, &nga)`

### CAgentServer::MsgSndGameGuardSecondCheck — [L85–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L85-L100)

`void CAgentServer::MsgSndGameGuardSecondCheck( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L87) **binary_expression** `m_bGameGuardAuth == true`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L87) **binary_expression** `m_bGameGuardInit == true`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L87) **binary_expression** `m_bGameGuardInit == true && m_bGameGuardAuth == true`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L87) **if_statement** `if (m_bGameGuardInit == true && m_bGameGuardAuth == true)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L91) **call_expression** `m_pClientManager->nProtectResetAuth(dwClient)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L93) **binary_expression** `m_pClientManager->nProtectSetAuthQuery(dwClient) == true`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L93) **call_expression** `m_pClientManager->nProtectSetAuthQuery(dwClient)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L93) **if_statement** `if (m_pClientManager->nProtectSetAuthQuery(dwClient) == true)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L96) **assignment_expression** `nga.ggad = m_pClientManager->nProtectGetAuthQuery(dwClient)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L96) **call_expression** `m_pClientManager->nProtectGetAuthQuery(dwClient)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L97) **call_expression** `SendClient(dwClient, &nga)`

### CAgentServer::MsgGameGuardAnswer — [L103–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L103-L127)

`void CAgentServer::MsgGameGuardAnswer( MSG_LIST* pMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L105) **binary_expression** `pMsg == NULL`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L105) **if_statement** `if (pMsg == NULL)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L105) **return_statement** `return;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L107) **init_declarator** `dwClient = pMsg->dwClient`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L108) **call_expression** `reinterpret_cast<NET_GAMEGUARD_ANSWER*> (pMsg->Buffer)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L108) **init_declarator** `* nga = reinterpret_cast<NET_GAMEGUARD_ANSWER*> (pMsg->Buffer)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L109) **call_expression** `m_pClientManager->nProtectSetAuthAnswer(dwClient, nga->ggad)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L111) **call_expression** `m_pClientManager->GetEncKey( dwClient )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L111) **init_declarator** `* szEncKey = m_pClientManager->GetEncKey( dwClient )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L112) **binary_expression** `_tcslen( szEncKey) > 0`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L112) **call_expression** `_tcslen( szEncKey)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L112) **if_statement** `if ( _tcslen( szEncKey) > 0 )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L114) **binary_expression** `ENCRYPT_KEY+1`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L115) **binary_expression** `sizeof(TCHAR) * ENCRYPT_KEY`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L115) **binary_expression** `sizeof(TCHAR) * ENCRYPT_KEY+1`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L115) **call_expression** `memcpy( szEncryptKey, nga->szEnCrypt, sizeof(TCHAR) * ENCRYPT_KEY+1 )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L115) **sizeof_expression** `sizeof(TCHAR)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L117) **binary_expression** `ENCRYPT_KEY+1`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L117) **call_expression** `m_Tea.decrypt (szEncryptKey, ENCRYPT_KEY+1)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L118) **call_expression** `_tcscmp( szEncryptKey, szEncKey )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L118) **if_statement** `if ( _tcscmp( szEncryptKey, szEncKey ) )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L120) **call_expression** `CConsoleMessage::GetInstance()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L120) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), szEncryptKey, szEncKey, pMsg->dwClient )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L120) **call_expression** `_T("<string>")`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L121) **return_statement** `return;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L125) **call_expression** `m_pClientManager->SetEncKey( dwClient, nga->szEnCrypt )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L126) **call_expression** `m_pClientManager->SetHeartBeat( pMsg->dwClient )`

### CAgentServer::MsgGameGuardAnswerFirst — [L130–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L130-L151)

`void CAgentServer::MsgGameGuardAnswerFirst( MSG_LIST* pMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L132) **binary_expression** `pMsg == NULL`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L132) **if_statement** `if (pMsg == NULL)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L132) **return_statement** `return;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L134) **init_declarator** `dwClient = pMsg->dwClient`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L135) **call_expression** `reinterpret_cast<NET_GAMEGUARD_ANSWER_1*> (pMsg->Buffer)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L135) **init_declarator** `* nga = reinterpret_cast<NET_GAMEGUARD_ANSWER_1*> (pMsg->Buffer)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L136) **call_expression** `m_pClientManager->nProtectSetAuthAnswer(dwClient, nga->ggad)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L138) **call_expression** `m_pClientManager->nProtectCheckAuthAnswer( dwClient )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L138) **init_declarator** `dwResult = m_pClientManager->nProtectCheckAuthAnswer( dwClient )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L139) **binary_expression** `dwResult != 0`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L139) **if_statement** `if ( dwResult != 0)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L143) **call_expression** `WriteNprotectLog( dwClient, dwResult )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L144) **call_expression** `CloseClient( dwClient )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L149) **call_expression** `MsgSndGameGuardSecondCheck( dwClient )`

### CAgentServer::MsgGameGuardAnswerSecond — [L154–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L154-L175)

`void CAgentServer::MsgGameGuardAnswerSecond( MSG_LIST* pMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L156) **binary_expression** `pMsg == NULL`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L156) **if_statement** `if (pMsg == NULL)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L156) **return_statement** `return;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L158) **init_declarator** `dwClient = pMsg->dwClient`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L159) **call_expression** `reinterpret_cast<NET_GAMEGUARD_ANSWER_2*> (pMsg->Buffer)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L159) **init_declarator** `* nga = reinterpret_cast<NET_GAMEGUARD_ANSWER_2*> (pMsg->Buffer)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L160) **call_expression** `m_pClientManager->nProtectSetAuthAnswer(dwClient, nga->ggad)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L162) **call_expression** `m_pClientManager->nProtectCheckAuthAnswer( dwClient )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L162) **init_declarator** `dwResult = m_pClientManager->nProtectCheckAuthAnswer( dwClient )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L163) **binary_expression** `dwResult != 0`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L163) **if_statement** `if (dwResult != 0)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L167) **call_expression** `WriteNprotectLog( dwClient, dwResult )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L168) **call_expression** `CloseClient( dwClient )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L172) **call_expression** `m_pClientManager->nProtectFirstCheck( dwClient, false )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L173) **call_expression** `m_pClientManager->nProtectSetFirstAuthPass( dwClient, true )`

## Call-name cross-reference candidates
- [`AddLogJob`](../../symbols/0b.md#sym-0ba0d59ee3a67bb223c6bda3d090fa5d4238476a): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L40)
- [`CloseClient`](../../symbols/68.md#sym-6829b5fbdc2282b65a003dfef24552a9499684b2): [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L144), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L168)
- [`GetChaNum`](../../symbols/be.md#sym-be23cfe1d5fc23ee58de371d26fb72ea727d1610): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L36)
- [`GetEncKey`](../../symbols/7b.md#sym-7b579364e8a724eedd3e7a29fd8565ec29ae71f0): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L111)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L30), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L40), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L120)
- [`GetUserID`](../../symbols/2f.md#sym-2fbc44262dcb31ee38ec147b4132b8977fb71c7b): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L18)
- [`GetUserNum`](../../symbols/aa.md#sym-aa039c4716176987c555fed0453f86dd42528c6f): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L35)
- [`IsOnline`](../../symbols/08.md#sym-08e225df254df31e8be672c4f626bacc0c758485): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L47), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L50)
- [`MsgSndGameGuardSecondCheck`](../../symbols/80.md#sym-807230a556edb0e3b526d4a37df8585008dfcb5d): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L149)
- [`SendClient`](../../symbols/97.md#sym-97a09109a9f0dd60ee7ec7a57a29a782cbf9338d): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L59), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L79), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L97)
- [`SetEncKey`](../../symbols/8b.md#sym-8bab9fc5d5d7158d3aedb01fecca287178c0af61): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L125)
- [`SetHeartBeat`](../../symbols/58.md#sym-588a051f28f16cef69ad5602fdb2d3befbff09e3): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L126)
- [`StringCchPrintf`](../../symbols/87.md#sym-875b1188d6875d70f3230b4b60eac10400b87a6e): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L14)
- [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L120)
- [`WriteNPROTECT`](../../symbols/b0.md#sym-b00e3357ec39ab414b929102b5993fc6bfe4bf71): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L30)
- [`WriteNprotectLog`](../../symbols/a3.md#sym-a32f6e0d9fdd09bd32dfa10403e35207fa252902): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L143), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L167)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L17), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L120)
- [`_tcscmp`](../../symbols/c9.md#sym-c968051fc139e045cdcd14a3bf2692aa763bf6d7): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L118)
- [`_tcslen`](../../symbols/34.md#sym-34a2517e6dd24e3885de3a7ea3e52c73651e95ab): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L112)
- [`decrypt`](../../symbols/e7.md#sym-e7e371f3f8aa56895e9ad4790a53432f2dbca362): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L117)
- [`memcpy`](../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L115)
- [`nProtectCheckAuthAnswer`](../../symbols/7c.md#sym-7ce9188fc265c3fb88a991212caf8926f5cd87ba): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L138), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L162)
- [`nProtectFirstCheck`](../../symbols/c8.md#sym-c8fc758d2598f689eb6861462d3f120d1cb00803): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L76), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L172)
- [`nProtectGetAuthAnswer`](../../symbols/38.md#sym-3835b06c0fb624ba337f81dd9f51d61d19a94df5): [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L11)
- [`nProtectGetAuthQuery`](../../symbols/d4.md#sym-d4d62d189afbd50982a6aff3e686e68656b88ce7): [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L10), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L58), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L78), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L96)
- [`nProtectIsFirstCheck`](../../symbols/13.md#sym-13a955af9567a43807d8336e37bbec61c855b790): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L48)
- [`nProtectResetAuth`](../../symbols/8d.md#sym-8d0d2ca528340b2fd9e074120191918497f5af1f): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L53), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L71), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L91)
- [`nProtectSetAuthAnswer`](../../symbols/dc.md#sym-dc5ed56a76a05d7a0f85fa6852cb6b0fb5a0ba83): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L109), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L136), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L160)
- [`nProtectSetAuthQuery`](../../symbols/e4.md#sym-e4bed36211a52291a377b501a8bae5fbf80ce521): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L55), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L73), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L93)
- [`nProtectSetFirstAuthPass`](../../symbols/95.md#sym-95b734a9632dcd1c548eaa9ae504c1cc3c5df4fa): [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L173)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L108), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L135), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L159)

## Lexical fallback (review macro or parser coverage)
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L103) `void CAgentServer::MsgGameGuardAnswer( MSG_LIST* pMsg )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L130) `void CAgentServer::MsgGameGuardAnswerFirst( MSG_LIST* pMsg )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L146) `else`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L154) `void CAgentServer::MsgGameGuardAnswerSecond( MSG_LIST* pMsg )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServerMsgNPROTECT.cpp#L170) `else`
