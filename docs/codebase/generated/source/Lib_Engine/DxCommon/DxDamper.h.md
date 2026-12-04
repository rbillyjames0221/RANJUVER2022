# RanSource/Lib_Engine/DxCommon/DxDamper.h

Source: [RanSource/Lib_Engine/DxCommon/DxDamper.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h)

- Encoding: `utf-8-sig`; lines: 42
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L4–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L4-L40) **class_specifier** `DxDamper`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L7) **field_declaration** `float m_fDamping;`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L8) **field_declaration** `TYPE m_OldVelocity;`

## Function list
- [L11–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L11-L14) `void SetDamping ( float fDamping )` → [`SetDamping`](../../../symbols/d7.md#sym-d7251a281b22105f7aaa0280a82e27c02bd70d5f)
- [L17–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L17-L24) `TYPE Calculate ( TYPE NewVel, float fElapsedTime )` → [`Calculate`](../../../symbols/8e.md#sym-8e5903a8e4db846e7bd2adbb644be5510902e488)
- [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L27-L30) `DxDamper () : m_fDamping(0.0f)` → [`DxDamper`](../../../symbols/f4.md#sym-f43f606f3e390a1841b079108a419ff619aae89e)
- [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L31-L35) `DxDamper ( float fDamping, TYPE InitVel ) : m_fDamping(fDamping), m_OldVelocity(InitVel)` → [`DxDamper`](../../../symbols/f4.md#sym-f43f606f3e390a1841b079108a419ff619aae89e)
- [L37–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L37-L39) `~DxDamper ()` → [`~DxDamper`](../../../symbols/a8.md#sym-a801c5c4f362b4695af1f7bf38b8942afb79e82b)

### SetDamping — [L11–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L11-L14)

`void SetDamping ( float fDamping )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L13) **assignment_expression** `m_fDamping = fDamping`

### Calculate — [L17–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L17-L24)

`TYPE Calculate ( TYPE NewVel, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L19) **binary_expression** `fElapsedTime * 10.0f`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L19) **init_declarator** `fElap = ( fElapsedTime * 10.0f )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L20) **assignment_expression** `fElap = min(fElap,0.4f)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L20) **call_expression** `min(fElap,0.4f)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L22) **assignment_expression** `m_OldVelocity = m_OldVelocity + ( NewVel - m_OldVelocity ) * m_fDamping * fElap`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L22) **binary_expression** `( NewVel - m_OldVelocity ) * m_fDamping`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L22) **binary_expression** `( NewVel - m_OldVelocity ) * m_fDamping * fElap`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L22) **binary_expression** `NewVel - m_OldVelocity`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L22) **binary_expression** `m_OldVelocity + ( NewVel - m_OldVelocity ) * m_fDamping * fElap`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L23) **return_statement** `return m_OldVelocity;`

### DxDamper — [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L27-L30)

`DxDamper () : m_fDamping(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxDamper — [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L31-L35)

`DxDamper ( float fDamping, TYPE InitVel ) : m_fDamping(fDamping), m_OldVelocity(InitVel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~DxDamper — [L37–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L37-L39)

`~DxDamper ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`min`](../../../symbols/b6.md#sym-b6c935d4f3c7b220fa038613a1f9c1b56b255a86): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h#L20)
