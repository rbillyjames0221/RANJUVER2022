# RanSource/Lib_Engine/NaviMesh/navigationmesh.h

Source: [RanSource/Lib_Engine/NaviMesh/navigationmesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h)

- Encoding: `cp949`; lines: 146
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L3) `vector` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L5) `../DxCommon/DxCustomTypes.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxCustomTypes.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCustomTypes.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L6) `navigationcell.h` — relative-exact: [RanSource/Lib_Engine/NaviMesh/navigationcell.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L7) `navigationheap.h` — relative-exact: [RanSource/Lib_Engine/NaviMesh/navigationheap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationheap.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L2-L3) **preproc_def** `#define NAVIGATIONMESH_H`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L9) **class_specifier** `NavigationPath`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L10) **class_specifier** `CSerialFile`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L11) **struct_specifier** `DxFrame`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L12) **struct_specifier** `DxAABBNode`
- [L14–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L14-L23) **struct_specifier** `SNaviIntegrityLog`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L16) **field_declaration** `DWORD CellID[10];`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L17) **field_declaration** `char StrLog[256];`
- [L25–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L25-L115) **class_specifier** `NavigationMesh`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L28) **type_definition** `typedef std::vector<NavigationCell*> CELL_ARRAY;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L31) **declaration** `NavigationMesh();`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L32) **declaration** `~NavigationMesh();`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L34) **field_declaration** `void Clear();`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L35) **field_declaration** `HRESULT CreateNaviMesh ( DxFrame *pNaviFrame, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L36) **field_declaration** `void LinkCells();`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L37) **field_declaration** `HRESULT MakeAABBTree ();`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L38) **field_declaration** `BOOL CheckIntegrity ( char *szDebugFullDir );`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L39) **field_declaration** `void GotoErrorPosition ( DWORD *pIDs, DWORD nIDs );`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L42) **field_declaration** `HRESULT AddCell ( const DWORD& PointA, const DWORD& PointB, const DWORD& PointC, const DWORD& CellID );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L44) **field_declaration** `HRESULT SetNaviVertexIndexData ( D3DXVECTOR3 *pNaviVertex, int nNaviVertex, int nDACell );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L45) **field_declaration** `void DelNaviVertexIndexData ();`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L47) **field_declaration** `void CheckLink ( DWORD *pUsedCell, DWORD StartCellID, DWORD GroupID );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L51) **field_declaration** `D3DXVECTOR3 SnapPointToCell ( DWORD CellID, const D3DXVECTOR3& Point );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L52) **field_declaration** `D3DXVECTOR3 SnapPointToMesh ( DWORD *CellOutID, const D3DXVECTOR3& Point );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L53) **field_declaration** `DWORD FindClosestCell ( const D3DXVECTOR3& Point) const;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L56) **field_declaration** `bool LineOfSightTest ( DWORD StartID, const D3DXVECTOR3& StartPos, DWORD EndID, const D3DXVECTOR3& EndPos );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L57) **field_declaration** `bool BuildNavigationPath ( NavigationPath& NavPath, DWORD StartID, const D3DXVECTOR3& StartPos, DWORD EndID, const D3DXVECTOR3& EndPos, float* pfPathDist = NULL);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L58) **field_declaration** `void ResolveMotionOnMesh ( const D3DXVECTOR3& StartPos, DWORD StartID, D3DXVECTOR3& EndPos, DWORD *EndID );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L60) **field_declaration** `int TotalCells () const;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L61) **field_declaration** `NavigationCell* GetCell ( int index );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L66) **field_declaration** `HRESULT MakeAABBNode ( DxAABBNode *pNode, D3DXMATRIX &matComb, DWORD *pCellIndex, DWORD nCellIndex, D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin );`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L67) **field_declaration** `HRESULT GetCenterDistNode ( D3DXMATRIX &matComb, DWORD *pCellIndex, DWORD nCellIndex, D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L68) **field_declaration** `HRESULT GetSizeNode ( D3DXMATRIX &matComb, DWORD *pCellIndex, DWORD nCellIndex, D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L69) **field_declaration** `BOOL IsWithInTriangle ( D3DXMATRIX &matComb, LPD3DXVECTOR3 pvT1, LPD3DXVECTOR3 pvT2, LPD3DXVECTOR3 pvT3, float fDivision, DWORD dwAxis );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L70) **field_declaration** `void IsCollision ( DxAABBNode *pAABBCur, D3DXVECTOR3 &vP1, D3DXVECTOR3 &vP2, D3DXVECTOR3 &vCollision, DWORD &CollisionID );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L71) **field_declaration** `void GetAllCollisionCell ( DWORD *pCollisionCellID, DWORD& CollisionIDCount, D3DXVECTOR3& vAMax, D3DXVECTOR3& vAMin, DxAABBNode *pAABBCur );`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L76) **field_declaration** `void IsCollision ( D3DXVECTOR3 &vPoint1, D3DXVECTOR3 &vPoint2, D3DXVECTOR3 &vCollision, DWORD &CollisionID, BOOL &bCollision );`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L79) **field_declaration** `BOOL GetAABB ( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin );`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L82) **field_declaration** `void SaveFile ( CSerialFile &SFile );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L83) **field_declaration** `void LoadFile ( CSerialFile &SFile, LPDIRECT3DDEVICEQ pd3dDevice=NULL );`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L86) **field_declaration** `CELL_ARRAY m_CellArray;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L87) **field_declaration** `DxAABBNode *m_pAABBTreeRoot;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L89) **field_declaration** `D3DXVECTOR3 *m_pNaviVertex;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L90) **field_declaration** `int m_nNaviVertex;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L92) **field_declaration** `NavigationCell **m_pDACell;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L95) **field_declaration** `int m_PathSession;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L96) **field_declaration** `NavigationHeap m_NavHeap;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L101) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ m_pVB;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L104) **field_declaration** `LPDIRECT3DINDEXBUFFERQ m_pIB;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L106) **field_declaration** `DWORD *m_pErrorID;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L107) **field_declaration** `DWORD m_nErrorID;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L110) **field_declaration** `HRESULT CreateVBIB ( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMESH pMeshData );`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L111) **field_declaration** `HRESULT DeleteVBIB ( );`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L112) **field_declaration** `void Update ( float elapsedTime = 1.0f );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L113) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L1) `#ifndef NAVIGATIONMESH_H`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L2) `#define NAVIGATIONMESH_H`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L146) `#endif`

