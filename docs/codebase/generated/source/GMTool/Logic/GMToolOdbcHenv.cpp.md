# RanSource/GMTool/Logic/GMToolOdbcHenv.cpp

Source: [RanSource/GMTool/Logic/GMToolOdbcHenv.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp)

- Encoding: `utf-8-sig`; lines: 93
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L2) `GMToolOdbcHenv.h` — relative-exact: [RanSource/GMTool/Logic/GMToolOdbcHenv.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L3) `GMToolLogs.h` — relative-exact: [RanSource/GMTool/Logic/GMToolLogs.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolLogs.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L9) **declaration** `CCGMToolOdbcHenv* CCGMToolOdbcHenv::SelfInstance = NULL;`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L7) `#endif`

## Function list
- [L11–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L11-L16) `CCGMToolOdbcHenv::CCGMToolOdbcHenv(void) : m_hEnv(NULL)` → [`CCGMToolOdbcHenv`](../../../symbols/21.md#sym-214ad487404b64a55d694b842c0609d368df182b)
- [L18–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L18-L21) `CCGMToolOdbcHenv::~CCGMToolOdbcHenv(void)` → [`~CCGMToolOdbcHenv`](../../../symbols/54.md#sym-5490053bda5ebfeba7dbf68882c61d412a9b12bd)
- [L23–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L23-L28) `CCGMToolOdbcHenv* CCGMToolOdbcHenv::GetInstance()` → [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L30–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L30-L37) `void CCGMToolOdbcHenv::ReleaseInstance()` → [`ReleaseInstance`](../../../symbols/f0.md#sym-f00a5e45b4c0d24dc3b5433c47d477924cb021a4)
- [L39–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L39-L79) `int CCGMToolOdbcHenv::CreateHandle()` → [`CreateHandle`](../../../symbols/17.md#sym-17a7b8c028f4dde17a2046d9654fea5839f7f749)
- [L81–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L81-L88) `void CCGMToolOdbcHenv::CloseHandle()` → [`CloseHandle`](../../../symbols/7c.md#sym-7c376981e20d6d653e0df1db5c58fa5d8bb42c5c)
- [L90–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L90-L93) `SQLHENV CCGMToolOdbcHenv::GetHandle()` → [`GetHandle`](../../../symbols/f6.md#sym-f6cac1ff3bd5667a781defd792d03f079330aca3)

### CCGMToolOdbcHenv::CCGMToolOdbcHenv — [L11–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L11-L16)

`CCGMToolOdbcHenv::CCGMToolOdbcHenv(void) : m_hEnv(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L14) **call_expression** `CloseHandle()`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L15) **call_expression** `CreateHandle()`

### CCGMToolOdbcHenv::~CCGMToolOdbcHenv — [L18–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L18-L21)

`CCGMToolOdbcHenv::~CCGMToolOdbcHenv(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L20) **call_expression** `CloseHandle()`

### CCGMToolOdbcHenv::GetInstance — [L23–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L23-L28)

`CCGMToolOdbcHenv* CCGMToolOdbcHenv::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L25) **binary_expression** `SelfInstance == NULL`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L25) **if_statement** `if (SelfInstance == NULL)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L26) **assignment_expression** `SelfInstance = new CCGMToolOdbcHenv()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L26) **new_expression** `new CCGMToolOdbcHenv()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L27) **return_statement** `return SelfInstance;`

### CCGMToolOdbcHenv::ReleaseInstance — [L30–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L30-L37)

`void CCGMToolOdbcHenv::ReleaseInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L32) **binary_expression** `SelfInstance != NULL`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L32) **if_statement** `if (SelfInstance != NULL)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L34) **delete_expression** `delete SelfInstance`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L35) **assignment_expression** `SelfInstance = NULL`

### CCGMToolOdbcHenv::CreateHandle — [L39–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L39-L79)

`int CCGMToolOdbcHenv::CreateHandle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L41) **call_expression** `CloseHandle()`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L47) **assignment_expression** `sReturn = ::SQLSetEnvAttr( NULL, SQL_ATTR_CONNECTION_POOLING, (void*) SQL_CP_OFF, 0 )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L47) **call_expression** `::SQLSetEnvAttr( NULL, SQL_ATTR_CONNECTION_POOLING, (void*) SQL_CP_OFF, 0 )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L47) **cast_expression** `(void*) SQL_CP_OFF`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L49) **binary_expression** `sReturn == SQL_SUCCESS`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L49) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L49) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L49) **if_statement** `if (sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L51) **call_expression** `GMTOOL_LOGS::LogInfo( "<string>" )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L55) **call_expression** `GMTOOL_LOGS::LogInfo( "<string>" )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L56) **return_statement** `return DB_ERROR;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L59) **assignment_expression** `sReturn = ::SQLAllocHandle(SQL_HANDLE_ENV, SQL_NULL_HANDLE, &m_hEnv)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L59) **call_expression** `::SQLAllocHandle(SQL_HANDLE_ENV, SQL_NULL_HANDLE, &m_hEnv)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L60) **binary_expression** `sReturn == SQL_SUCCESS`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L60) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L60) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L60) **if_statement** `if (sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L62) **call_expression** `GMTOOL_LOGS::LogInfo( "<string>" )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L66) **call_expression** `GMTOOL_LOGS::LogInfo( "<string>" )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L67) **return_statement** `return DB_ERROR;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L70) **assignment_expression** `sReturn = ::SQLSetEnvAttr(m_hEnv, SQL_ATTR_ODBC_VERSION, (void*) SQL_OV_ODBC3, 0)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L70) **call_expression** `::SQLSetEnvAttr(m_hEnv, SQL_ATTR_ODBC_VERSION, (void*) SQL_OV_ODBC3, 0)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L70) **cast_expression** `(void*) SQL_OV_ODBC3`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L71) **binary_expression** `sReturn != SQL_SUCCESS`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L71) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L71) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L71) **if_statement** `if (sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L73) **call_expression** `::SQLFreeHandle(SQL_HANDLE_ENV, m_hEnv)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L74) **assignment_expression** `m_hEnv = NULL`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L75) **return_statement** `return DB_ERROR;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L78) **return_statement** `return DB_OK;`

