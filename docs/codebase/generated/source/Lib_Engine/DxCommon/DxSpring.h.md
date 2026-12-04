# RanSource/Lib_Engine/DxCommon/DxSpring.h

Source: [RanSource/Lib_Engine/DxCommon/DxSpring.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h)

- Encoding: `cp949`; lines: 58
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L3–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L3-L58) **class_specifier** `DxSpring`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L6) **field_declaration** `float m_fCoEfficient;`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L7) **field_declaration** `float m_fDamping;`

## Function list
- [L10–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L10-L14) `void Init( float fCoEfficient, float fDamping )` → [`Init`](../../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L16–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L16-L39) `D3DXVECTOR3 CalculateForce( D3DXVECTOR3 vNode1, D3DXVECTOR3 vNode2, D3DXVECTOR3 vVelocity1, D3DXVECTOR3 vVelocity2, float fLength )` → [`CalculateForce`](../../../symbols/a0.md#sym-a0b4cd23ee18e1718a56c2b3e30d0f2746788b32)
- [L41–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L41-L44) `void SetCoEfficient( float fCoEfficient )` → [`SetCoEfficient`](../../../symbols/fc.md#sym-fc914b059f4be1279d7dec4e7d3c8a2d51a7b412)
- [L46–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L46-L49) `void SetDamping( float fDamping )` → [`SetDamping`](../../../symbols/d7.md#sym-d7251a281b22105f7aaa0280a82e27c02bd70d5f)
- [L53–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L53-L57) `DxSpring(void) : m_fCoEfficient(0.0f), m_fDamping(0.0f)` → [`DxSpring`](../../../symbols/7f.md#sym-7f25a6a6cffb6bcd21e1a455d97908fbdb77799b)

### Init — [L10–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L10-L14)

`void Init( float fCoEfficient, float fDamping )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L12) **assignment_expression** `m_fCoEfficient = fCoEfficient`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L13) **assignment_expression** `m_fDamping = fDamping`

### CalculateForce — [L16–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L16-L39)

`D3DXVECTOR3 CalculateForce( D3DXVECTOR3 vNode1, D3DXVECTOR3 vNode2, D3DXVECTOR3 vVelocity1, D3DXVECTOR3 vVelocity2, float fLength )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L24) **assignment_expression** `PositionDifference = vNode1 - vNode2`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L24) **binary_expression** `vNode1 - vNode2`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L25) **assignment_expression** `VelocityDifference = vVelocity1 - vVelocity2`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L25) **binary_expression** `vVelocity1 - vVelocity2`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L27) **assignment_expression** `Magnitude = D3DXVec3Length( &PositionDifference )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L27) **call_expression** `D3DXVec3Length( &PositionDifference )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L33) **binary_expression** `D3DXVec3Dot( &VelocityDifference , &PositionDifference ) / Magnitude`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L33) **binary_expression** `Magnitude - fLength`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L33) **binary_expression** `m_fCoEfficient * ( Magnitude - fLength )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L33) **binary_expression** `m_fCoEfficient * ( Magnitude - fLength ) + m_fDamping * ( D3DXVec3Dot( &VelocityDifference , &PositionDifference ) / Magnitude )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L33) **binary_expression** `m_fDamping * ( D3DXVec3Dot( &VelocityDifference , &PositionDifference ) / Magnitude )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L33) **call_expression** `D3DXVec3Dot( &VelocityDifference , &PositionDifference )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L33) **unary_expression** `-( m_fCoEfficient * ( Magnitude - fLength ) + m_fDamping * ( D3DXVec3Dot( &VelocityDifference , &PositionDifference ) / Magnitude ) )`
- [L33–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L33-L34) **assignment_expression** `f1 = -( m_fCoEfficient * ( Magnitude - fLength ) + m_fDamping * ( D3DXVec3Dot( &VelocityDifference , &PositionDifference ) / Magnitude ) ) * ( PositionDifference / Magnitude )`
- [L33–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L33-L34) **binary_expression** `-( m_fCoEfficient * ( Magnitude - fLength ) + m_fDamping * ( D3DXVec3Dot( &VelocityDifference , &PositionDifference ) / Magnitude ) ) * ( PositionDifference / Magnitude )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L34) **binary_expression** `PositionDifference / Magnitude`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L38) **return_statement** `return f1;`

### SetCoEfficient — [L41–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L41-L44)

`void SetCoEfficient( float fCoEfficient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L43) **assignment_expression** `m_fCoEfficient = fCoEfficient`

### SetDamping — [L46–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L46-L49)

`void SetDamping( float fDamping )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L48) **assignment_expression** `m_fDamping = fDamping`

### DxSpring — [L53–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L53-L57)

`DxSpring(void) : m_fCoEfficient(0.0f), m_fDamping(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`D3DXVec3Dot`](../../../symbols/2e.md#sym-2ecb41fb5aec4e1242d74ace28ff5f5efca6fe0b): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L33)
- [`D3DXVec3Length`](../../../symbols/b7.md#sym-b78006ff2c1364b62716385fe36fa6adeacfebf1): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h#L27)
