# RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h

Source: [RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h)

- Encoding: `cp949`; lines: 138
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L2) `vector` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L4) `map` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L5) `DxVertexFVF.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxVertexFVF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxVertexFVF.h)

## Types, fields, declarations, enumerators and macros
- [L10–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L10-L21) **struct_specifier** `AttributeIB`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L12) **field_declaration** `DWORD m_dwBaseVertexIndex;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L13) **field_declaration** `DWORD m_dwVertexStart;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L14) **field_declaration** `DWORD m_dwVertexCount;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L15) **field_declaration** `DWORD m_dwFaceStart;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L16) **field_declaration** `DWORD m_dwFaceCount;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L17) **field_declaration** `LPDIRECT3DINDEXBUFFERQ m_rIB;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L19) **declaration** `AttributeIB();`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L20) **declaration** `~AttributeIB();`
- [L26–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L26-L70) **class_specifier** `DxDynamicMesh`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L29) **field_declaration** `static IDirect3DDevice9* g_pd3dDevice;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L32) **type_definition** `typedef std::vector<AttributeIB*> VEC_ATTRIBUTEIB;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L33) **type_definition** `typedef VEC_ATTRIBUTEIB::iterator VEC_ATTRIBUTEIB_ITER;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L35) **field_declaration** `VEC_ATTRIBUTEIB m_vecAttributeIB;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L37) **field_declaration** `LPDIRECT3DTEXTURE9 m_rTexture;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L38) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ m_pVB;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L39) **field_declaration** `DWORD m_dwVertexCUR;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L40) **field_declaration** `DWORD m_dwFaceCUR;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L42) **field_declaration** `DWORD m_dwVertexMAX;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L43) **field_declaration** `DWORD m_dwFaceMAX;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L46) **field_declaration** `void Reset();`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L47) **field_declaration** `void InitVBIB( DWORD dwPointer );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L48) **field_declaration** `void InsertVBIB( VERTEX* pVertices, WORD* pIndices, DWORD dwVertexNUM, DWORD dwFaceNUM );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L49) **field_declaration** `void InsertIB( LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L50) **field_declaration** `void Clone( LPDIRECT3DVERTEXBUFFERQ pVB, LPDIRECT3DINDEXBUFFERQ pIB );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L52) **field_declaration** `void SetTexture( DWORD dwPointer );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L53) **field_declaration** `void CheckVBIB( DWORD dwVertexCount, DWORD dwFaceCount );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L54) **field_declaration** `BYTE* GetFreeVB( DWORD dwVertexNUM );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L55) **field_declaration** `void UnlockVB();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L56) **field_declaration** `void GetVertexFaceMAX( DWORD& dwVertexMAX, DWORD& dwFaceMAX );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L58) **field_declaration** `void Render();`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L61) **field_declaration** `void CreateDoubleVB( DWORD dwMinVertexNUM );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L62) **field_declaration** `void CreateDoubleIB( DWORD dwMinFaceNUM );`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L65) **field_declaration** `void CleanUp();`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L68) **declaration** `DxDynamicMesh();`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L69) **declaration** `~DxDynamicMesh();`
- [L75–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L75-L79) **struct_specifier** `IDFACE`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L77) **field_declaration** `DWORD dwID;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L78) **field_declaration** `DWORD dwFace;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L81) **type_definition** `typedef std::multimap<DWORD,IDFACE> MMAP_TEX;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L82) **type_definition** `typedef MMAP_TEX::iterator MMAP_TEX_ITER;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L83) **type_definition** `typedef MMAP_TEX::reverse_iterator MMAP_TEX_RITER;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L85) **type_definition** `typedef std::multimap<DWORD,DWORD> MAP_INDEX;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L86) **type_definition** `typedef MAP_INDEX::iterator MAP_INDEX_ITER;`
- [L88–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L88-L117) **class_specifier** `SMeshDynamicRenderMan`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L91) **type_definition** `typedef std::vector<DxDynamicMesh*> VEC_DNAMICRENDER;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L92) **type_definition** `typedef VEC_DNAMICRENDER::iterator VEC_DNAMICRENDER_ITER;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L94) **field_declaration** `VEC_DNAMICRENDER m_vecDynamicRENDER;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L96) **field_declaration** `MAP_INDEX m_mapIndex;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L97) **field_declaration** `DWORD m_dwIndexCUR;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L100) **field_declaration** `void Reset();`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L101) **field_declaration** `void Init( DWORD dwPointer, DWORD nCount );`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L102) **field_declaration** `void InsertVBIB( DWORD dwPointer, VERTEX* pVertices, WORD* pIndices, DWORD dwVertexNUM, DWORD dwFaceNUM );`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L103) **field_declaration** `void InsertIB( DWORD dwPointer, LPDIRECT3DINDEXBUFFERQ pIB, DWORD dwVertexStart, DWORD dwFaceStart, DWORD dwFaceCount );`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L104) **field_declaration** `void Clone( LPDIRECT3DVERTEXBUFFERQ pVB, LPDIRECT3DINDEXBUFFERQ pIB );`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L106) **field_declaration** `BYTE* GetFreeVB( DWORD dwPointer, DWORD dwVertexNUM );`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L107) **field_declaration** `BYTE* GetFreeVBInsertIB( DWORD dwIndex, LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable );`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L108) **field_declaration** `void UnlockVB();`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L109) **field_declaration** `void GetVertexFaceMAX( DWORD& dwVertexMAX, DWORD& dwFaceMAX );`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L110) **field_declaration** `BOOL IsGetIndex( DWORD dwPointer, DWORD& nIndex );`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L112) **field_declaration** `void Render();`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L115) **declaration** `SMeshDynamicRenderMan();`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L116) **declaration** `~SMeshDynamicRenderMan();`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L124) **declaration** `void OnCreateDevice( IDirect3DDevice9* pd3dDevice );`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L125) **declaration** `void OnDestroyDevice();`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L127) **declaration** `void Reset();`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L128) **declaration** `void InsertRenderTexID( DWORD dwID, DWORD dwVertex, DWORD dwFace );`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L129) **declaration** `void InsertVBIB( DWORD dwPointer, VERTEX* pVertices, WORD* pIndices, const D3DXATTRIBUTERANGE& dwAttrib );`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L130) **declaration** `void InsertIB( DWORD dwPointer, WORD* pIndices, const D3DXATTRIBUTERANGE& dwAttrib );`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L131) **declaration** `BYTE* GetFreeVB( DWORD dwPointer, DWORD dwVertexStart, DWORD dwFaceCount );`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L132) **declaration** `BYTE* GetFreeVBInsertIB( DWORD dwIndex, LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L133) **declaration** `void UnlockVB();`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L134) **declaration** `BOOL IsGetIndex( DWORD dwPointer, DWORD& nIndex );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L135) **declaration** `void Render( IDirect3DDevice9* pd3dDevice );`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L137) **declaration** `void ReleaseTexture( DWORD dwPointer );`

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L29) `static IDirect3DDevice9* g_pd3dDevice;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L32) `typedef std::vector<AttributeIB*> VEC_ATTRIBUTEIB;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L48) `void InsertVBIB( VERTEX* pVertices, WORD* pIndices, DWORD dwVertexNUM, DWORD dwFaceNUM );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L54) `BYTE* GetFreeVB( DWORD dwVertexNUM );`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L91) `typedef std::vector<DxDynamicMesh*> VEC_DNAMICRENDER;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L102) `void InsertVBIB( DWORD dwPointer, VERTEX* pVertices, WORD* pIndices, DWORD dwVertexNUM, DWORD dwFaceNUM );`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L106) `BYTE* GetFreeVB( DWORD dwPointer, DWORD dwVertexNUM );`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L107) `BYTE* GetFreeVBInsertIB( DWORD dwIndex, LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable );`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L124) `void OnCreateDevice( IDirect3DDevice9* pd3dDevice );`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L129) `void InsertVBIB( DWORD dwPointer, VERTEX* pVertices, WORD* pIndices, const D3DXATTRIBUTERANGE& dwAttrib );`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L130) `void InsertIB( DWORD dwPointer, WORD* pIndices, const D3DXATTRIBUTERANGE& dwAttrib );`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L131) `BYTE* GetFreeVB( DWORD dwPointer, DWORD dwVertexStart, DWORD dwFaceCount );`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L132) `BYTE* GetFreeVBInsertIB( DWORD dwIndex, LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h#L135) `void Render( IDirect3DDevice9* pd3dDevice );`
