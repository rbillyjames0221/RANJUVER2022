# RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h

Source: [RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h)

- Encoding: `cp949`; lines: 59
- Parsed function definitions: 3; syntax errors: 1
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L11) `../Common/basestream.h` — relative-exact: [RanSource/Lib_Engine/Common/basestream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/basestream.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L13) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)

## Types, fields, declarations, enumerators and macros
- [L15–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L15-L59) **struct_specifier** `SMATERIAL_PIECE`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L19) **enumerator** `VERSION = 0x0200`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L20) **enumerator** `FLAG_ALPHATEXTURE = 0x0001`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L23) **field_declaration** `std::string m_strTexture;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L24) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L26) **field_declaration** `DWORD m_dwFlags;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L27) **field_declaration** `DWORD m_dwZBias;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L28) **field_declaration** `float m_fZBias;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L29) **field_declaration** `DWORD m_dwDyVertStart;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L30) **field_declaration** `DWORD m_dwTexID;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L42) **field_declaration** `void SaveFile ( CSerialFile &SFile );`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L43) **field_declaration** `void LoadFile ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L45) **field_declaration** `HRESULT LoadTexture ( LPDIRECT3DDEVICEQ pd3dDevice );`

## Function list
- [L32–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L32-L40) `SMATERIAL_PIECE () : m_pTexture(NULL), m_dwFlags(NULL), m_dwZBias(0), m_fZBias(0.f), m_dwDyVertStart(0), m_dwTexID(0)` → [`SMATERIAL_PIECE`](../../../symbols/d3.md#sym-d3d4b1294b152b206e505439000272ab082035cd)
- [L47–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L47-L50) `SMATERIAL_PIECE ( const SMATERIAL_PIECE &value )` → [`SMATERIAL_PIECE`](../../../symbols/d3.md#sym-d3d4b1294b152b206e505439000272ab082035cd)
- [L52–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L52-L58) `void operator= ( const SMATERIAL_PIECE &value )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### SMATERIAL_PIECE — [L32–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L32-L40)

`SMATERIAL_PIECE () : m_pTexture(NULL), m_dwFlags(NULL), m_dwZBias(0), m_fZBias(0.f), m_dwDyVertStart(0), m_dwTexID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SMATERIAL_PIECE — [L47–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L47-L50)

`SMATERIAL_PIECE ( const SMATERIAL_PIECE &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator= — [L52–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L52-L58)

`void operator= ( const SMATERIAL_PIECE &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L54) **assignment_expression** `m_strTexture = value.m_strTexture`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L55) **assignment_expression** `m_pTexture = value.m_pTexture`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L56) **assignment_expression** `m_dwFlags = value.m_dwFlags`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L57) **assignment_expression** `m_dwZBias = value.m_dwZBias`

## Lexical fallback (review macro or parser coverage)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L19) `VERSION = 0x0200,`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L20) `FLAG_ALPHATEXTURE = 0x0001,`

## Parser issue locations
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h#L49) ERROR
