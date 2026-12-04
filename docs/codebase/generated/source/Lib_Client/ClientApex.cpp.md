# RanSource/Lib_Client/ClientApex.cpp

Source: [RanSource/Lib_Client/ClientApex.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp)

- Encoding: `cp949`; lines: 54
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L2) `./ClientApex.h` — relative-exact: [RanSource/Lib_Client/ClientApex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L3) `./DxGlobalStage.h` — relative-exact: [RanSource/Lib_Client/DxGlobalStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L4) `./ApexClient.h` — basename-candidate: [RanSource/Lib_Network/ApexClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ApexClient.h)

## Types, fields, declarations, enumerators and macros
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L13) **declaration** `_FUNC_C_REC pfRec = NULL;`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L16-L17) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L6) `#ifdef CH_PARAM`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L8) `#else`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L10) `#endif`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L15) `#ifdef _DEBUG`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L16) `#define new DEBUG_NEW`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L17) `#endif`

## Function list
- [L22–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L22-L33) `long NetSendToGameServer( const char * pBuffer,int nLen )` → [`NetSendToGameServer`](../../symbols/9b.md#sym-9befb2c8de4f8f781958caa79019f821c801ed6b)
- [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L35-L38) `int StartApexClient()` → [`StartApexClient`](../../symbols/1f.md#sym-1f3f6698f4c5f3dd7b472d07f8208a70a409ff39)
- [L40–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L40-L44) `int StopApexClient()` → [`StopApexClient`](../../symbols/26.md#sym-265ece93c44c5de444e1b062916dd8bfa871b860)
- [L46–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L46-L53) `int NoticeApex_UserData(const char * pBuf,int nBufLen)` → [`NoticeApex_UserData`](../../symbols/13.md#sym-13ec92a9acb992ebdd6abead1de93d75e11b8507)

### NetSendToGameServer — [L22–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L22-L33)

`long NetSendToGameServer( const char * pBuffer,int nLen )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L24) **binary_expression** `(nLen <= 0) \|\| (nLen > MAX_APEX_PACKET_LENGTH)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L24) **binary_expression** `nLen <= 0`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L24) **binary_expression** `nLen > MAX_APEX_PACKET_LENGTH`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L24) **if_statement** `if ( (nLen <= 0) \|\| (nLen > MAX_APEX_PACKET_LENGTH) )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L25) **return_statement** `return -1;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L28) **assignment_expression** `nmg.nmg.dwSize = sizeof(NET_MSG_GENERIC) + nLen`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L28) **binary_expression** `sizeof(NET_MSG_GENERIC) + nLen`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L28) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L29) **call_expression** `memcpy( nmg.szData, pBuffer, nLen )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L31) **call_expression** `NETSEND( (NET_MSG_GENERIC*) &nmg )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L31) **cast_expression** `(NET_MSG_GENERIC*) &nmg`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L32) **return_statement** `return 0;`

### StartApexClient — [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L35-L38)

`int StartApexClient()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L37) **call_expression** `CHCStart( NetSendToGameServer, pfRec )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L37) **return_statement** `return CHCStart( NetSendToGameServer, pfRec );`

### StopApexClient — [L40–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L40-L44)

`int StopApexClient()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L42) **call_expression** `CHCEnd()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L43) **return_statement** `return 0;`

### NoticeApex_UserData — [L46–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L46-L53)

`int NoticeApex_UserData(const char * pBuf,int nBufLen)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L48) **if_statement** `if(pfRec)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L50) **call_expression** `pfRec(pBuf,nBufLen)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L52) **return_statement** `return 0;`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L13) **init_declarator** `pfRec = NULL`

## Call-name cross-reference candidates
- [`CHCEnd`](../../symbols/b2.md#sym-b258022415bc5fb2c0dec0339284efd776cc3819): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L42)
- [`CHCStart`](../../symbols/05.md#sym-05703fabf20d418dd8ee85a61d4393b0a75c66a9): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L37)
- [`NETSEND`](../../symbols/0f.md#sym-0ff1d14e50cdf239038345b8e4f1217056a710c1): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L31)
- [`memcpy`](../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L29)
- [`pfRec`](../../symbols/b1.md#sym-b1f1aae487c341d9600a05399c2330760601d4fe): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L50)

## Lexical fallback (review macro or parser coverage)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L22) `long NetSendToGameServer( const char * pBuffer,int nLen )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/ClientApex.cpp#L46) `int NoticeApex_UserData(const char * pBuf,int nBufLen)`
