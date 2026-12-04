# RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h

Source: [RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h)

- Encoding: `utf-8-sig`; lines: 86
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L2) `string` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L4) `DxTexEff.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxTexEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEff.h)

## Types, fields, declarations, enumerators and macros
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L7) **class_specifier** `CSerialFile`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L8) **struct_specifier** `DxMeshes`
- [L10–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L10-L25) **struct_specifier** `TEXEFF_DIFFUSE_PROPERTY`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L13) **field_declaration** `BOOL bSpeed;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L14) **field_declaration** `float fSpeed;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L15) **field_declaration** `float fAlpha;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L16) **field_declaration** `std::string strTex;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L17) **field_declaration** `LPDIRECT3DTEXTUREQ pTex;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L18) **field_declaration** `BOOL bWhenDayOff;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L20) **field_declaration** `void Save( CSerialFile& SFile );`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L21) **field_declaration** `void Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile );`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L23) **declaration** `TEXEFF_DIFFUSE_PROPERTY();`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L24) **declaration** `~TEXEFF_DIFFUSE_PROPERTY();`
- [L27–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L27-L39) **struct_specifier** `TEXEFF_DIFFUSE_PROPERTY_100`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L30) **field_declaration** `float fSpeed;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L31) **field_declaration** `std::string strTex;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L32) **field_declaration** `LPDIRECT3DTEXTUREQ pTex;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L34) **field_declaration** `void Save( CSerialFile& SFile );`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L35) **field_declaration** `void Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile );`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L37) **declaration** `TEXEFF_DIFFUSE_PROPERTY_100();`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L38) **declaration** `~TEXEFF_DIFFUSE_PROPERTY_100();`
- [L41–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L41-L86) **class_specifier** `DxTexEffDiffuse`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L44) **field_declaration** `const static DWORD TYPEID;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L45) **field_declaration** `const static DWORD VERSION;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L46) **field_declaration** `const static char NAME[];`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L49) **field_declaration** `TEXEFF_DIFFUSE_PROPERTY m_sProp;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L51) **field_declaration** `BOOL m_bUp;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L52) **field_declaration** `float m_fTime;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L53) **field_declaration** `float m_fRandSpeed;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L54) **field_declaration** `DWORD m_dwColor;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L60) **field_declaration** `virtual void SetProperty( LPDIRECT3DDEVICEQ pd3dDevice, PBYTE &pProp );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L63) **field_declaration** `virtual void FrameMove( const float fElapsedTime );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L66) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedSB;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L67) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawSB;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L68) **field_declaration** `static void OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L69) **field_declaration** `static void OnReleaseDevice( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L72) **field_declaration** `void Render( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMESH pMesh, const DWORD dwAttrib );`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L73) **field_declaration** `void SetRenderBegin( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L74) **field_declaration** `void SetRenderEnd( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L80) **field_declaration** `virtual void SavePSF( CSerialFile& SFile );`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L81) **field_declaration** `virtual void LoadPSF( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile );`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L84) **declaration** `DxTexEffDiffuse();`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L85) **declaration** `virtual ~DxTexEffDiffuse();`

## Function list
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L57) `virtual DWORD GetTypeID()` → [`GetTypeID`](../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L58) `virtual const char* GetName()` → [`GetName`](../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L59) `virtual void GetProperty( PBYTE &pProp )` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L77) `TEXEFF_DIFFUSE_PROPERTY* GetProperty()` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)

### GetTypeID — [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L57)

`virtual DWORD GetTypeID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L57) **return_statement** `return TYPEID;`

### GetName — [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L58)

`virtual const char* GetName()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L58) **return_statement** `return NAME;`

### GetProperty — [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L59)

`virtual void GetProperty( PBYTE &pProp )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L59) **assignment_expression** `pProp = (PBYTE)&m_sProp`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L59) **binary_expression** `(PBYTE)&m_sProp`

### GetProperty — [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L77)

`TEXEFF_DIFFUSE_PROPERTY* GetProperty()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h#L77) **return_statement** `return &m_sProp;`
