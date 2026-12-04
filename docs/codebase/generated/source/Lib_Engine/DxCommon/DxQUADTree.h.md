# RanSource/Lib_Engine/DxCommon/DxQUADTree.h

Source: [RanSource/Lib_Engine/DxCommon/DxQUADTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h)

- Encoding: `cp949`; lines: 132
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L11) `list` — external/unresolved
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L13) `map` — external/unresolved
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L14) `DxCustomTypes.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxCustomTypes.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCustomTypes.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L6-L7) **preproc_def** `#define AFX_DXQUADTREE_H__INCLUDED_`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L17) **class_specifier** `CSerialFile`
- [L19–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L19-L34) **class_specifier** `OBJQUAD`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L22) **field_declaration** `virtual void GetQUADSize ( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin ) = 0;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L23) **field_declaration** `virtual void GetQUADSize ( int& nX, int& nZ ) = 0;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L24) **field_declaration** `virtual BOOL IsDetectDivision ( const D3DXVECTOR3 &vDivMax, const D3DXVECTOR3 &vDivMin ) = 0;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L25) **field_declaration** `virtual BOOL IsDetectDivision ( const int &nMaxX, const int &nMaxZ, const int &nMinX, const int &nMinZ ) = 0;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L26) **field_declaration** `virtual OBJQUAD* GetNext () = 0;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L27) **field_declaration** `virtual BOOL IsCollisionLine ( const D3DXVECTOR3 &vPickRayOrig, const D3DXVECTOR3 &vPickRayDir, float& fLength ) = 0;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L35) **type_definition** `typedef OBJQUAD* POBJQUAD;`
- [L37–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L37-L45) **struct_specifier** `OBJQUADTemp`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L39) **field_declaration** `OBJQUAD *pObject;`
- [L47–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L47-L91) **struct_specifier** `OBJQUADNode`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L49) **field_declaration** `int nNodeNUM;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L51) **field_declaration** `int nMaxX;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L52) **field_declaration** `int nMaxZ;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L53) **field_declaration** `int nMinX;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L54) **field_declaration** `int nMinZ;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L58) **field_declaration** `D3DXVECTOR3 vMax;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L59) **field_declaration** `float m_fMaxX, m_fMaxY, m_fMaxZ;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L63) **field_declaration** `D3DXVECTOR3 vMin;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L64) **field_declaration** `float m_fMinX, m_fMinY, m_fMinZ;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L67) **field_declaration** `OBJQUADNode *pLeftChild;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L68) **field_declaration** `OBJQUADNode *pRightChild;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L70) **field_declaration** `OBJQUAD *pObject;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L92) **type_definition** `typedef OBJQUADNode* POBJQUADNODE;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L96) **declaration** `extern D3DXVECTOR3 vColTestStart;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L97) **declaration** `extern D3DXVECTOR3 vColTestEnd;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L114) **type_definition** `typedef std::list<POBJQUAD> COLL_QUAD_LIST;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L115) **type_definition** `typedef COLL_QUAD_LIST::iterator COLL_QUAD_LIST_ITER;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L117) **type_definition** `typedef std::map<DWORD,OBJQUADTemp> BASEMAP;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L118) **type_definition** `typedef std::map<DWORD,OBJQUADTemp>::iterator BASEMAP_ITER;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L120) **declaration** `extern BASEMAP m_mapBaseLOADING;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L121) **declaration** `extern BASEMAP m_mapBaseEDIT;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L123) **declaration** `extern DWORD dwLeafCountQUAD;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L125) **declaration** `D3DXVECTOR2 ReMaxMinQUADTree ( POBJQUADNODE pNode );`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L126) **declaration** `void MakeQUADTree ( POBJQUADNODE &pTreeHead, POBJQUAD pListHead, BOOL bArray=TRUE );`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L127) **declaration** `POBJQUAD FindQUADTree ( POBJQUADNODE pNode, const int &nID_X, const int &nID_Z );`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L128) **declaration** `POBJQUAD FindQUADTree_VECTOR3 ( POBJQUADNODE pNode, const D3DXVECTOR3 &vStart, const D3DXVECTOR3 &vDir );`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L129) **declaration** `HRESULT RenderQUADTree ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV, POBJQUADNODE &pNode, BOOL bGame );`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L5) `#if !defined(AFX_DXQUADTREE_H__INCLUDED_)`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L6) `#define AFX_DXQUADTREE_H__INCLUDED_`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L8) `#if _MSC_VER > 1000`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L10) `#endif`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L132) `#endif`

