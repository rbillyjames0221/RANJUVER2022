# RanSource/Lib_Network/s_CClientLogin.cpp

Source: [RanSource/Lib_Network/s_CClientLogin.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp)

- Encoding: `cp949`; lines: 42
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L15) `s_CClientLogin.h` — relative-exact: [RanSource/Lib_Network/s_CClientLogin.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.h)

## Types, fields, declarations, enumerators and macros
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L18-L19) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L17) `#ifdef _DEBUG`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L18) `#define new DEBUG_NEW`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L19) `#endif`

## Function list
- [L21–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L21-L32) `CClientLogin::CClientLogin( int nMaxClient, COverlapped* pSendIOCP, COverlapped* pRecvIOCP, HANDLE hIOServer ) : CClientManager( nMaxClient, pSendIOCP, pRecvIOCP, hIOServer )` → [`CClientLogin`](../../symbols/53.md#sym-53f8bb6cf5cf4785a1006bc138d4b548d5414055)
- [L34–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L34-L36) `CClientLogin::~CClientLogin()` → [`~CClientLogin`](../../symbols/80.md#sym-8087ffbbff5301be94513dc249ef5041a29ac339)
- [L39–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L39-L42) `int CClientLogin::GetCurrentClientNumber()` → [`GetCurrentClientNumber`](../../symbols/85.md#sym-856c8f04f3d78d23002e9d8a36f7443522bbb0f0)

### CClientLogin::CClientLogin — [L21–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L21-L32)

`CClientLogin::CClientLogin( int nMaxClient, COverlapped* pSendIOCP, COverlapped* pRecvIOCP, HANDLE hIOServer ) : CClientManager( nMaxClient, pSendIOCP, pRecvIOCP, hIOServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CClientLogin::~CClientLogin — [L34–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L34-L36)

`CClientLogin::~CClientLogin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CClientLogin::GetCurrentClientNumber — [L39–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L39-L42)

`int CClientLogin::GetCurrentClientNumber()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L41) **binary_expression** `m_nMaxClient - (int) m_deqSleepCID.size()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L41) **binary_expression** `m_nMaxClient - (int) m_deqSleepCID.size() - NET_RESERVED_SLOT`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L41) **call_expression** `m_deqSleepCID.size()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L41) **cast_expression** `(int) m_deqSleepCID.size()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L41) **return_statement** `return m_nMaxClient - (int) m_deqSleepCID.size() - NET_RESERVED_SLOT;`

## Call-name cross-reference candidates
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L41)

## Lexical fallback (review macro or parser coverage)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L23) `COverlapped* pSendIOCP,`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientLogin.cpp#L24) `COverlapped* pRecvIOCP,`
