# RanSource/Lib_Engine/Meshs/DxSkinEffResult.h

Source: [RanSource/Lib_Engine/Meshs/DxSkinEffResult.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h)

- Encoding: `cp949`; lines: 28
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L3–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L3-L28) **struct_specifier** `SKINEFFDATA`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L5) **field_declaration** `BOOL m_bNewHeadDRAW;`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L6) **field_declaration** `LPDIRECT3DTEXTUREQ m_rFaceTex;`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L7) **field_declaration** `DWORD m_dwEdgeColor;`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L8) **field_declaration** `DWORD m_dwCTShadeColor;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L9) **field_declaration** `LPDIRECT3DTEXTUREQ m_rToonShadeTex;`

## Function list
- [L11–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L11-L18) `SKINEFFDATA() : m_bNewHeadDRAW(FALSE), m_rFaceTex(NULL), m_dwEdgeColor(0L), m_dwCTShadeColor(0xffffffff), m_rToonShadeTex(NULL)` → [`SKINEFFDATA`](../../../symbols/21.md#sym-21eb275c0b4f31f772a0bb99bd6875db2d706f59)
- [L20–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L20-L27) `void Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)

### SKINEFFDATA — [L11–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L11-L18)

`SKINEFFDATA() : m_bNewHeadDRAW(FALSE), m_rFaceTex(NULL), m_dwEdgeColor(0L), m_dwCTShadeColor(0xffffffff), m_rToonShadeTex(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### Reset — [L20–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L20-L27)

`void Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L22) **assignment_expression** `m_bNewHeadDRAW = FALSE`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L23) **assignment_expression** `m_rFaceTex = NULL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L24) **assignment_expression** `m_dwEdgeColor = 0L`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L25) **assignment_expression** `m_dwCTShadeColor = 0xffffffff`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h#L26) **assignment_expression** `m_rToonShadeTex = NULL`
