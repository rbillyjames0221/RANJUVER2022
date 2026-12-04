# RanSource/Lib_Engine/Meshs/DxDecal.h

Source: [RanSource/Lib_Engine/Meshs/DxDecal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h)

- Encoding: `utf-8-sig`; lines: 126
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L11) `../DxCommon/DxCustomTypes.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxCustomTypes.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCustomTypes.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L13) `../DxCommon/Collision.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/Collision.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L6-L7) **preproc_def** `#define _DXDECAL_H__INCLUDED_`
- [L15–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L15-L32) **struct_specifier** `DECALVERTEX`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L17) **field_declaration** `float x, y, z;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L18) **field_declaration** `DWORD DiffuseColor;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L19) **field_declaration** `float tu, tv;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L31) **field_declaration** `const static DWORD FVF;`
- [L34–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L34-L35) **preproc_def** `#define _MAXDECALVERTICES (512)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L36) **class_specifier** `DxOctree`
- [L38–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L38-L124) **class_specifier** `DxDecal`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L41) **field_declaration** `D3DXVECTOR3 m_vCenter;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L42) **field_declaration** `D3DXVECTOR3 m_vNormal;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L48) **field_declaration** `CLIPVOLUME m_ClipVolume;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L53) **field_declaration** `D3DXPLANE m_PlaneLeft;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L54) **field_declaration** `D3DXPLANE m_PlaneRight;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L56) **field_declaration** `D3DXPLANE m_PlaneTop;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L57) **field_declaration** `D3DXPLANE m_PlaneBottom;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L59) **field_declaration** `D3DXPLANE m_PlaneFront;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L60) **field_declaration** `D3DXPLANE m_PlaneBack;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L65) **field_declaration** `DWORD m_dwVertexCount;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L66) **field_declaration** `DWORD m_dwTriangleCount;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L67) **field_declaration** `DECALVERTEX m_VertexArray[_MAXDECALVERTICES];`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L68) **field_declaration** `WORD m_TriangleArray[_MAXDECALVERTICES*3];`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L70) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ m_pVertexBuffer;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L71) **field_declaration** `LPDIRECT3DINDEXBUFFERQ m_pIndexBuffer;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L74) **field_declaration** `const static float m_fDecalEpsilon;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L77) **field_declaration** `BOOL AddPolygon ( DWORD dwVertexCount, const D3DXVECTOR3 *pVertex, const D3DXVECTOR3 *pNormal );`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L79) **field_declaration** `void ClipMeshAABB ( DxAABBNode* pAABBNode );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L80) **field_declaration** `DWORD ClipOctree ( DxOctree *pOctree );`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L82) **field_declaration** `void ClipMesh ( D3DXMATRIX &matCom, PBYTE pbDataVB, PWORD pwIndexB, DWORD dwFVF, DWORD dwFaceNum );`
- [L84–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L84-L85) **field_declaration** `DWORD ClipPolygon ( DWORD dwVertexCount, const D3DXVECTOR3 *pVertex, const D3DXVECTOR3 *pNormal, D3DXVECTOR3 *pNewVertex, D3DXVECTOR3 *pNewNormal );`
- [L87–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L87-L89) **field_declaration** `DWORD ClipPolygonAgainstPlane ( const D3DXPLANE &Plane, DWORD dwVertexCount, const D3DXVECTOR3 *pVertex, const D3DXVECTOR3 *pNormal, D3DXVECTOR3 *pNewVertex, D3DXVECTOR3 *pNewNormal );`
- [L92–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L92-L93) **field_declaration** `void CreateDecal ( D3DXVECTOR3 &vCenter, D3DXVECTOR3 &vNormal, D3DXVECTOR3 &vTangent, D3DXVECTOR3 &vSize, DxOctree *pOctree );`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L105) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ CreateVertexBuffer ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L106) **field_declaration** `LPDIRECT3DINDEXBUFFERQ CreateIndexBuffer ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L108) **field_declaration** `void CreateVertexBuffer ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DVERTEXBUFFERQ& pVB );`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L109) **field_declaration** `void CreateIndexBuffer ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DINDEXBUFFERQ& pIB );`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L111) **field_declaration** `void CloneVertexBuffer ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DVERTEXBUFFERQ& pVB );`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L112) **field_declaration** `void CloneIndexBuffer ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DINDEXBUFFERQ& pIB );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L114) **field_declaration** `void CloneVertexArray ( void* pVertexArray);`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L117) **declaration** `DxDecal();`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L120) **declaration** `virtual ~DxDecal();`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L123) **field_declaration** `static DxDecal& GetInstance();`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L5) `#if !defined(_DXDECAL_H__INCLUDED_)`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L6) `#define _DXDECAL_H__INCLUDED_`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L8) `#if _MSC_VER > 1000`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L10) `#endif`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L34) `#define _MAXDECALVERTICES (512)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L126) `#endif`

