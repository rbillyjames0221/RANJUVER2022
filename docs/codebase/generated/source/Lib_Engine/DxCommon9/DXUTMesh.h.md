# RanSource/Lib_Engine/DxCommon9/DXUTMesh.h

Source: [RanSource/Lib_Engine/DxCommon9/DXUTMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h)

- Encoding: `utf-8-sig`; lines: 138
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L10-L11) **preproc_def** `#define DXUTMESH_H`
- [L20–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L20-L69) **class_specifier** `CDXUTMesh`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L23) **field_declaration** `WCHAR m_strName[512];`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L25) **field_declaration** `LPD3DXMESH m_pSysMemMesh;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L26) **field_declaration** `LPD3DXMESH m_pLocalMesh;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L28) **field_declaration** `DWORD m_dwNumMaterials;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L29) **field_declaration** `D3DMATERIALQ* m_pMaterials;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L30) **field_declaration** `IDirect3DBaseTexture9** m_pTextures;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L31) **field_declaration** `bool m_bUseMaterials;`
- [L35–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L35-L37) **field_declaration** `HRESULT Render( LPDIRECT3DDEVICEQ pd3dDevice, bool bDrawOpaqueSubsets = true, bool bDrawAlphaSubsets = true );`
- [L38–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L38-L46) **field_declaration** `HRESULT Render( ID3DXEffect *pEffect, D3DXHANDLE hTexture = NULL, D3DXHANDLE hDiffuse = NULL, D3DXHANDLE hAmbient = NULL, D3DXHANDLE hSpecular = NULL, D3DXHANDLE hEmissive = NULL, D3DXHANDLE hPower = NULL, bool bDrawOpaqueSubsets = true, bool bDrawAlphaSubsets = true );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L54) **field_declaration** `HRESULT SetFVF( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwFVF );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L55) **field_declaration** `HRESULT SetVertexDecl( LPDIRECT3DDEVICEQ pd3dDevice, const D3DVERTEXELEMENT9 *pDecl );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L58) **field_declaration** `HRESULT RestoreDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L59) **field_declaration** `HRESULT InvalidateDeviceObjects();`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L62) **field_declaration** `HRESULT Create( LPDIRECT3DDEVICEQ pd3dDevice, LPCWSTR strFilename );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L63) **field_declaration** `HRESULT Create( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXFILEDATA pFileData );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L64) **field_declaration** `HRESULT CreateMaterials( LPCWSTR strPath, IDirect3DDevice9 *pd3dDevice, ID3DXBuffer *pAdjacencyBuffer, ID3DXBuffer *pMtrlBuffer );`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L65) **field_declaration** `HRESULT Destroy();`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L67) **declaration** `CDXUTMesh( LPCWSTR strName = L"<string>" );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L68) **declaration** `virtual ~CDXUTMesh();`
- [L78–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L78-L108) **class_specifier** `CDXUTMeshFrame`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L81) **field_declaration** `WCHAR m_strName[512];`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L82) **field_declaration** `D3DXMATRIX m_mat;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L83) **field_declaration** `CDXUTMesh* m_pMesh;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L85) **field_declaration** `CDXUTMeshFrame* m_pNext;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L86) **field_declaration** `CDXUTMeshFrame* m_pChild;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L93) **field_declaration** `CDXUTMesh* FindMesh( LPCWSTR strMeshName );`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L94) **field_declaration** `CDXUTMeshFrame* FindFrame( LPCWSTR strFrameName );`
- [L95–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L95-L96) **field_declaration** `bool EnumMeshes( bool (*EnumMeshCB)(CDXUTMesh*,void*), void* pContext );`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L98) **field_declaration** `HRESULT Destroy();`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L99) **field_declaration** `HRESULT RestoreDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L100) **field_declaration** `HRESULT InvalidateDeviceObjects();`
- [L101–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L101-L104) **field_declaration** `HRESULT Render( LPDIRECT3DDEVICEQ pd3dDevice, bool bDrawOpaqueSubsets = true, bool bDrawAlphaSubsets = true, D3DXMATRIX* pmatWorldMatrix = NULL);`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L106) **declaration** `CDXUTMeshFrame( LPCWSTR strName = L"<string>" );`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L107) **declaration** `virtual ~CDXUTMeshFrame();`
- [L117–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L117-L131) **class_specifier** `CDXUTMeshFile`
- [L119–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L119-L120) **field_declaration** `HRESULT LoadMesh( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXFILEDATA pFileData, CDXUTMeshFrame* pParentFrame );`
- [L121–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L121-L122) **field_declaration** `HRESULT LoadFrame( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXFILEDATA pFileData, CDXUTMeshFrame* pParentFrame );`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L124) **field_declaration** `HRESULT Create( LPDIRECT3DDEVICEQ pd3dDevice, LPCWSTR strFilename );`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L125) **field_declaration** `HRESULT CreateFromResource( LPDIRECT3DDEVICEQ pd3dDevice, LPCWSTR strResource, LPCWSTR strType );`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L128) **field_declaration** `HRESULT Render( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX* pmatWorldMatrix = NULL );`

## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L9) `#ifndef DXUTMESH_H`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L10) `#define DXUTMESH_H`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L135) `#endif`

