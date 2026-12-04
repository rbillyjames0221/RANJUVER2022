# RanSource/Lib_Engine/DxCommon/NsCollisionMap.h

Source: [RanSource/Lib_Engine/DxCommon/NsCollisionMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h)

- Encoding: `cp949`; lines: 124
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L10) `DxFrameMesh.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxFrameMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.h)
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L61) `map` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L13–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L13-L59) **struct_specifier** `DxFaceTree`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L17) **field_declaration** `D3DXVECTOR3 vMax;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L18) **field_declaration** `float m_fMaxX, m_fMaxY, m_fMaxZ;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L22) **field_declaration** `D3DXVECTOR3 vMin;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L23) **field_declaration** `float m_fMinX, m_fMinY, m_fMinZ;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L26) **field_declaration** `D3DXVECTOR3* pVertex;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L27) **field_declaration** `WORD* pIndex;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L28) **field_declaration** `DWORD dwFace;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L30) **field_declaration** `DxFaceTree* pLeftChild;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L31) **field_declaration** `DxFaceTree* pRightChild;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L33) **field_declaration** `float fDisX;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L34) **field_declaration** `float fDisY;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L35) **field_declaration** `float fDisZ;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L37) **field_declaration** `void CleanUp();`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L39) **field_declaration** `void Save ( CSerialFile& SFile );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L40) **field_declaration** `void Load ( CSerialFile& SFile );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L60) **type_definition** `typedef DxFaceTree* PDXFACETREE;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L64) **type_definition** `typedef std::map<std::string,DWORD> MAPTEXINDEX;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L65) **type_definition** `typedef std::map<std::string,DWORD>::iterator MAPTEXINDEX_ITER;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L67) **type_definition** `typedef std::map<DWORD,std::string> MAPINDEXTEX;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L68) **type_definition** `typedef std::map<DWORD,std::string>::iterator MAPINDEXTEX_ITER;`
- [L70–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L70-L102) **class_specifier** `DxAABBCollision`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L73) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L74) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L77) **field_declaration** `DxFaceTree* m_pTree;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L78) **field_declaration** `MAPINDEXTEX m_mapIndexTex;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L81) **field_declaration** `void MakeAABBCollision ( DxFrameMesh* pFrameMesh );`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L82) **field_declaration** `BOOL IsCollisionLine ( const D3DXVECTOR3& vP1, const D3DXVECTOR3& vP2, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor, WORD& wTexIndex );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L85) **field_declaration** `void CleanUp();`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L88) **field_declaration** `void Save ( CSerialFile& SFile );`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L89) **field_declaration** `void Load ( CSerialFile& SFile );`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L103) **type_definition** `typedef DxAABBCollision* PDXAABBCOLLISION;`
- [L107–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L107-L113) **struct_specifier** `VERTEX`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L109) **field_declaration** `D3DXVECTOR3 vPos;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L110) **field_declaration** `D3DXVECTOR3 vNor;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L111) **field_declaration** `D3DXVECTOR2 vTex;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L112) **field_declaration** `static const DWORD FVF = D3DFVF_XYZ\|D3DFVF_NORMAL\|D3DFVF_TEX1;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L114) **type_definition** `typedef VERTEX* PVERTEX;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L116) **declaration** `void ExportCollision ( DxFrameMesh* pFrameMesh, LPD3DXVECTOR3& pVertex, LPWORD& pIndex, DWORD& dwFace, MAPINDEXTEX& mapIndexTex );`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L117) **declaration** `void MakeCollisionMap ( PDXFACETREE& pTree, D3DXVECTOR3* pVertex, WORD* pIndex, DWORD dwFace );`
- [L119–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L119-L120) **declaration** `void CollisionLine ( DxFaceTree* pTree, const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd, BOOL& bColl, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor, WORD& wTexIndex );`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L122) **declaration** `void SaveTree ( CSerialFile& SFile, DxFaceTree* pTree );`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L123) **declaration** `void LoadTree ( CSerialFile& SFile, PDXFACETREE& pTree );`

## Function list
- [L42–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L42-L51) `DxFaceTree() : vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), vMin(FLT_MAX,FLT_MAX,FLT_MAX), pVertex(NULL), pIndex(NULL), dwFace(0), pLeftChild(NULL), pRightChild(NULL)` → [`DxFaceTree`](../../../symbols/3c.md#sym-3cebef6a5e40d160cc36094362809cf0e57cdcf1)
- [L52–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L52-L58) `~DxFaceTree()` → [`~DxFaceTree`](../../../symbols/bf.md#sym-bf9a00fe742b4a1fee95847b737b7a2a9b204fd7)
- [L92–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L92-L97) `DxAABBCollision() : m_vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), m_vMin(FLT_MAX,FLT_MAX,FLT_MAX), m_pTree(NULL)` → [`DxAABBCollision`](../../../symbols/d0.md#sym-d084fc88a73315f99fb1638c11b3ad1e5e889a2b)
- [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L98-L101) `~DxAABBCollision()` → [`~DxAABBCollision`](../../../symbols/ef.md#sym-ef15c76fef780f9e7fc70ef3e803128076fb38d1)

### DxFaceTree — [L42–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L42-L51)

`DxFaceTree() : vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), vMin(FLT_MAX,FLT_MAX,FLT_MAX), pVertex(NULL), pIndex(NULL), dwFace(0), pLeftChild(NULL), pRightChild(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L43) **unary_expression** `-FLT_MAX`

### ~DxFaceTree — [L52–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L52-L58)

`~DxFaceTree()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L54) **call_expression** `CleanUp()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L56) **call_expression** `SAFE_DELETE(pLeftChild)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L57) **call_expression** `SAFE_DELETE(pRightChild)`

### DxAABBCollision — [L92–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L92-L97)

`DxAABBCollision() : m_vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), m_vMin(FLT_MAX,FLT_MAX,FLT_MAX), m_pTree(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L93) **unary_expression** `-FLT_MAX`

### ~DxAABBCollision — [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L98-L101)

`~DxAABBCollision()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L100) **call_expression** `CleanUp()`

## Global, member initializer and inline expression evidence
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L112) **binary_expression** `D3DFVF_XYZ\|D3DFVF_NORMAL`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L112) **binary_expression** `D3DFVF_XYZ\|D3DFVF_NORMAL\|D3DFVF_TEX1`

## Call-name cross-reference candidates
- [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L54), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L100)
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L56), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L57)

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L26) `D3DXVECTOR3* pVertex;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L27) `WORD* pIndex;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L30) `DxFaceTree* pLeftChild;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L31) `DxFaceTree* pRightChild;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L60) `typedef DxFaceTree* PDXFACETREE;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L77) `DxFaceTree* m_pTree;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L81) `void MakeAABBCollision ( DxFrameMesh* pFrameMesh );`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L103) `typedef DxAABBCollision* PDXAABBCOLLISION;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L114) `typedef VERTEX* PVERTEX;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L116) `void ExportCollision ( DxFrameMesh* pFrameMesh, LPD3DXVECTOR3& pVertex, LPWORD& pIndex, DWORD& dwFace, MAPINDEXTEX& mapIndexTex );`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L117) `void MakeCollisionMap ( PDXFACETREE& pTree, D3DXVECTOR3* pVertex, WORD* pIndex, DWORD dwFace );`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L119) `void CollisionLine ( DxFaceTree* pTree, const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd,`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h#L122) `void SaveTree ( CSerialFile& SFile, DxFaceTree* pTree );`
