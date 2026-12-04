# RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp

Source: [RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp)

- Encoding: `cp949`; lines: 119
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L2) `s_NetClient.h` — relative-exact: [RanSource/Lib_Network/s_NetClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClient.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L3) `s_CClientConsoleMsg.h` — relative-exact: [RanSource/Lib_Network/s_CClientConsoleMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L4) `stdlib.h` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L5) `GLContrlMsg.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLContrlMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlMsg.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L6) `china_md5.h` — relative-exact: [RanSource/Lib_Network/china_md5.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h)

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L9-L10) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L8) `#ifdef _DEBUG`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L9) `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L10) `#endif`

## Function list
- [L15–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L15-L22) `int CNetClient::DaumSndDelCharacter(int nChaNum)` → [`DaumSndDelCharacter`](../../symbols/6b.md#sym-6b15b6da6f2e309fd8da8736bc4e9f23f109508e)
- [L27–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L27-L33) `int CNetClient::TerraSndDelCharacter(int nChaNum)` → [`TerraSndDelCharacter`](../../symbols/31.md#sym-318a0935fbfa8967c55053e5f6c7fc49c717bdc0)
- [L40–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L40-L45) `int CNetClient::GspSndDelCharacter( int nChaNum )` → [`GspSndDelCharacter`](../../symbols/55.md#sym-55f1c66c949241908686f379c1ba2ded1b198400)
- [L50–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L50-L61) `int CNetClient::SndDelCharacter( int nChaNum, const TCHAR* szPasswd )` → [`SndDelCharacter`](../../symbols/25.md#sym-2532d00b85c9d273f8416f6234dd94c03df47a79)
- [L69–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L69-L96) `int CNetClient::ChinaSndDelCharacter( int nChaNum, const TCHAR* szPasswd )` → [`ChinaSndDelCharacter`](../../symbols/92.md#sym-92270536a3ce4c683dd8f58ca4117abd7cbc41f9)
- [L101–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L101-L107) `int CNetClient::ExciteSndDelCharacter(int nChaNum)` → [`ExciteSndDelCharacter`](../../symbols/c1.md#sym-c16d1cf63761ea123c9b1dbbb9d7667161f563f2)
- [L112–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L112-L119) `int CNetClient::GsSndDelCharacter(int nChaNum)` → [`GsSndDelCharacter`](../../symbols/b2.md#sym-b2a0f14bf0a41868f0e7e102e80b1e82682aa78f)

### CNetClient::DaumSndDelCharacter — [L15–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L15-L22)

`int CNetClient::DaumSndDelCharacter(int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L18) **assignment_expression** `ncd.nmg.nType = DAUM_NET_MSG_CHA_DEL`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L19) **assignment_expression** `ncd.nChaNum = nChaNum`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L21) **call_expression** `Send((char *) &ncd)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L21) **cast_expression** `(char *) &ncd`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L21) **return_statement** `return Send((char *) &ncd);`

### CNetClient::TerraSndDelCharacter — [L27–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L27-L33)

`int CNetClient::TerraSndDelCharacter(int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L30) **assignment_expression** `ncd.nmg.nType = TERRA_NET_MSG_CHA_DEL`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L31) **assignment_expression** `ncd.nChaNum = nChaNum`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L32) **call_expression** `Send((char *) &ncd)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L32) **cast_expression** `(char *) &ncd`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L32) **return_statement** `return Send((char *) &ncd);`

### CNetClient::GspSndDelCharacter — [L40–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L40-L45)

`int CNetClient::GspSndDelCharacter( int nChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L43) **assignment_expression** `ncd.nChaNum = nChaNum`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L44) **call_expression** `Send((char *) &ncd)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L44) **cast_expression** `(char *) &ncd`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L44) **return_statement** `return Send((char *) &ncd);`

### CNetClient::SndDelCharacter — [L50–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L50-L61)

`int CNetClient::SndDelCharacter( int nChaNum, const TCHAR* szPasswd )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L52) **binary_expression** `szPasswd == NULL`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L52) **if_statement** `if (szPasswd == NULL)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L52) **return_statement** `return NET_ERROR;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L55) **assignment_expression** `ncd.nmg.nType = NET_MSG_CHA_DEL`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L56) **assignment_expression** `ncd.nChaNum = nChaNum`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L57) **binary_expression** `USR_PASS_LENGTH+1`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L57) **call_expression** `::StringCchCopy( ncd.szPass2, USR_PASS_LENGTH+<number>, szPasswd )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L58) **binary_expression** `USR_PASS_LENGTH+1`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L58) **call_expression** `m_Tea.encrypt( ncd.szPass2, USR_PASS_LENGTH+1 )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L60) **call_expression** `Send( (char *) &ncd )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L60) **cast_expression** `(char *) &ncd`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L60) **return_statement** `return Send( (char *) &ncd );`