## Function list
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L49) `LPD3DXMESH GetSysMemMesh()` → [`GetSysMemMesh`](../../../symbols/ab.md#sym-ab1bc3d65570e23adcab85a9cd5237065c79790d)
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L50) `LPD3DXMESH GetLocalMesh()` → [`GetLocalMesh`](../../../symbols/20.md#sym-200b84f03153969aa335b72f7ee42ec59d497599)
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L53) `void UseMeshMaterials( bool bFlag )` → [`UseMeshMaterials`](../../../symbols/f0.md#sym-f06cd3a01ca1eefe8a9ceafeeaeb3f54a1e702f8)
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L90) `void SetMatrix( D3DXMATRIX* pmat )` → [`SetMatrix`](../../../symbols/45.md#sym-450fa0ffcf76613dd4fdadc390c6a1a9e51cedfa)
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L91) `D3DXMATRIX* GetMatrix()` → [`GetMatrix`](../../../symbols/80.md#sym-807a706d8eba277a66f21a8cf7ea2ffaa45786a1)
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L130) `CDXUTMeshFile() : CDXUTMeshFrame( L"<string>" )` → [`CDXUTMeshFile`](../../../symbols/52.md#sym-5201586b27a1302531fc56d1aeb0cba0fb8551f4)

### GetSysMemMesh — [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L49)

`LPD3DXMESH GetSysMemMesh()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L49) **return_statement** `return m_pSysMemMesh;`

### GetLocalMesh — [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L50)

`LPD3DXMESH GetLocalMesh()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L50) **return_statement** `return m_pLocalMesh;`

### UseMeshMaterials — [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L53)

`void UseMeshMaterials( bool bFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L53) **assignment_expression** `m_bUseMaterials = bFlag`

### SetMatrix — [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L90)

`void SetMatrix( D3DXMATRIX* pmat )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L90) **assignment_expression** `m_mat = *pmat`

### GetMatrix — [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L91)

`D3DXMATRIX* GetMatrix()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L91) **return_statement** `return &m_mat;`

### CDXUTMeshFile — [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L130)

`CDXUTMeshFile() : CDXUTMeshFrame( L"<string>" )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L29) `D3DMATERIALQ* m_pMaterials;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L30) `IDirect3DBaseTexture9** m_pTextures;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L36) `bool bDrawOpaqueSubsets = true,`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L37) `bool bDrawAlphaSubsets = true );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L38) `HRESULT Render( ID3DXEffect *pEffect,`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L39) `D3DXHANDLE hTexture = NULL,`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L40) `D3DXHANDLE hDiffuse = NULL,`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L41) `D3DXHANDLE hAmbient = NULL,`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L42) `D3DXHANDLE hSpecular = NULL,`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L43) `D3DXHANDLE hEmissive = NULL,`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L44) `D3DXHANDLE hPower = NULL,`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L45) `bool bDrawOpaqueSubsets = true,`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L46) `bool bDrawAlphaSubsets = true );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L55) `HRESULT SetVertexDecl( LPDIRECT3DDEVICEQ pd3dDevice, const D3DVERTEXELEMENT9 *pDecl );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L64) `HRESULT CreateMaterials( LPCWSTR strPath, IDirect3DDevice9 *pd3dDevice, ID3DXBuffer *pAdjacencyBuffer, ID3DXBuffer *pMtrlBuffer );`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L67) `CDXUTMesh( LPCWSTR strName = L"<string>" );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L83) `CDXUTMesh* m_pMesh;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L85) `CDXUTMeshFrame* m_pNext;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L86) `CDXUTMeshFrame* m_pChild;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L93) `CDXUTMesh* FindMesh( LPCWSTR strMeshName );`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L94) `CDXUTMeshFrame* FindFrame( LPCWSTR strFrameName );`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L95) `bool EnumMeshes( bool (*EnumMeshCB)(CDXUTMesh*,void*),`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L96) `void* pContext );`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L102) `bool bDrawOpaqueSubsets = true,`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L103) `bool bDrawAlphaSubsets = true,`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L104) `D3DXMATRIX* pmatWorldMatrix = NULL);`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L106) `CDXUTMeshFrame( LPCWSTR strName = L"<string>" );`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L120) `CDXUTMeshFrame* pParentFrame );`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L122) `CDXUTMeshFrame* pParentFrame );`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h#L128) `HRESULT Render( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX* pmatWorldMatrix = NULL );`
