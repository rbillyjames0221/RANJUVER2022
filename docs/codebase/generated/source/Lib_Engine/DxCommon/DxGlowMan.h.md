# RanSource/Lib_Engine/DxCommon/DxGlowMan.h

Source: [RanSource/Lib_Engine/DxCommon/DxGlowMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h)

- Encoding: `cp949`; lines: 95
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L2–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L2-L95) **class_specifier** `DxGlowMan`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L5) **field_declaration** `float m_fMicro_256;`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L6) **field_declaration** `float m_fElapsedTime;`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L7) **field_declaration** `D3DXVECTOR3 m_vDirection;`
- [L10–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L10-L15) **struct_specifier** `VERTEX`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L12) **field_declaration** `D3DXVECTOR4 vPos;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L13) **field_declaration** `D3DXVECTOR2 vTex;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L14) **field_declaration** `static const DWORD FVF;`
- [L17–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L17-L23) **struct_specifier** `VERTEXCOLOR`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L19) **field_declaration** `D3DXVECTOR4 vPos;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L20) **field_declaration** `D3DCOLOR cColor;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L21) **field_declaration** `D3DXVECTOR2 vTex;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L22) **field_declaration** `static const DWORD FVF;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L26) **field_declaration** `VERTEX m_sVert_256[4];`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L27) **field_declaration** `VERTEX m_sVert_512[4];`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L28) **field_declaration** `VERTEX m_sVert_Full[4];`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L29) **field_declaration** `VERTEXCOLOR m_sVert_Color_256[4];`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L32) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedSB;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L33) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pEffectSB;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L35) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedGlowSB;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L36) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pEffectGlowSB;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L38) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedBurnSB;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L39) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pEffectBurnSB;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L41) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedBlurSB;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L42) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pEffectBlurSB;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L45) **field_declaration** `BOOL m_bProjectActive;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L46) **field_declaration** `BOOL m_bActive;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L47) **field_declaration** `BOOL m_bActive_Burn;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L48) **field_declaration** `BOOL m_bOptionEnable;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L59) **field_declaration** `void RenderTex ( const LPDIRECT3DDEVICEQ pd3dDevice );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L60) **field_declaration** `void Render ( const LPDIRECT3DDEVICEQ pd3dDevice );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L63) **field_declaration** `BOOL m_bTEX4;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L66) **field_declaration** `void Render2W( const LPDIRECT3DDEVICEQ pd3dDevice );`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L67) **field_declaration** `void Render2H( const LPDIRECT3DDEVICEQ pd3dDevice );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L68) **field_declaration** `void Render4 ( const LPDIRECT3DDEVICEQ pd3dDevice );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L70) **field_declaration** `void TexRender2( const LPDIRECT3DDEVICEQ pd3dDevice, const D3DXVECTOR2 vOffSet1, const D3DXVECTOR2 vOffSet2, const float fRate );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L71) **field_declaration** `void TexRender4();`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L75) **field_declaration** `void RenderBURN( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L78) **field_declaration** `void GlowRender_Burn( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L79) **field_declaration** `void TexOneRender( LPDIRECT3DDEVICEQ pd3dDevice, VERTEX* sVertices );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L80) **field_declaration** `void TexOneRender( LPDIRECT3DDEVICEQ pd3dDevice, VERTEXCOLOR* sVertices, float fMicro, DWORD cColor, int nPixelW, int nPixelH );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L83) **field_declaration** `void FrameMove ( float fTime, float fElapsedTime );`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L84) **field_declaration** `HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L85) **field_declaration** `HRESULT InvalidateDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L88) **declaration** `DxGlowMan();`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L91) **declaration** `virtual ~DxGlowMan();`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L94) **field_declaration** `static DxGlowMan& GetInstance();`

## Function list
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L51) `void SetProjectActiveON()` → [`SetProjectActiveON`](../../../symbols/01.md#sym-0183d56674dabc98aa577e06b715d96b4ad9569a)
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L52) `void SetGlowON()` → [`SetGlowON`](../../../symbols/03.md#sym-03193a3d6748a88b724cb14f598eb7440d965331)
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L53) `void SetGlowON_Burn ()` → [`SetGlowON_Burn`](../../../symbols/bc.md#sym-bce40060303cba79660cca9f0f1320ce6862a709)
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L54) `void SetOptionEnable( BOOL bUse )` → [`SetOptionEnable`](../../../symbols/81.md#sym-81a0859b055ee0b4b37b0ae3ec52f04bb3de9766)
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L55) `BOOL IsOptionEnable()` → [`IsOptionEnable`](../../../symbols/26.md#sym-268b20fa66caf19c5e04cf4d8cd4d946520ca4d3)

### SetProjectActiveON — [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L51)

`void SetProjectActiveON()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L51) **assignment_expression** `m_bProjectActive=TRUE`

### SetGlowON — [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L52)

`void SetGlowON()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L52) **assignment_expression** `m_bActive=TRUE`

### SetGlowON_Burn — [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L53)

`void SetGlowON_Burn ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L53) **assignment_expression** `m_bActive_Burn=TRUE`

### SetOptionEnable — [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L54)

`void SetOptionEnable( BOOL bUse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L54) **assignment_expression** `m_bOptionEnable=bUse`

### IsOptionEnable — [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L55)

`BOOL IsOptionEnable()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L55) **return_statement** `return m_bOptionEnable;`

## Lexical fallback (review macro or parser coverage)
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L79) `void TexOneRender( LPDIRECT3DDEVICEQ pd3dDevice, VERTEX* sVertices );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h#L80) `void TexOneRender( LPDIRECT3DDEVICEQ pd3dDevice, VERTEXCOLOR* sVertices, float fMicro, DWORD cColor, int nPixelW, int nPixelH );`
