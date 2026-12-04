# RanSource/Lib_Network/ggsrv.cpp

Source: [RanSource/Lib_Network/ggsrv.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp)

- Encoding: `utf-8-sig`; lines: 27
- Parsed function definitions: 2; syntax errors: 2
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L2) `ggsrv.h` — relative-exact: [RanSource/Lib_Network/ggsrv.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L3) `./s_CConsoleMessage.h` — relative-exact: [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L8) `#ifdef WIN32`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L10) `#else`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L13) `#endif`

## Function list
- [L5–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L5-L14) `GGAUTHS_API void NpLog(int mode, char* msg)` → [`NpLog`](../../symbols/9a.md#sym-9a1e957a022d8cf1b01bed212a31fd02857e7f8c)
- [L16–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L16-L27) `GGAUTHS_API void GGAuthUpdateCallback(PGG_UPREPORT report)` → [`GGAuthUpdateCallback`](../../symbols/19.md#sym-196896dc231a021848269d58aa700cfb5430c206)

### NpLog — [L5–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L5-L14)

`GGAUTHS_API void NpLog(int mode, char* msg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L7) **binary_expression** `NPLOG_DEBUG \| NPLOG_ERROR`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L7) **binary_expression** `mode & (NPLOG_DEBUG \| NPLOG_ERROR)`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L7) **if_statement** `if(mode & (NPLOG_DEBUG \| NPLOG_ERROR)) //Select log mode.`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L9) **call_expression** `OutputDebugString(msg)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L12) **call_expression** `CConsoleMessage::GetInstance()`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L12) **call_expression** `CConsoleMessage::GetInstance()->WriteNPROTECT(msg)`

### GGAuthUpdateCallback — [L16–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L16-L27)

`GGAUTHS_API void GGAuthUpdateCallback(PGG_UPREPORT report)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L23) **call_expression** `CConsoleMessage::GetInstance()`
- [L23–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L23-L26) **call_expression** `CConsoleMessage::GetInstance()->WriteNPROTECT( "<string>", report->nType==1?"<string>":"<string>", report->dwBefore, report->dwNext )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L24) **binary_expression** `report->nType==1`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L24) **conditional_expression** `report->nType==1?"<string>":"<string>"`

## Call-name cross-reference candidates
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L12), [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L23)
- [`OutputDebugString`](../../symbols/03.md#sym-037a300ae91301413bb50c4bdc2b20c810fb51b3): [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L9)
- [`WriteNPROTECT`](../../symbols/b0.md#sym-b00e3357ec39ab414b929102b5993fc6bfe4bf71): [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L12), [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L23)

## Lexical fallback (review macro or parser coverage)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L5) `GGAUTHS_API void NpLog(int mode, char* msg)`

## Parser issue locations
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L5) ERROR
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.cpp#L16) ERROR