### CNetClient::ChinaSndDelCharacter — [L69–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L69-L96)

`int CNetClient::ChinaSndDelCharacter( int nChaNum, const TCHAR* szPasswd )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L71) **binary_expression** `szPasswd == NULL`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L71) **if_statement** `if (szPasswd == NULL)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L71) **return_statement** `return NET_ERROR;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L75) **init_declarator** `nLength = 0`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L76) **call_expression** `StringCchLength( szPasswd, USR_PASS_LENGTH, &nLength )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L76) **init_declarator** `sRet = StringCchLength( szPasswd, USR_PASS_LENGTH, &nLength )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L78) **binary_expression** `sRet == STRSAFE_E_INVALID_PARAMETER`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L78) **if_statement** `if (sRet == STRSAFE_E_INVALID_PARAMETER)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L79) **return_statement** `return NET_ERROR;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L83) **call_expression** `md5.update( reinterpret_cast<const unsigned char*> (szPasswd), nLength )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L83) **call_expression** `reinterpret_cast<const unsigned char*> (szPasswd)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L85) **call_expression** `md5.asString()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L85) **init_declarator** `strPass = md5.asString()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L88) **assignment_expression** `ncd.nmg.nType = NET_MSG_CHA_DEL`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L89) **assignment_expression** `ncd.nChaNum = nChaNum`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L91) **call_expression** `StringCchCopy( ncd.szPass2, USR_PASS_LENGTH, strPass.c_str() )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L91) **call_expression** `strPass.c_str()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L92) **call_expression** `m_Tea.encrypt( ncd.szPass2, USR_PASS_LENGTH )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L95) **call_expression** `Send( (char *) &ncd )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L95) **cast_expression** `(char *) &ncd`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L95) **return_statement** `return Send( (char *) &ncd );`

### CNetClient::ExciteSndDelCharacter — [L101–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L101-L107)

`int CNetClient::ExciteSndDelCharacter(int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L104) **assignment_expression** `encd.nmg.nType = EXCITE_NET_MSG_CHA_DEL`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L105) **assignment_expression** `encd.nChaNum = nChaNum`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L106) **call_expression** `Send((char *) &encd)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L106) **cast_expression** `(char *) &encd`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L106) **return_statement** `return Send((char *) &encd);`

### CNetClient::GsSndDelCharacter — [L112–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L112-L119)

`int CNetClient::GsSndDelCharacter(int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L115) **assignment_expression** `ncd.nmg.nType = GS_NET_MSG_CHA_DEL`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L116) **assignment_expression** `ncd.nChaNum = nChaNum`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L118) **call_expression** `Send((char *) &ncd)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L118) **cast_expression** `(char *) &ncd`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L118) **return_statement** `return Send((char *) &ncd);`

## Call-name cross-reference candidates
- [`Send`](../../symbols/9b.md#sym-9bc2575c3930437e80555f78757b783c842e8e66): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L21), [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L32), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L44), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L60), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L95), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L106), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L118)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L57), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L91)
- [`StringCchLength`](../../symbols/08.md#sym-08480e0441c408150f53afc7affe610739554300): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L76)
- [`asString`](../../symbols/0b.md#sym-0bca93700cfc31e700b32e3cd516c0b3ecb38c8e): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L85)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L91)
- [`encrypt`](../../symbols/dc.md#sym-dc65dfc08b64ac13cf3fcb3e954576bcc619061e): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L58), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L92)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L83)
- [`update`](../../symbols/0a.md#sym-0a25ba5991316bdda4a9b3abcee2106016df28a0): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L83)

## Lexical fallback (review macro or parser coverage)
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L50) `int CNetClient::SndDelCharacter( int nChaNum, const TCHAR* szPasswd )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgDelCharacter.cpp#L69) `int CNetClient::ChinaSndDelCharacter( int nChaNum, const TCHAR* szPasswd )`