## Function list
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L30) `virtual HRESULT FrameMove ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV, BOOL bGame )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L33) `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L41–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L41-L44) `OBJQUADTemp () : pObject(NULL)` → [`OBJQUADTemp`](../../../symbols/bd.md#sym-bd6b43fb6be4dd220daf69877a30d495f703835f)
- [L72–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L72-L84) `OBJQUADNode () : nNodeNUM(0), nMaxX(INT_MIN), nMaxZ(INT_MIN), nMinX(INT_MAX), nMinZ(INT_MAX), vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), vMin(-FLT_MAX,-FLT_MAX,-FLT_MAX), pLeftChild(NULL), pRightChild(NULL), pObject(NULL)` → [`OBJQUADNode`](../../../symbols/1f.md#sym-1ff244509ead5d37316f6b0a941c285f2d9b4772)
- [L86–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L86-L90) `~OBJQUADNode ()` → [`~OBJQUADNode`](../../../symbols/ec.md#sym-ecc6b38e0aaa21ebef9b1f62ca8d29d81b00ae5c)
- [L99–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L99-L105) `inline BOOL IsWithInPoint ( const D3DXVECTOR3 &vMax, const D3DXVECTOR3 &vMin, const D3DXVECTOR3 &vPos )` → [`IsWithInPoint`](../../../symbols/64.md#sym-6495633a2e0868b760cdc675032dbcde11dd88c1)
- [L107–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L107-L112) `inline BOOL IsCollisionPoint ( const int &nMaxX, const int &nMaxZ, const int &nMinX, const int &nMinZ, const int &nID_X, const int &nID_Z )` → [`IsCollisionPoint`](../../../symbols/c8.md#sym-c809a845b659a996c79b3ec8d54596c7df53ede4)

### FrameMove — [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L30)

`virtual HRESULT FrameMove ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV, BOOL bGame )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L30) **return_statement** `return S_OK;`

### Render — [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L33)

`virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L33) **return_statement** `return S_OK;`

### OBJQUADTemp — [L41–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L41-L44)

`OBJQUADTemp () : pObject(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### OBJQUADNode — [L72–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L72-L84)

`OBJQUADNode () : nNodeNUM(0), nMaxX(INT_MIN), nMaxZ(INT_MIN), nMinX(INT_MAX), nMinZ(INT_MAX), vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), vMin(-FLT_MAX,-FLT_MAX,-FLT_MAX), pLeftChild(NULL), pRightChild(NULL), pObject(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L78) **unary_expression** `-FLT_MAX`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L79) **unary_expression** `-FLT_MAX`

### ~OBJQUADNode — [L86–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L86-L90)

`~OBJQUADNode ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L88) **call_expression** `SAFE_DELETE(pLeftChild)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L89) **call_expression** `SAFE_DELETE(pRightChild)`

### IsWithInPoint — [L99–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L99-L105)

`inline BOOL IsWithInPoint ( const D3DXVECTOR3 &vMax, const D3DXVECTOR3 &vMin, const D3DXVECTOR3 &vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L101) **binary_expression** `vMax.x < vPos.x`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L101) **binary_expression** `vMax.x < vPos.x \|\| vMax.y < vPos.y`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L101) **binary_expression** `vMax.x < vPos.x \|\| vMax.y < vPos.y \|\| vMax.z < vPos.z`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L101) **binary_expression** `vMax.y < vPos.y`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L101) **binary_expression** `vMax.z < vPos.z`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L101) **if_statement** `if ( vMax.x < vPos.x \|\| vMax.y < vPos.y \|\| vMax.z < vPos.z )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L101) **return_statement** `return FALSE;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L102) **binary_expression** `vMin.x > vPos.x`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L102) **binary_expression** `vMin.x > vPos.x \|\| vMin.y > vPos.y`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L102) **binary_expression** `vMin.x > vPos.x \|\| vMin.y > vPos.y \|\| vMin.z > vPos.z`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L102) **binary_expression** `vMin.y > vPos.y`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L102) **binary_expression** `vMin.z > vPos.z`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L102) **if_statement** `if ( vMin.x > vPos.x \|\| vMin.y > vPos.y \|\| vMin.z > vPos.z )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L102) **return_statement** `return FALSE;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L104) **return_statement** `return TRUE;`

### IsCollisionPoint — [L107–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L107-L112)

`inline BOOL IsCollisionPoint ( const int &nMaxX, const int &nMaxZ, const int &nMinX, const int &nMinZ, const int &nID_X, const int &nID_Z )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L109) **binary_expression** `(nID_X<=nMaxX) && (nID_X>=nMinX)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L109) **binary_expression** `(nID_X<=nMaxX) && (nID_X>=nMinX) && (nID_Z<=nMaxZ)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L109) **binary_expression** `(nID_X<=nMaxX) && (nID_X>=nMinX) && (nID_Z<=nMaxZ) && (nID_Z>=nMinZ)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L109) **binary_expression** `nID_X<=nMaxX`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L109) **binary_expression** `nID_X>=nMinX`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L109) **binary_expression** `nID_Z<=nMaxZ`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L109) **binary_expression** `nID_Z>=nMinZ`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L109) **if_statement** `if ( (nID_X<=nMaxX) && (nID_X>=nMinX) && (nID_Z<=nMaxZ) && (nID_Z>=nMinZ) )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L109) **return_statement** `return TRUE;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L111) **return_statement** `return FALSE;`

## Global, member initializer and inline expression evidence
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L5) **unary_expression** `!defined(AFX_DXQUADTREE_H__INCLUDED_)`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L8) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L88), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L89)

## Lexical fallback (review macro or parser coverage)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L22) `virtual void GetQUADSize ( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin ) = 0;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L23) `virtual void GetQUADSize ( int& nX, int& nZ ) = 0;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L24) `virtual BOOL IsDetectDivision ( const D3DXVECTOR3 &vDivMax, const D3DXVECTOR3 &vDivMin ) = 0;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L25) `virtual BOOL IsDetectDivision ( const int &nMaxX, const int &nMaxZ, const int &nMinX, const int &nMinZ ) = 0;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L26) `virtual OBJQUAD* GetNext () = 0;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L27) `virtual BOOL IsCollisionLine ( const D3DXVECTOR3 &vPickRayOrig, const D3DXVECTOR3 &vPickRayDir, float& fLength ) = 0;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L35) `typedef OBJQUAD* POBJQUAD;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L39) `OBJQUAD *pObject;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L67) `OBJQUADNode *pLeftChild;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L68) `OBJQUADNode *pRightChild;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L70) `OBJQUAD *pObject;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L92) `typedef OBJQUADNode* POBJQUADNODE;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h#L129) `HRESULT RenderQUADTree ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV, POBJQUADNODE &pNode, BOOL bGame );`
