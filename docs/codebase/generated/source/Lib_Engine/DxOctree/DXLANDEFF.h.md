# RanSource/Lib_Engine/DxOctree/DXLANDEFF.h

Source: [RanSource/Lib_Engine/DxOctree/DXLANDEFF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h)

- Encoding: `cp949`; lines: 103
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L7) `../Common/BaseStream.h` — relative-casefold: [RanSource/Lib_Engine/Common/basestream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/basestream.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L9) `../DxCommon/DxCustomTypes.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxCustomTypes.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCustomTypes.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L10) `../DxCommon/Collision.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/Collision.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L11) `../DxEffect/Single/DxEffSinglePropGMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Single/DxEffSinglePropGMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSinglePropGMan.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L12) `../DxEffect/Single/DxEffSingle.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Single/DxEffSingle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingle.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L2-L3) **preproc_def** `#define DXLANDEFF_H_`
- [L14–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L14-L100) **struct_specifier** `DXLANDEFF`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L19) **enumerator** `LANDEFF_MAXSZ = 33`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L23) **field_declaration** `static DWORD VERSION;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L24) **field_declaration** `static DWORD SIZE;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L26) **field_declaration** `static float m_fTime;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L27) **field_declaration** `static float m_fElapsedTime;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L37) **field_declaration** `char m_szName[LANDEFF_MAXSZ];`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L38) **field_declaration** `char m_szFileName[MAX_PATH];`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L39) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L40) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L41) **field_declaration** `D3DXMATRIX m_matWorld;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L43) **field_declaration** `EFF_PROPGROUP* m_pPropGroup;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L44) **field_declaration** `DxEffSingleGroup* m_pSingleGroup;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L46) **field_declaration** `DXLANDEFF* m_pNext;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L48) **field_declaration** `float m_fVal1;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L49) **field_declaration** `float m_fVal2;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L52) **field_declaration** `HRESULT PlaySingleGroup ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L56) **field_declaration** `void ReSetAABBBox();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L59) **field_declaration** `HRESULT SetEffect ( char* szName, const D3DXMATRIX &matWorld, const char* szFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L60) **field_declaration** `HRESULT Load ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L61) **field_declaration** `HRESULT Save ( CSerialFile &SFile );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L63) **field_declaration** `HRESULT LOAD_0100 ( basestream &SFile );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L64) **field_declaration** `HRESULT LOAD_0101 ( basestream &SFile );`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L65) **field_declaration** `HRESULT LOAD_0102 ( basestream &SFile );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L66) **field_declaration** `HRESULT LOAD_0103 ( basestream &SFile );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L69) **field_declaration** `virtual BOOL IsCollisionLine( const D3DXVECTOR3& vP1, const D3DXVECTOR3& vP2, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor );`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L88) **field_declaration** `HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L89) **field_declaration** `HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L90) **field_declaration** `HRESULT InvalidateDeviceObjects ();`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L91) **field_declaration** `HRESULT DeleteDeviceObjects();`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L94) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L95) **field_declaration** `void RenderName( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L98) **declaration** `DXLANDEFF ();`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L99) **declaration** `~DXLANDEFF ();`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L101) **type_definition** `typedef DXLANDEFF* PLANDEFF;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L1) `#ifndef DXLANDEFF_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L2) `#define DXLANDEFF_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L6) `#endif`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L103) `#endif`

## Function list
- [L29–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L29-L34) `static HRESULT FrameMove ( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L55) `void SetPosition( const D3DXVECTOR3 vPos )` → [`SetPosition`](../../../symbols/b4.md#sym-b4d50563d15bbabecc5a80b480ee8fd0952e3f83)
- [L74–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L74-L77) `void GetAABBSize ( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )` → [`GetAABBSize`](../../../symbols/89.md#sym-8957c64d8b540f246f788b13ea31481167306ef6)
- [L79–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L79-L83) `BOOL IsDetectDivision ( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )` → [`IsDetectDivision`](../../../symbols/2d.md#sym-2d006c0c2da7b27b8fd5feb142463cbc1b79c503)
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L85) `OBJAABB* GetNext ()` → [`GetNext`](../../../symbols/29.md#sym-2978b3aecbb61edf38df141820e36ba96a5c8b88)

### FrameMove — [L29–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L29-L34)

`static HRESULT FrameMove ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L31) **assignment_expression** `m_fTime = fTime`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L32) **assignment_expression** `m_fElapsedTime = fElapsedTime`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L33) **return_statement** `return S_OK;`

### SetPosition — [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L55)

`void SetPosition( const D3DXVECTOR3 vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L55) **assignment_expression** `m_matWorld._41 = vPos.x`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L55) **assignment_expression** `m_matWorld._42 = vPos.y`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L55) **assignment_expression** `m_matWorld._43 = vPos.z`

### GetAABBSize — [L74–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L74-L77)

`void GetAABBSize ( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L76) **assignment_expression** `vMax = m_vMax`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L76) **assignment_expression** `vMin = m_vMin`

### IsDetectDivision — [L79–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L79-L83)

`BOOL IsDetectDivision ( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L81) **init_declarator** `vPos( m_matWorld._41, m_matWorld._42, m_matWorld._43 )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L82) **call_expression** `COLLISION::IsWithInPoint ( vDivMax, vDivMin, vPos )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L82) **return_statement** `return COLLISION::IsWithInPoint ( vDivMax, vDivMin, vPos );`

### GetNext — [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L85)

`OBJAABB* GetNext ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L85) **return_statement** `return m_pNext;`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`IsWithInPoint`](../../../symbols/64.md#sym-6495633a2e0868b760cdc675032dbcde11dd88c1): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L82)

## Lexical fallback (review macro or parser coverage)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L19) `LANDEFF_MAXSZ = 33,`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L43) `EFF_PROPGROUP* m_pPropGroup;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L44) `DxEffSingleGroup* m_pSingleGroup;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L46) `DXLANDEFF* m_pNext;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L59) `HRESULT SetEffect ( char* szName, const D3DXMATRIX &matWorld, const char* szFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L94) `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h#L101) `typedef DXLANDEFF* PLANDEFF;`
