# RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h

Source: [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h)

- Encoding: `cp949`; lines: 74
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L2) `vector` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L4) `./DxEffKeep.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h)

## Types, fields, declarations, enumerators and macros
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L7) **type_definition** `typedef std::vector<KEEP_COLORARGB> VEC_COLORARGB;`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L8) **type_definition** `typedef VEC_COLORARGB::iterator VEC_COLORARGB_ITER;`
- [L10–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L10-L17) **struct_specifier** `EFFKEEP_PROPERTY_CTCOLOR`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L12) **field_declaration** `DWORD m_dwFlag;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L13) **field_declaration** `float m_fRoopTime;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L14) **field_declaration** `VEC_COLORARGB m_vecColor;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L16) **declaration** `EFFKEEP_PROPERTY_CTCOLOR();`
- [L19–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L19-L51) **class_specifier** `DxEffKeepData_CTColor`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L22) **field_declaration** `static DWORD VERSION;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L23) **field_declaration** `static DWORD TYPEID;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L24) **field_declaration** `static char NAME[64];`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L36) **field_declaration** `EFFKEEP_PROPERTY_CTCOLOR m_sProp;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L39) **field_declaration** `void InsertColor( DWORD dwColor );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L40) **field_declaration** `void DeleteColor( int nIndex );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L41) **field_declaration** `void ChageColor( int nIndex, DWORD dwColor );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L44) **field_declaration** `virtual DxEffKeep* NEWOBJ();`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L45) **field_declaration** `virtual HRESULT LoadFile ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L46) **field_declaration** `virtual HRESULT SaveFile ( CSerialFile &SFile );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L49) **declaration** `DxEffKeepData_CTColor();`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L50) **declaration** `~DxEffKeepData_CTColor();`
- [L53–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L53-L73) **class_specifier** `DxEffKeepCTColor`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L56) **field_declaration** `float m_fIndexCoolTime;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L57) **field_declaration** `DWORD m_dwIndexCUR;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L60) **field_declaration** `EFFKEEP_PROPERTY_CTCOLOR m_sProp;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L63) **field_declaration** `static HRESULT CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L64) **field_declaration** `static HRESULT ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L67) **field_declaration** `virtual HRESULT FrameMove ( float fElapsedTime, SKINEFFDATA& sSKINEFFDATA );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L68) **field_declaration** `virtual HRESULT Render ( const LPDIRECT3DDEVICEQ pd3dDevice );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L71) **declaration** `DxEffKeepCTColor(void);`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L72) **declaration** `~DxEffKeepCTColor(void);`

## Function list
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L27) `void SetProperty( EFFKEEP_PROPERTY *pProperty )` → [`SetProperty`](../../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L28) `EFFKEEP_PROPERTY* GetProperty()` → [`GetProperty`](../../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L31) `virtual DWORD GetTypeID ()` → [`GetTypeID`](../../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L32) `virtual DWORD GetFlag ()` → [`GetFlag`](../../../../symbols/f5.md#sym-f576cd270458ab637742f67325fc1ed7b9255fb2)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L33) `virtual const char* GetName ()` → [`GetName`](../../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)

### SetProperty — [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L27)

`void SetProperty( EFFKEEP_PROPERTY *pProperty )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetProperty — [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L28)

`EFFKEEP_PROPERTY* GetProperty()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L28) **return_statement** `return &m_sProp;`

### GetTypeID — [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L31)

`virtual DWORD GetTypeID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L31) **return_statement** `return TYPEID;`

### GetFlag — [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L32)

`virtual DWORD GetFlag ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L32) **return_statement** `return NULL;`

### GetName — [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L33)

`virtual const char* GetName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L33) **return_statement** `return NAME;`

## Lexical fallback (review macro or parser coverage)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L27) `void SetProperty( EFFKEEP_PROPERTY *pProperty ) {}`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h#L44) `virtual DxEffKeep* NEWOBJ();`