## Function list
- [L19–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L19-L22) `SNaviIntegrityLog()` → [`SNaviIntegrityLog`](../../../symbols/45.md#sym-452711753a22268ce52edf53efdc34f32263c378)
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L75) `BOOL IsVailedCollision ()` → [`IsVailedCollision`](../../../symbols/52.md#sym-5244257bc1ede4e06a70ce2082d098a4dc69d6c9)
- [L117–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L117-L128) `inline NavigationMesh::NavigationMesh() :m_PathSession(0), m_pAABBTreeRoot(NULL), m_pNaviVertex(NULL), m_pDACell(NULL) , m_pErrorID(NULL), m_nErrorID(0), m_pVB(NULL), m_pIB(NULL)` → [`NavigationMesh`](../../../symbols/35.md#sym-35eda6b0fdb9b60944b750e31b9d6e96a1323954)
- [L130–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L130-L133) `inline NavigationMesh::~NavigationMesh()` → [`~NavigationMesh`](../../../symbols/32.md#sym-32d00dbb2bf88411ef008417419afe2c9eed9b2e)
- [L135–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L135-L138) `inline int NavigationMesh::TotalCells()const` → [`TotalCells`](../../../symbols/6d.md#sym-6d72c79fe8c5bb1dae1f1b89e44d1d781dfb2ec9)
- [L140–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L140-L144) `inline NavigationCell* NavigationMesh::GetCell ( int index )` → [`GetCell`](../../../symbols/c9.md#sym-c9179f6fc17d7db22a1eed3f881c69cb6672fe97)

### SNaviIntegrityLog — [L19–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L19-L22)

`SNaviIntegrityLog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L21) **binary_expression** `sizeof(char)*256`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L21) **call_expression** `memset( StrLog, 0, sizeof(char)*256 )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L21) **sizeof_expression** `sizeof(char)`

### IsVailedCollision — [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L75)

`BOOL IsVailedCollision ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L75) **binary_expression** `m_pAABBTreeRoot!=NULL`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L75) **return_statement** `return m_pAABBTreeRoot!=NULL;`

### NavigationMesh::NavigationMesh — [L117–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L117-L128)

`inline NavigationMesh::NavigationMesh() :m_PathSession(0), m_pAABBTreeRoot(NULL), m_pNaviVertex(NULL), m_pDACell(NULL) , m_pErrorID(NULL), m_nErrorID(0), m_pVB(NULL), m_pIB(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L127) **call_expression** `m_CellArray.clear()`

### NavigationMesh::~NavigationMesh — [L130–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L130-L133)

`inline NavigationMesh::~NavigationMesh()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L132) **call_expression** `Clear()`

### NavigationMesh::TotalCells — [L135–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L135-L138)

`inline int NavigationMesh::TotalCells()const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L137) **call_expression** `m_CellArray.size()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L137) **cast_expression** `(int)m_CellArray.size()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L137) **return_statement** `return ((int)m_CellArray.size());`

### NavigationMesh::GetCell — [L140–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L140-L144)

`inline NavigationCell* NavigationMesh::GetCell ( int index )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L142) **binary_expression** `m_CellArray.size()<SIZE_T(index)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L142) **call_expression** `SIZE_T(index)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L142) **call_expression** `m_CellArray.size()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L142) **if_statement** `if ( m_CellArray.size()<SIZE_T(index) )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L142) **return_statement** `return NULL;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L143) **call_expression** `m_CellArray.at(index)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L143) **return_statement** `return m_CellArray.at(index);`

## Call-name cross-reference candidates
- [`Clear`](../../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L132)
- [`SIZE_T`](../../../symbols/78.md#sym-7817913a615ba3fb96f9c4017b8bda6cab9a4d1c): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L142)
- [`at`](../../../symbols/27.md#sym-27e90dfa57c358acfaf470860f6f72c9282ce995): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L143)
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L127)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L21)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L137), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L142)

## Lexical fallback (review macro or parser coverage)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L28) `typedef std::vector<NavigationCell*> CELL_ARRAY;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L35) `HRESULT CreateNaviMesh ( DxFrame *pNaviFrame, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L38) `BOOL CheckIntegrity ( char *szDebugFullDir );`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L39) `void GotoErrorPosition ( DWORD *pIDs, DWORD nIDs );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L44) `HRESULT SetNaviVertexIndexData ( D3DXVECTOR3 *pNaviVertex, int nNaviVertex, int nDACell );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L47) `void CheckLink ( DWORD *pUsedCell, DWORD StartCellID, DWORD GroupID );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L52) `D3DXVECTOR3 SnapPointToMesh ( DWORD *CellOutID, const D3DXVECTOR3& Point );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L57) `bool BuildNavigationPath ( NavigationPath& NavPath, DWORD StartID, const D3DXVECTOR3& StartPos, DWORD EndID, const D3DXVECTOR3& EndPos, float* pfPathDist = NULL);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L58) `void ResolveMotionOnMesh ( const D3DXVECTOR3& StartPos, DWORD StartID, D3DXVECTOR3& EndPos, DWORD *EndID );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L61) `NavigationCell* GetCell ( int index );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L66) `HRESULT MakeAABBNode ( DxAABBNode *pNode, D3DXMATRIX &matComb, DWORD *pCellIndex, DWORD nCellIndex, D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin );`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L67) `HRESULT GetCenterDistNode ( D3DXMATRIX &matComb, DWORD *pCellIndex, DWORD nCellIndex, D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L68) `HRESULT GetSizeNode ( D3DXMATRIX &matComb, DWORD *pCellIndex, DWORD nCellIndex, D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L70) `void IsCollision ( DxAABBNode *pAABBCur, D3DXVECTOR3 &vP1, D3DXVECTOR3 &vP2, D3DXVECTOR3 &vCollision, DWORD &CollisionID );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L71) `void GetAllCollisionCell ( DWORD *pCollisionCellID, DWORD& CollisionIDCount, D3DXVECTOR3& vAMax, D3DXVECTOR3& vAMin, DxAABBNode *pAABBCur );`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L87) `DxAABBNode *m_pAABBTreeRoot;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L89) `D3DXVECTOR3 *m_pNaviVertex;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L92) `NavigationCell **m_pDACell;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L106) `DWORD *m_pErrorID;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L112) `void Update ( float elapsedTime = 1.0f );`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h#L140) `inline NavigationCell* NavigationMesh::GetCell ( int index )`
