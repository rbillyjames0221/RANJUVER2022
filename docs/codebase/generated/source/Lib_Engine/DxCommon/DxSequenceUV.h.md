# RanSource/Lib_Engine/DxCommon/DxSequenceUV.h

Source: [RanSource/Lib_Engine/DxCommon/DxSequenceUV.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h)

- Encoding: `utf-8-sig`; lines: 29
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L3–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L3-L28) **class_specifier** `DxSequenceUV`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L6) **field_declaration** `DWORD m_dwFullGrid;`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L7) **field_declaration** `float m_fOffsetWidth;`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L8) **field_declaration** `float m_fOffsetHeight;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L9) **field_declaration** `D3DXVECTOR2* m_pTexUV;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L12) **field_declaration** `void CreateData( const int nCol, const int nRow );`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L14) **field_declaration** `D3DXVECTOR2* GetTexUV( const DWORD nCount );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L27) **declaration** `~DxSequenceUV();`

## Function list
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L15) `DWORD GetTexCount( const float fRate )` → [`GetTexCount`](../../../symbols/1a.md#sym-1adffc68574e84594482a77588c3dff3f2ded124)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L16) `float GetOffsetWidth()` → [`GetOffsetWidth`](../../../symbols/a0.md#sym-a041edccceb56213e9c3f9acea38c5c9184f8b6d)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L17) `float GetOffsetHeight()` → [`GetOffsetHeight`](../../../symbols/9b.md#sym-9baed0b94c0375865714bcdeddc04053cb79928d)
- [L20–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L20-L26) `DxSequenceUV() : m_dwFullGrid(0), m_fOffsetWidth(0.f), m_fOffsetHeight(0.f), m_pTexUV(NULL)` → [`DxSequenceUV`](../../../symbols/1f.md#sym-1fd7c1b0fc414e0a5586a40f80e5adcb9709f04a)

### GetTexCount — [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L15)

`DWORD GetTexCount( const float fRate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L15) **binary_expression** `m_dwFullGrid*fRate`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L15) **call_expression** `(DWORD)(m_dwFullGrid*fRate)`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L15) **return_statement** `return (DWORD)(m_dwFullGrid*fRate);`

### GetOffsetWidth — [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L16)

`float GetOffsetWidth()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L16) **return_statement** `return m_fOffsetWidth;`

### GetOffsetHeight — [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L17)

`float GetOffsetHeight()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L17) **return_statement** `return m_fOffsetHeight;`

### DxSequenceUV — [L20–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L20-L26)

`DxSequenceUV() : m_dwFullGrid(0), m_fOffsetWidth(0.f), m_fOffsetHeight(0.f), m_pTexUV(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`DWORD`](../../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a): [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L15)

## Lexical fallback (review macro or parser coverage)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L9) `D3DXVECTOR2* m_pTexUV;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h#L14) `D3DXVECTOR2* GetTexUV( const DWORD nCount );`