### CCGMToolOdbcHenv::CloseHandle — [L81–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L81-L88)

`void CCGMToolOdbcHenv::CloseHandle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L83) **binary_expression** `m_hEnv != NULL`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L83) **if_statement** `if (m_hEnv != NULL)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L85) **call_expression** `::SQLFreeHandle(SQL_HANDLE_ENV, m_hEnv)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L86) **assignment_expression** `m_hEnv = NULL`

### CCGMToolOdbcHenv::GetHandle — [L90–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L90-L93)

`SQLHENV CCGMToolOdbcHenv::GetHandle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L92) **return_statement** `return m_hEnv;`

## Global, member initializer and inline expression evidence
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L9) **init_declarator** `* CCGMToolOdbcHenv::SelfInstance = NULL`

## Call-name cross-reference candidates
- [`CloseHandle`](../../../symbols/7c.md#sym-7c376981e20d6d653e0df1db5c58fa5d8bb42c5c): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L14), [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L20), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L41)
- [`CreateHandle`](../../../symbols/17.md#sym-17a7b8c028f4dde17a2046d9654fea5839f7f749): [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L15)
- [`LogInfo`](../../../symbols/8d.md#sym-8d3bd8066a886e3697e20d1bf5b363f8e3cbad7e): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L51), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L55), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L62), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L66)
- [`SQLAllocHandle`](../../../symbols/2a.md#sym-2a31ece7db8bff5fec153b03bc36316146abb5ef): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L59)
- [`SQLFreeHandle`](../../../symbols/f1.md#sym-f1f6dbf4eddc9d463f73deeb7fe0f2df2143cb1e): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L73), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L85)
- [`SQLSetEnvAttr`](../../../symbols/15.md#sym-152834d1311d7d37a04a30a823d7313d748c801c): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L47), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L70)

## Lexical fallback (review macro or parser coverage)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L23) `CCGMToolOdbcHenv* CCGMToolOdbcHenv::GetInstance()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L53) `else`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcHenv.cpp#L64) `else`
