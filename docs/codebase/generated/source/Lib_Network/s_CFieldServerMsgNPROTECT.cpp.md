# RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp

Source: [RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp)

- Encoding: `cp949`; lines: 40
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L2) `s_CFieldServer.h` — relative-exact: [RanSource/Lib_Network/s_CFieldServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServer.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L6) `#endif`

## Function list
- [L8–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L8-L40) `void CFieldServer::WriteNprotectLog( DWORD dwClient, DWORD dwResult )` → [`WriteNprotectLog`](../../symbols/a3.md#sym-a32f6e0d9fdd09bd32dfa10403e35207fa252902)

### CFieldServer::WriteNprotectLog — [L8–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L8-L40)

`void CFieldServer::WriteNprotectLog( DWORD dwClient, DWORD dwResult )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L10) **call_expression** `m_pClientManager->nProtectGetAuthQuery( dwClient )`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L10) **init_declarator** `Query = m_pClientManager->nProtectGetAuthQuery( dwClient )`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L11) **call_expression** `m_pClientManager->nProtectGetAuthAnswer( dwClient )`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L11) **init_declarator** `Answer = m_pClientManager->nProtectGetAuthAnswer( dwClient )`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L13) **init_declarator** `szMsg[MAX_PATH] = {0}`
- [L14–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L14-L27) **call_expression** `StringCchPrintf( szMsg, MAX_PATH, _T("<string>"), m_pClientManager->GetUserID( dwClient ), dwResult, Query.dwIndex, Query.dwValue1, Query.dwValue2, Query.dwValue3, Answer.dwIndex, Answer.dwValue1, Answer.dwValue2, Answer.dwValue3 )`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L17) **call_expression** `_T("<string>")`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L18) **call_expression** `m_pClientManager->GetUserID( dwClient )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L29) **call_expression** `CConsoleMessage::GetInstance()`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L29) **call_expression** `CConsoleMessage::GetInstance()->WriteNPROTECT(szMsg)`
- [L33–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L33-L37) **init_declarator** `*pDbAction = new CLogHackProgram( m_pClientManager->GetUserNum( dwClient ), m_pClientManager->GetChaNum( dwClient ), NPROTECT_HACK_NUM, szMsg )`
- [L33–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L33-L37) **new_expression** `new CLogHackProgram( m_pClientManager->GetUserNum( dwClient ), m_pClientManager->GetChaNum( dwClient ), NPROTECT_HACK_NUM, szMsg )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L34) **call_expression** `m_pClientManager->GetUserNum( dwClient )`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L35) **call_expression** `m_pClientManager->GetChaNum( dwClient )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L39) **call_expression** `COdbcManager::GetInstance()`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L39) **call_expression** `COdbcManager::GetInstance()->AddLogJob( (CDbAction*) pDbAction )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L39) **cast_expression** `(CDbAction*) pDbAction`

## Call-name cross-reference candidates
- [`AddLogJob`](../../symbols/0b.md#sym-0ba0d59ee3a67bb223c6bda3d090fa5d4238476a): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L39)
- [`GetChaNum`](../../symbols/be.md#sym-be23cfe1d5fc23ee58de371d26fb72ea727d1610): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L35)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L29), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L39)
- [`GetUserID`](../../symbols/2f.md#sym-2fbc44262dcb31ee38ec147b4132b8977fb71c7b): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L18)
- [`GetUserNum`](../../symbols/aa.md#sym-aa039c4716176987c555fed0453f86dd42528c6f): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L34)
- [`StringCchPrintf`](../../symbols/87.md#sym-875b1188d6875d70f3230b4b60eac10400b87a6e): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L14)
- [`WriteNPROTECT`](../../symbols/b0.md#sym-b00e3357ec39ab414b929102b5993fc6bfe4bf71): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L29)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L17)
- [`nProtectGetAuthAnswer`](../../symbols/38.md#sym-3835b06c0fb624ba337f81dd9f51d61d19a94df5): [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L11)
- [`nProtectGetAuthQuery`](../../symbols/d4.md#sym-d4d62d189afbd50982a6aff3e686e68656b88ce7): [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServerMsgNPROTECT.cpp#L10)
