# RanSource/Lib_Engine/Meshs/DxSMeshDATA.h

Source: [RanSource/Lib_Engine/Meshs/DxSMeshDATA.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h)

- Encoding: `utf-8-sig`; lines: 38
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L4) `DxVertexFVF.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxVertexFVF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxVertexFVF.h)

## Types, fields, declarations, enumerators and macros
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L3) **class_specifier** `CSerialFile`
- [L11–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L11-L38) **struct_specifier** `DxSMeshDATA`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L13) **field_declaration** `DWORD m_dwVertices;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L14) **field_declaration** `DWORD m_dwFaces;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L15) **field_declaration** `DWORD m_dwFVF;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L16) **field_declaration** `DWORD m_dwSizeFVF;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L17) **field_declaration** `DWORD m_dwAttrib;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L19) **field_declaration** `BYTE* m_pVertices;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L20) **field_declaration** `LPDIRECT3DINDEXBUFFER9 m_pIB;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L21) **field_declaration** `D3DXATTRIBUTERANGE* m_pAttribTable;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L23) **field_declaration** `void Convert( IDirect3DDevice9 *pd3dDevice, LPD3DXMESH pMesh );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L25) **field_declaration** `DWORD GetBoneNUM( float fWeight1, float fWeight2, float fWeight3, float fWeight4 );`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L26) **field_declaration** `void ConvertSkinnedMesh_0( PBYTE& pDest, BYTE* pSrc, DWORD dwVertices );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L27) **field_declaration** `void ConvertSkinnedMesh_1( PBYTE& pDest, BYTE* pSrc, DWORD dwVertices );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L28) **field_declaration** `void ConvertSkinnedMesh_2( PBYTE& pDest, BYTE* pSrc, DWORD dwVertices );`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L29) **field_declaration** `void ConvertSkinnedMesh_3( PBYTE& pDest, BYTE* pSrc, DWORD dwVertices );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L30) **field_declaration** `void ConvertSkinnedMesh_4( PBYTE& pDest, BYTE* pSrc, DWORD dwVertices );`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L32) **field_declaration** `void CleanUp();`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L33) **field_declaration** `void Save( CSerialFile& SFile );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L34) **field_declaration** `void Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L36) **declaration** `DxSMeshDATA();`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L37) **declaration** `~DxSMeshDATA();`

## Lexical fallback (review macro or parser coverage)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L19) `BYTE* m_pVertices;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L21) `D3DXATTRIBUTERANGE* m_pAttribTable;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L23) `void Convert( IDirect3DDevice9 *pd3dDevice, LPD3DXMESH pMesh );`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L26) `void ConvertSkinnedMesh_0( PBYTE& pDest, BYTE* pSrc, DWORD dwVertices );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L27) `void ConvertSkinnedMesh_1( PBYTE& pDest, BYTE* pSrc, DWORD dwVertices );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L28) `void ConvertSkinnedMesh_2( PBYTE& pDest, BYTE* pSrc, DWORD dwVertices );`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L29) `void ConvertSkinnedMesh_3( PBYTE& pDest, BYTE* pSrc, DWORD dwVertices );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h#L30) `void ConvertSkinnedMesh_4( PBYTE& pDest, BYTE* pSrc, DWORD dwVertices );`
