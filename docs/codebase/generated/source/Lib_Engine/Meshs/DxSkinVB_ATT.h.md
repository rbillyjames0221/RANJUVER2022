# RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h

Source: [RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h)

- Encoding: `utf-8-sig`; lines: 32
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L3) **class_specifier** `CSerialFile`
- [L9–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L9-L32) **struct_specifier** `DxSkinVB_ATT`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L11) **field_declaration** `DWORD m_dwVertices;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L12) **field_declaration** `DWORD m_dwFaces;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L13) **field_declaration** `DWORD m_dwFVF;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L14) **field_declaration** `DWORD m_dwPosFVF;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L15) **field_declaration** `DWORD m_dwSizeFVF;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L16) **field_declaration** `DWORD m_dwScaleFVF;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L17) **field_declaration** `DWORD m_dwScaleSizeFVF;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L18) **field_declaration** `DWORD m_dwAttrib;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L19) **field_declaration** `LPDIRECT3DVERTEXBUFFER9 m_pScaleVB;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L20) **field_declaration** `D3DXATTRIBUTERANGE* m_pAttribTable;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L22) **field_declaration** `void CloneMeshNONINDEXED( IDirect3DDevice9 *pd3dDevice, LPD3DXMESH pMesh );`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L23) **field_declaration** `void CloneMeshNONINDEXED( IDirect3DDevice9 *pd3dDevice, LPD3DXSKININFO pSkinInfo, DWORD *pAdjacency, LPD3DXMESH pMesh );`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L24) **field_declaration** `void CloneAttribTable( LPD3DXMESH pMesh );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L25) **field_declaration** `void Clear();`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L27) **field_declaration** `void Save( CSerialFile& SFile );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L28) **field_declaration** `void Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, LPD3DXMESH pMesh );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L30) **declaration** `DxSkinVB_ATT();`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L31) **declaration** `~DxSkinVB_ATT();`

## Lexical fallback (review macro or parser coverage)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L20) `D3DXATTRIBUTERANGE* m_pAttribTable;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L22) `void CloneMeshNONINDEXED( IDirect3DDevice9 *pd3dDevice, LPD3DXMESH pMesh );`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h#L23) `void CloneMeshNONINDEXED( IDirect3DDevice9 *pd3dDevice, LPD3DXSKININFO pSkinInfo, DWORD *pAdjacency, LPD3DXMESH pMesh );`
