# RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h

Source: [RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h)

- Encoding: `cp949`; lines: 143
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L3) `../DxCommon/DxCustomTypes.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxCustomTypes.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCustomTypes.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L2-L3) **preproc_def** `#define __DX_OCTREE_MESH__`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L6) **class_specifier** `CSerialFile`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L8) **struct_specifier** `DxAABBNode`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L9) **struct_specifier** `DxMeshes`
- [L11–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L11-L94) **struct_specifier** `DxOctreeMesh`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L13) **field_declaration** `DWORD m_dwFVF;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L15) **field_declaration** `DWORD m_dwNumVertices;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L16) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ m_pVB;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L18) **field_declaration** `DWORD m_dwNumFaces;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L19) **field_declaration** `LPDIRECT3DINDEXBUFFERQ m_pIB;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L21) **field_declaration** `DWORD m_dwAttribTableSize;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L22) **field_declaration** `LPD3DXATTRIBUTERANGE m_pAttribTable;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L24) **field_declaration** `DxAABBNode *m_pAABBTreeRoot;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L41) **declaration** `virtual ~DxOctreeMesh();`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L43) **field_declaration** `HRESULT CloneMesh ( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMESH pMesh, D3DXMATRIX *pmatComb );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L44) **field_declaration** `HRESULT CloneMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxOctreeMesh* pMesh, D3DXMATRIX *pmatComb );`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L46) **field_declaration** `HRESULT CreateDxOctreeMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DWORD NumFaces, DWORD NumVertices, DWORD FVF );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L47) **field_declaration** `HRESULT ReleaseDxOctreeMesh ();`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L49) **field_declaration** `HRESULT LockVertexBuffer ( VOID** ppbData );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L50) **field_declaration** `HRESULT LockVertexBuffer ( DWORD dwFlag, VOID** ppbData );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L52) **field_declaration** `HRESULT LockIndexBuffer ( VOID** ppbData );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L53) **field_declaration** `HRESULT LockIndexBuffer ( DWORD dwFlag, VOID** ppbData );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L55) **field_declaration** `HRESULT UnlockVertexBuffer ();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L56) **field_declaration** `HRESULT UnlockIndexBuffer ();`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L58) **field_declaration** `BOOL CreateAttribute ( DWORD AttribTableSize );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L59) **field_declaration** `LPD3DXATTRIBUTERANGE GetAttributeTbl ();`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L60) **field_declaration** `BOOL ReleaseAttribure();`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L75) **field_declaration** `HRESULT DrawSubset ( DWORD AttribID, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L80–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L80-L81) **field_declaration** `HRESULT MakeAABBNode ( DxAABBNode *pNode, D3DXMATRIX &matComb, WORD *pIndices, PBYTE pbPoints, WORD *pwFaces, DWORD dwNumFaces, D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin );`
- [L83–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L83-L84) **field_declaration** `void IsCollision ( DxAABBNode *pAABBCur, D3DXVECTOR3 &vP1, D3DXVECTOR3 &vP2, D3DXVECTOR3 &vCollision, D3DXVECTOR3 &vNormal, DWORD& dwAttribid, const BOOL bFrontColl );`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L87) **field_declaration** `HRESULT MakeAABBTree ( D3DXMATRIX &matComb );`
- [L88–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L88-L89) **field_declaration** `void IsCollision( D3DXVECTOR3 &vPoint1, D3DXVECTOR3 &vPoint2, D3DXVECTOR3 &vCollision, BOOL &bCollision, D3DXVECTOR3 &vNormal, DWORD& dwAttribid, const BOOL bFrontColl );`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L92) **field_declaration** `BOOL SaveFile ( CSerialFile &SFile );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L93) **field_declaration** `BOOL LoadFile ( CSerialFile &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L96–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L96-L107) **struct_specifier** `DXOCMATERIAL`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L98) **field_declaration** `D3DMATERIALQ rgMaterial;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L99) **field_declaration** `LPDIRECT3DTEXTUREQ pTexture;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L100) **field_declaration** `char szTexture[MAX_PATH];`
- [L109–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L109-L141) **struct_specifier** `DxOcMeshes`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L111) **field_declaration** `DxOctreeMesh* pOcMesh;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L113) **field_declaration** `DWORD cMaterials;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L114) **field_declaration** `DXOCMATERIAL* pMaterials;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L116) **field_declaration** `DxOcMeshes* m_pNext;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L118) **field_declaration** `HRESULT CloneMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pMesh, D3DXMATRIX *pmatComb );`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L119) **field_declaration** `HRESULT CloneMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxOcMeshes *pMesh, D3DXMATRIX *pmatComb );`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L120) **field_declaration** `void ClearAll ();`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L122) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L124) **field_declaration** `BOOL SaveFile ( CSerialFile &SFile );`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L125) **field_declaration** `BOOL LoadFile ( CSerialFile &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L1) `#ifndef __DX_OCTREE_MESH__`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L2) `#define __DX_OCTREE_MESH__`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L143) `#endif`

