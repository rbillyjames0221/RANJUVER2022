# RanSource/Lib_Client/DbActionLogicSMS.cpp

Source: [RanSource/Lib_Client/DbActionLogicSMS.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp)

- Encoding: `cp949`; lines: 151
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L2) `./DbActionLogic.h` — relative-exact: [RanSource/Lib_Client/DbActionLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L3) `../Lib_Network/s_CFieldServer.h` — relative-exact: [RanSource/Lib_Network/s_CFieldServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServer.h)

## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L7-L8) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L6) `#ifdef _DEBUG`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L7) `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L8) `#endif`

## Function list
- [L18–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L18-L53) `CSendSMS::CSendSMS( DWORD dwClientNum, DWORD dwSendChaNum, DWORD dwReceiveChaNum, TCHAR* szReceivePhone, TCHAR* szSendUserID, TCHAR* szSmsMsg, WORD wPosX, WORD wPosY )` → [`CSendSMS`](../../symbols/e3.md#sym-e36528edd18e9cb745787736198a441f87e0e82e)
- [L55–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L55-L86) `int CSendSMS::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L104–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L104-L121) `CSetChaPhoneNumber::CSetChaPhoneNumber( DWORD dwClientNum, DWORD dwChaNum, const TCHAR* szPhoneNumber )` → [`CSetChaPhoneNumber`](../../symbols/5f.md#sym-5f53e0fc0479d28671af0b0ed3a48a31566f5e42)
- [L123–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L123-L151) `int CSetChaPhoneNumber::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)

### CSendSMS::CSendSMS — [L18–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L18-L53)

`CSendSMS::CSendSMS( DWORD dwClientNum, DWORD dwSendChaNum, DWORD dwReceiveChaNum, TCHAR* szReceivePhone, TCHAR* szSendUserID, TCHAR* szSmsMsg, WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L28) **binary_expression** `dwSendChaNum > 0`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L28) **if_statement** `if (dwSendChaNum > 0 && dwReceiveChaNum > 0 && szReceivePhone != NULL && szSendUserID != NULL && szSmsMsg != NULL )`
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L28-L29) **binary_expression** `dwSendChaNum > 0 && dwReceiveChaNum > 0`
- [L28–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L28-L30) **binary_expression** `dwSendChaNum > 0 && dwReceiveChaNum > 0 && szReceivePhone != NULL`
- [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L28-L31) **binary_expression** `dwSendChaNum > 0 && dwReceiveChaNum > 0 && szReceivePhone != NULL && szSendUserID != NULL`
- [L28–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L28-L32) **binary_expression** `dwSendChaNum > 0 && dwReceiveChaNum > 0 && szReceivePhone != NULL && szSendUserID != NULL && szSmsMsg != NULL`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L29) **binary_expression** `dwReceiveChaNum > 0`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L30) **binary_expression** `szReceivePhone != NULL`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L31) **binary_expression** `szSendUserID != NULL`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L32) **binary_expression** `szSmsMsg != NULL`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L34) **assignment_expression** `m_dwClient = dwClientNum`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L35) **assignment_expression** `m_dwSendChaNum = dwSendChaNum`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L36) **assignment_expression** `m_dwReceiveChaNum = dwReceiveChaNum`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L37) **call_expression** `StringCchCopy( m_szReceivePhone, SMS_RECEIVER, szReceivePhone )`
- [L38–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L38-L43) **call_expression** `StringCchPrintf( m_szSmsMsg, SMS_LENGTH, _T("<string>"), szSendUserID, szSmsMsg )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L41) **call_expression** `_T("<string>")`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L44) **assignment_expression** `m_wPosX = wPosX`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L45) **assignment_expression** `m_wPosY = wPosY`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L47) **assignment_expression** `m_bSMS = true`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L51) **assignment_expression** `m_bSMS = false`

### CSendSMS::Execute — [L55–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L55-L86)