## Function list
- [L21–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L21-L29) `DECALVERTEX() : x(0.0f), y(0.0f), z(0.0f), DiffuseColor(0x000000), tu(0.0f), tv(0.0f)` → [`DECALVERTEX`](../../../symbols/c2.md#sym-c2ba3ef4e31fb8974a93676dd0da5141c461236b)
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L96) `DWORD GetVertexCount ()` → [`GetVertexCount`](../../../symbols/59.md#sym-59909f5a7a325f35413b320639d67480b3688046)
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L97) `DWORD GetFaceCount ()` → [`GetFaceCount`](../../../symbols/d1.md#sym-d118800ce37601f5850993d36533bba5b0463416)
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L98) `DECALVERTEX* GetVertexArray ()` → [`GetVertexArray`](../../../symbols/c8.md#sym-c8d48126b53d65ac635856ab62e72bbfb502a767)
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L99) `WORD* GetIndexArray ()` → [`GetIndexArray`](../../../symbols/ee.md#sym-eeb891aabdb493ade1bad5546f08e557c88ef423)

### DECALVERTEX — [L21–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L21-L29)

`DECALVERTEX() : x(0.0f), y(0.0f), z(0.0f), DiffuseColor(0x000000), tu(0.0f), tv(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetVertexCount — [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L96)

`DWORD GetVertexCount ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L96) **return_statement** `return m_dwVertexCount;`

### GetFaceCount — [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L97)

`DWORD GetFaceCount ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L97) **return_statement** `return m_dwTriangleCount;`

### GetVertexArray — [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L98)

`DECALVERTEX* GetVertexArray ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L98) **return_statement** `return m_VertexArray;`

### GetIndexArray — [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L99)

`WORD* GetIndexArray ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L99) **return_statement** `return m_TriangleArray;`

## Global, member initializer and inline expression evidence
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L5) **unary_expression** `!defined(_DXDECAL_H__INCLUDED_)`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L8) **binary_expression** `_MSC_VER > 1000`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L68) **binary_expression** `_MAXDECALVERTICES*3`

## Lexical fallback (review macro or parser coverage)
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L77) `BOOL AddPolygon ( DWORD dwVertexCount, const D3DXVECTOR3 *pVertex, const D3DXVECTOR3 *pNormal );`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L79) `void ClipMeshAABB ( DxAABBNode* pAABBNode );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L80) `DWORD ClipOctree ( DxOctree *pOctree );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L85) `const D3DXVECTOR3 *pVertex, const D3DXVECTOR3 *pNormal, D3DXVECTOR3 *pNewVertex, D3DXVECTOR3 *pNewNormal );`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L88) `const D3DXVECTOR3 *pVertex, const D3DXVECTOR3 *pNormal,`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L89) `D3DXVECTOR3 *pNewVertex, D3DXVECTOR3 *pNewNormal );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L93) `D3DXVECTOR3 &vSize, DxOctree *pOctree );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h#L114) `void CloneVertexArray ( void* pVertexArray);`
