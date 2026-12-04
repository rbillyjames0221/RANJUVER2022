# RanSource/Lib_Network/s_CClientLogSystem.cpp

Source: [RanSource/Lib_Network/s_CClientLogSystem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp)

- Encoding: `cp949`; lines: 112
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L17) `stdarg.h` — external/unresolved
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L18) `stdio.h` — external/unresolved
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L20) `s_CClientLogSystem.h` — relative-exact: [RanSource/Lib_Network/s_CClientLogSystem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.h)

## Types, fields, declarations, enumerators and macros
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L23-L24) **preproc_def** `#define new DEBUG_NEW`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L103) **struct_specifier** `tm`

## Conditional compilation and directives
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L22) `#ifdef _DEBUG`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L23) `#define new DEBUG_NEW`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L24) `#endif`

## Function list
- [L26–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L26-L33) `CLogSystem::CLogSystem()` → [`CLogSystem`](../../symbols/c1.md#sym-c1253dd14b8d3ce698d756f9477c367d7a487a57)
- [L35–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L35-L37) `CLogSystem::~CLogSystem()` → [`~CLogSystem`](../../symbols/92.md#sym-923071f238b1fe70fb0644ec526f51c6d8f50b84)
- [L39–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L39-L57) `void CLogSystem::StartLog(void)` → [`StartLog`](../../symbols/38.md#sym-3828365f7e0cd943ed742b56dfe7039615c641c9)
- [L59–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L59-L98) `void CLogSystem::Write(char *string, ...)` → [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c)
- [L100–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L100-L112) `char* CLogSystem::GetTime(void)` → [`GetTime`](../../symbols/95.md#sym-95a4b66ee9ef2bdb4ce87d311f9c7b7401d4056f)

### CLogSystem::CLogSystem — [L26–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L26-L33)

`CLogSystem::CLogSystem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L28) **assignment_expression** `dLogInterval = 3600`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L29) **call_expression** `StartLog()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L31) **binary_expression** `sizeof(char) * (100)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L31) **call_expression** `memset(log_tmpbuf, 0, sizeof(char) * (100))`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L31) **sizeof_expression** `sizeof(char)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L32) **binary_expression** `sizeof(char) * (100)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L32) **call_expression** `memset(log_filename, 0, sizeof(char) * (100))`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L32) **sizeof_expression** `sizeof(char)`

### CLogSystem::~CLogSystem — [L35–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L35-L37)

`CLogSystem::~CLogSystem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CLogSystem::StartLog — [L39–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L39-L57)

`void CLogSystem::StartLog(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CLogSystem::Write — [L59–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L59-L98)

`void CLogSystem::Write(char *string, ...)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CLogSystem::GetTime — [L100–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L100-L112)

`char* CLogSystem::GetTime(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L106) **call_expression** `time(&ltime)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L107) **assignment_expression** `today = localtime(&ltime)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L107) **call_expression** `localtime(&ltime)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L110) **call_expression** `strftime(log_tmpbuf, 100,"<string>", today)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L111) **return_statement** `return log_tmpbuf;`

## Call-name cross-reference candidates
- [`StartLog`](../../symbols/38.md#sym-3828365f7e0cd943ed742b56dfe7039615c641c9): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L29)
- [`localtime`](../../symbols/f2.md#sym-f25bccd744fab3255bb82bac88c618963868a33f): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L107)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L31), [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L32)
- [`strftime`](../../symbols/de.md#sym-de093aaea82fd740ecd7cb7be06ae3f527748ad2): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L110)
- [`time`](../../symbols/71.md#sym-714eea0f4c980736bde0065fe73f573487f08e3a): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L106)

## Lexical fallback (review macro or parser coverage)
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L59) `void CLogSystem::Write(char *string, ...)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L100) `char* CLogSystem::GetTime(void)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogSystem.cpp#L103) `struct tm *today;`
