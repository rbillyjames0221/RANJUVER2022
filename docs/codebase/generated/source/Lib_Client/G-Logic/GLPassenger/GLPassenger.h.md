# RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h

Source: [RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h)

- Encoding: `utf-8-sig`; lines: 33
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L3) **struct_specifier** `NET_MSG_GENERIC`
- [L5–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L5-L33) **class_specifier** `GLPassenger`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L8) **field_declaration** `DWORD m_dwPassengerID;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L9) **field_declaration** `DWORD m_dwDriverID;`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L11) **field_declaration** `void Reset ();`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L19) **field_declaration** `void SetData ( DWORD dwDrvID , DWORD dwPasID );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L28) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L31) **declaration** `GLPassenger(void);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L32) **declaration** `~GLPassenger(void);`

## Function list
- [L12–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L12-L15) `BOOL Valid ()` → [`Valid`](../../../../symbols/a4.md#sym-a4aefa35c3b5ad26cd56f18c500001b89f66a9ce)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L21) `void SetDriver ( DWORD dwDrvID )` → [`SetDriver`](../../../../symbols/cb.md#sym-cbe9e8d7929d0d25b540682bc27bc9f62a646133)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L22) `DWORD GetDriver ()` → [`GetDriver`](../../../../symbols/5e.md#sym-5e3cfa6fc0fa6ff948b55e4c1c923ffef9d31eb3)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L24) `void SetPassenger ( DWORD dwPasID )` → [`SetPassenger`](../../../../symbols/f5.md#sym-f570551fb402585c657c748ff1b473ece05d3b85)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L25) `DWORD GetPassenger()` → [`GetPassenger`](../../../../symbols/e9.md#sym-e967e9cb4f5e10b9c16c5c89a21743e9c97f365c)

### Valid — [L12–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L12-L15)

`BOOL Valid ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L14) **binary_expression** `m_dwDriverID != GAEAID_NULL`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L14) **binary_expression** `m_dwDriverID != GAEAID_NULL && m_dwDriverID != GAEAID_NULL`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L14) **return_statement** `return ( m_dwDriverID != GAEAID_NULL && m_dwDriverID != GAEAID_NULL );`

### SetDriver — [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L21)

`void SetDriver ( DWORD dwDrvID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L21) **assignment_expression** `m_dwDriverID = dwDrvID`

### GetDriver — [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L22)

`DWORD GetDriver ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L22) **return_statement** `return m_dwDriverID;`

### SetPassenger — [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L24)

`void SetPassenger ( DWORD dwPasID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L24) **assignment_expression** `m_dwPassengerID = dwPasID`

### GetPassenger — [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L25)

`DWORD GetPassenger()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPassenger/GLPassenger.h#L25) **return_statement** `return m_dwPassengerID;`
