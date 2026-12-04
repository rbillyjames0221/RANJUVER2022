# RanSource/BugTrap/WaitCursor.h

Source: [RanSource/BugTrap/WaitCursor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h)

- Encoding: `utf-8-sig`; lines: 72
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L16) `ResManager.h` — relative-exact: [RanSource/BugTrap/ResManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ResManager.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L18) `Globals.h` — relative-exact: [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)

## Types, fields, declarations, enumerators and macros
- [L26–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L26-L48) **class_specifier** `CWaitCursor`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L30) **declaration** `CWaitCursor(void);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L32) **declaration** `explicit CWaitCursor(bool);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L34) **declaration** `~CWaitCursor(void);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L36) **field_declaration** `void BeginWait(void);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L38) **field_declaration** `void EndWait(void);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L42) **declaration** `CWaitCursor(const CWaitCursor& rWaitCursor);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L44) **field_declaration** `CWaitCursor& operator=(const CWaitCursor& rWaitCursor);`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L47) **field_declaration** `HCURSOR m_hOldCursor;`

## Function list
- [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L50-L53) `inline CWaitCursor::CWaitCursor(void)` → [`CWaitCursor`](../../symbols/1a.md#sym-1a2e8425549b9b89dd55c7a8af321c05c7cc9efc)
- [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L56-L59) `inline CWaitCursor::CWaitCursor(bool)` → [`CWaitCursor`](../../symbols/1a.md#sym-1a2e8425549b9b89dd55c7a8af321c05c7cc9efc)
- [L61–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L61-L64) `inline CWaitCursor::~CWaitCursor(void)` → [`~CWaitCursor`](../../symbols/ea.md#sym-ea4ded3bd2c4f9298601cadece0b0e28d686bf9f)
- [L66–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L66-L70) `inline void CWaitCursor::BeginWait(void)` → [`BeginWait`](../../symbols/9b.md#sym-9baff1d719422581bb7276ede39b7ddd5d83fa55)

### CWaitCursor::CWaitCursor — [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L50-L53)

`inline CWaitCursor::CWaitCursor(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L52) **assignment_expression** `m_hOldCursor = NULL`

### CWaitCursor::CWaitCursor — [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L56-L59)

`inline CWaitCursor::CWaitCursor(bool)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L58) **assignment_expression** `m_hOldCursor = SetCursor(g_pResManager->m_hWaitCursor)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L58) **call_expression** `SetCursor(g_pResManager->m_hWaitCursor)`

### CWaitCursor::~CWaitCursor — [L61–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L61-L64)

`inline CWaitCursor::~CWaitCursor(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L63) **call_expression** `EndWait()`

### CWaitCursor::BeginWait — [L66–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L66-L70)

`inline void CWaitCursor::BeginWait(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L68) **binary_expression** `m_hOldCursor == NULL`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L68) **call_expression** `_ASSERTE(m_hOldCursor == NULL)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L69) **assignment_expression** `m_hOldCursor = SetCursor(g_pResManager->m_hWaitCursor)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L69) **call_expression** `SetCursor(g_pResManager->m_hWaitCursor)`

## Call-name cross-reference candidates
- [`EndWait`](../../symbols/7d.md#sym-7d22546299d731af5c49a087ad99ec6caeed6d25): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L63)
- [`SetCursor`](../../symbols/f2.md#sym-f25decfd013a6d0b3dba29a72244c591fe21b7f5): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L58), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L69)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h#L68)