`int CSendSMS::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L57) **binary_expression** `m_bSMS == true`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L57) **if_statement** `if (m_bSMS == true)`
- [L59–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L59-L62) **call_expression** `m_pDbManager->LogSMS( m_dwSendChaNum, m_dwReceiveChaNum, m_szReceivePhone, m_szSmsMsg )`
- [L59–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L59-L62) **init_declarator** `nRESULT = m_pDbManager->LogSMS( m_dwSendChaNum, m_dwReceiveChaNum, m_szReceivePhone, m_szSmsMsg )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L66) **binary_expression** `nRESULT == DB_OK`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L66) **if_statement** `if( nRESULT == DB_OK ) // 이름변경 성공`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L68) **assignment_expression** `NetMsgDB2Fld.emFB = EMSMS_SEND_FROM_DB_OK`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L69) **assignment_expression** `NetMsgDB2Fld.wPosX = m_wPosX`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L70) **assignment_expression** `NetMsgDB2Fld.wPosY = m_wPosY`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L74) **assignment_expression** `NetMsgDB2Fld.emFB = EMSMS_SEND_FROM_DB_FAIL`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L77) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L77) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L78) **call_expression** `pTemp->InsertMsg(m_dwClient, (char*) &NetMsgDB2Fld )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L78) **cast_expression** `(char*) &NetMsgDB2Fld`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L80) **return_statement** `return nRESULT;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L84) **return_statement** `return DB_ERROR;`

### CSetChaPhoneNumber::CSetChaPhoneNumber — [L104–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L104-L121)

`CSetChaPhoneNumber::CSetChaPhoneNumber( DWORD dwClientNum, DWORD dwChaNum, const TCHAR* szPhoneNumber )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L109) **binary_expression** `dwChaNum > 0`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L109) **if_statement** `if (dwChaNum > 0 && m_szPhoneNumber != NULL)`
- [L109–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L109-L110) **binary_expression** `dwChaNum > 0 && m_szPhoneNumber != NULL`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L110) **binary_expression** `m_szPhoneNumber != NULL`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L112) **assignment_expression** `m_dwClient = dwClientNum`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L113) **assignment_expression** `m_dwChaNum = dwChaNum`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L114) **call_expression** `StringCchCopy( m_szPhoneNumber, SMS_RECEIVER, szPhoneNumber )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L115) **assignment_expression** `m_bSMS = true`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L119) **assignment_expression** `m_bSMS = false`

### CSetChaPhoneNumber::Execute — [L123–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L123-L151)

`int CSetChaPhoneNumber::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L125) **binary_expression** `m_bSMS == true`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L125) **if_statement** `if (m_bSMS == true)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L127) **call_expression** `m_pDbManager->SetChaPhoneNumber( m_dwChaNum, m_szPhoneNumber )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L127) **init_declarator** `nRESULT = m_pDbManager->SetChaPhoneNumber( m_dwChaNum, m_szPhoneNumber )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L131) **binary_expression** `nRESULT == DB_OK`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L131) **if_statement** `if( nRESULT == DB_OK ) // 이름변경 성공`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L133) **assignment_expression** `NetMsgDB2Fld.emFB = EMSMS_PHONE_NUMBER_FROM_DB_OK`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L134) **call_expression** `StringCchCopy( NetMsgDB2Fld.szPhoneNumber, SMS_RECEIVER, m_szPhoneNumber )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L138) **assignment_expression** `NetMsgDB2Fld.emFB = EMSMS_PHONE_NUMBER_FROM_DB_FAIL`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L139) **call_expression** `StringCchCopy ( NetMsgDB2Fld.szPhoneNumber, SMS_RECEIVER, m_szPhoneNumber )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L142) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L142) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L143) **call_expression** `pTemp->InsertMsg(m_dwClient, (char*) &NetMsgDB2Fld )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L143) **cast_expression** `(char*) &NetMsgDB2Fld`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L145) **return_statement** `return nRESULT;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L149) **return_statement** `return DB_ERROR;`

## Call-name cross-reference candidates
- [`InsertMsg`](../../symbols/c8.md#sym-c818362871dd8f6f21a94cbfce52bbb9f9abafa8): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L78), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L143)
- [`LogSMS`](../../symbols/0e.md#sym-0e6597314f596df8b8ef39ba24c6246818ce6d72): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L59)
- [`SetChaPhoneNumber`](../../symbols/0c.md#sym-0c653f35da07b4a8346ced59bdcde73371454ed9): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L127)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L37), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L114), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L134), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L139)
- [`StringCchPrintf`](../../symbols/87.md#sym-875b1188d6875d70f3230b4b60eac10400b87a6e): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L38)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L41)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L77), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L142)

## Lexical fallback (review macro or parser coverage)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L22) `TCHAR* szReceivePhone,`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L23) `TCHAR* szSendUserID,`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L24) `TCHAR* szSmsMsg,`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L49) `else`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L55) `int CSendSMS::Execute( CServer* pServer )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L72) `else`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L82) `else`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L107) `const TCHAR* szPhoneNumber )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L117) `else`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L123) `int CSetChaPhoneNumber::Execute( CServer* pServer )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L136) `else`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicSMS.cpp#L147) `else`
