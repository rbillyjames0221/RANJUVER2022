# RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h

Source: [RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h)

- Encoding: `utf-8-sig`; lines: 46
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L2) `GLPassenger.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h)

## Types, fields, declarations, enumerators and macros
- [L5–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L5-L46) **class_specifier** `GLPassengerClient`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L8) **field_declaration** `BOOL m_bPassenger;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L9) **field_declaration** `GLPassenger m_sMyPassenger;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L10) **field_declaration** `GLPassenger m_sTarPassenger;`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L11) **field_declaration** `DWORD m_dwTempDriver;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L14) **field_declaration** `BOOL Start ( DWORD dwDriverID , DWORD dwPassengerID );`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L15) **field_declaration** `BOOL Reset ();`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L17) **field_declaration** `BOOL Valid ();`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L28) **field_declaration** `BOOL MsgPassengerFB ( NET_MSG_GENERIC* nmg );`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L29) **field_declaration** `BOOL MsgPassengerCancelTar ( NET_MSG_GENERIC* nmg );`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L32) **field_declaration** `void MsgProcess ( NET_MSG_GENERIC* nmg );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L36) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L39) **field_declaration** `static GLPassengerClient& GetInstance();`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L42) **declaration** `GLPassengerClient(void);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L45) **declaration** `~GLPassengerClient(void);`

## Function list
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L19) `void SetTempDriver( DWORD dwID )` → [`SetTempDriver`](../../../../symbols/7e.md#sym-7ee0d70b68386642573a1ce4789a1c1cd74ac4f2)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L20) `DWORD GetTempDriver()` → [`GetTempDriver`](../../../../symbols/e2.md#sym-e2a43821925d09c4e721ecac52dc2a69a25bf4a4)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L21) `void ResetTempDriver()` → [`ResetTempDriver`](../../../../symbols/ed.md#sym-eddaffd5910b8e6a57581ee0ec72012ac8898334)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L24) `GLPassenger& GetMyPassengerDriver()` → [`GetMyPassengerDriver`](../../../../symbols/a0.md#sym-a03ec4f3bbc35a4c93d6df059eb2a8c800fc8543)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L25) `GLPassenger& GetTarDriverPassenger()` → [`GetTarDriverPassenger`](../../../../symbols/27.md#sym-27dfb08667e3da415b5daf4d33eaa59f78191f64)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L33) `BOOL IsPassenger()` → [`IsPassenger`](../../../../symbols/0a.md#sym-0a1fa73b159092c349a4e6fb6bc8fa34460c03f6)

### SetTempDriver — [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L19)

`void SetTempDriver( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L19) **assignment_expression** `m_dwTempDriver = dwID`

### GetTempDriver — [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L20)

`DWORD GetTempDriver()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L20) **return_statement** `return m_dwTempDriver;`

### ResetTempDriver — [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L21)

`void ResetTempDriver()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L21) **assignment_expression** `m_dwTempDriver = GAEAID_NULL`

### GetMyPassengerDriver — [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L24)

`GLPassenger& GetMyPassengerDriver()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L24) **return_statement** `return m_sMyPassenger;`

### GetTarDriverPassenger — [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L25)

`GLPassenger& GetTarDriverPassenger()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L25) **return_statement** `return m_sTarPassenger;`

### IsPassenger — [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L33)

`BOOL IsPassenger()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L33) **return_statement** `return m_bPassenger;`

## Lexical fallback (review macro or parser coverage)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L28) `BOOL MsgPassengerFB ( NET_MSG_GENERIC* nmg );`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L29) `BOOL MsgPassengerCancelTar ( NET_MSG_GENERIC* nmg );`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassengerClient.h#L32) `void MsgProcess ( NET_MSG_GENERIC* nmg );`