## Function list
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L26) `DWORD GetFVF ()` → [`GetFVF`](../../../symbols/2c.md#sym-2ce6a0368d3ed6656288999be385a89ccb32fc33)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L27) `DWORD GetNumVertices ()` → [`GetNumVertices`](../../../symbols/54.md#sym-541fedfafc3de9e509c06ddaf52f3b59a1783072)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L28) `DWORD GetNumFaces ()` → [`GetNumFaces`](../../../symbols/00.md#sym-002570e99bb5688658669e4a5b9a5c9628f22828)
- [L31–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L31-L40) `DxOctreeMesh () : m_dwNumVertices(0), m_pVB(NULL), m_dwNumFaces(0), m_pIB(NULL), m_dwAttribTableSize(0), m_pAttribTable(NULL), m_pAABBTreeRoot(NULL)` → [`DxOctreeMesh`](../../../symbols/37.md#sym-37d24188f78714bca430405d3a559b3d600aeb6e)
- [L62–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L62-L73) `HRESULT GetAttributeTable ( LPD3DXATTRIBUTERANGE pAttribTable, DWORD* pdwSize )` → [`GetAttributeTable`](../../../symbols/bb.md#sym-bbd9b206d65fdade28150c21193ddebcf88577b4)
- [L102–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L102-L106) `DXOCMATERIAL () : pTexture(NULL)` → [`DXOCMATERIAL`](../../../symbols/35.md#sym-35bd86293cd71f134b1a0e0ba5af0a17c946a256)
- [L127–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L127-L133) `DxOcMeshes () : pOcMesh(0), cMaterials(0), pMaterials(0), m_pNext(0)` → [`DxOcMeshes`](../../../symbols/c3.md#sym-c3db97a58682c18b03522946d72e2465539d7ac4)
- [L135–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L135-L140) `~DxOcMeshes ()` → [`~DxOcMeshes`](../../../symbols/29.md#sym-29c27df320b40d55fed3bc8619711725f0f3e999)

### GetFVF — [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L26)

`DWORD GetFVF ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L26) **return_statement** `return m_dwFVF;`

### GetNumVertices — [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L27)

`DWORD GetNumVertices ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L27) **return_statement** `return m_dwNumVertices;`

### GetNumFaces — [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L28)

`DWORD GetNumFaces ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L28) **return_statement** `return m_dwNumFaces;`

### DxOctreeMesh — [L31–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L31-L40)

`DxOctreeMesh () : m_dwNumVertices(0), m_pVB(NULL), m_dwNumFaces(0), m_pIB(NULL), m_dwAttribTableSize(0), m_pAttribTable(NULL), m_pAABBTreeRoot(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetAttributeTable — [L62–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L62-L73)

`HRESULT GetAttributeTable ( LPD3DXATTRIBUTERANGE pAttribTable, DWORD* pdwSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L64) **if_statement** `if ( !pAttribTable )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L64) **unary_expression** `!pAttribTable`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L66) **assignment_expression** `*pdwSize = m_dwAttribTableSize`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L67) **return_statement** `return S_FALSE;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L70) **binary_expression** `sizeof(D3DXATTRIBUTERANGE)*m_dwAttribTableSize`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L70) **call_expression** `memcpy ( pAttribTable, m_pAttribTable, sizeof(D3DXATTRIBUTERANGE)*m_dwAttribTableSize )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L70) **sizeof_expression** `sizeof(D3DXATTRIBUTERANGE)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L72) **return_statement** `return S_OK;`

### DXOCMATERIAL — [L102–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L102-L106)

`DXOCMATERIAL () : pTexture(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L105) **binary_expression** `sizeof(char)*MAX_PATH`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L105) **call_expression** `memset( szTexture, 0, sizeof(char)*MAX_PATH )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L105) **sizeof_expression** `sizeof(char)`

### DxOcMeshes — [L127–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L127-L133)

`DxOcMeshes () : pOcMesh(0), cMaterials(0), pMaterials(0), m_pNext(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~DxOcMeshes — [L135–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L135-L140)

`~DxOcMeshes ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L137) **call_expression** `ClearAll ()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L139) **call_expression** `SAFE_DELETE(m_pNext)`

## Call-name cross-reference candidates
- [`ClearAll`](../../../symbols/d8.md#sym-d8b49800c6b846b28cc7fc99640f3a5d732d43b1): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L137)
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L139)
- [`memcpy`](../../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L70)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L105)

## Lexical fallback (review macro or parser coverage)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L24) `DxAABBNode *m_pAABBTreeRoot;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L43) `HRESULT CloneMesh ( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMESH pMesh, D3DXMATRIX *pmatComb );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L44) `HRESULT CloneMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxOctreeMesh* pMesh, D3DXMATRIX *pmatComb );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L49) `HRESULT LockVertexBuffer ( VOID** ppbData );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L50) `HRESULT LockVertexBuffer ( DWORD dwFlag, VOID** ppbData );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L52) `HRESULT LockIndexBuffer ( VOID** ppbData );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L53) `HRESULT LockIndexBuffer ( DWORD dwFlag, VOID** ppbData );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L62) `HRESULT GetAttributeTable ( LPD3DXATTRIBUTERANGE pAttribTable, DWORD* pdwSize )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L80) `HRESULT MakeAABBNode ( DxAABBNode *pNode, D3DXMATRIX &matComb, WORD *pIndices,`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L81) `PBYTE pbPoints, WORD *pwFaces, DWORD dwNumFaces, D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L83) `void IsCollision ( DxAABBNode *pAABBCur, D3DXVECTOR3 &vP1, D3DXVECTOR3 &vP2, D3DXVECTOR3 &vCollision,`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L111) `DxOctreeMesh* pOcMesh;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L114) `DXOCMATERIAL* pMaterials;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L116) `DxOcMeshes* m_pNext;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L118) `HRESULT CloneMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pMesh, D3DXMATRIX *pmatComb );`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h#L119) `HRESULT CloneMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxOcMeshes *pMesh, D3DXMATRIX *pmatComb );`
