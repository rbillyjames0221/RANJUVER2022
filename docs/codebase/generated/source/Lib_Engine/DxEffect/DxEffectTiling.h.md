# RanSource/Lib_Engine/DxEffect/DxEffectTiling.h

Source: [RanSource/Lib_Engine/DxEffect/DxEffectTiling.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h)

- Encoding: `cp949`; lines: 385
- Parsed function definitions: 21; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L11) `./DxEffectFrame.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectFrame.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectFrame.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L13) `Collision.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/Collision.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L14) `list` — external/unresolved
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L16) `map` — external/unresolved
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L17) `algorithm` — external/unresolved
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L18) `NsOCTree.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/NsOCTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTree.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L6-L7) **preproc_def** `#define __DXEFFECTTILING__INCLUDED__`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L21-L22) **preproc_def** `#define USE_TEX_DRAW 0x0001`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L22-L23) **preproc_def** `#define USE_COLOR_DRAW 0x0002`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L24) **struct_specifier** `DxMeshes`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L25) **struct_specifier** `DXMATERIAL`
- [L28–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L28-L51) **struct_specifier** `TILING_PROPERTY_103`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L30) **field_declaration** `DWORD m_dwFlag;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L31) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L32) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L33) **field_declaration** `DWORD m_dwFaces;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L34) **field_declaration** `DWORD m_dwVertices;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L35) **field_declaration** `DWORD m_dwUNIQUE_NUMBER;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L36) **field_declaration** `DWORD m_dwMaterials_B;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L37) **field_declaration** `D3DXMATRIX m_matFrameComb;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L38) **field_declaration** `DWORD m_dwUnknown;`
- [L54–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L54-L79) **struct_specifier** `TILING_PROPERTY`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L56) **field_declaration** `DWORD m_dwFlag;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L58) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L59) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L61) **field_declaration** `DWORD m_dwVertices;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L62) **field_declaration** `DWORD m_dwFaces;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L64) **field_declaration** `DWORD m_dwUNIQUE_NUMBER;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L65) **field_declaration** `DWORD m_dwMaterials_B;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L67) **field_declaration** `D3DXMATRIX m_matFrameComb;`
- [L81–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L81-L383) **class_specifier** `DxEffectTiling`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L86) **field_declaration** `const static DWORD TYPEID;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L87) **field_declaration** `const static DWORD VERSION;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L88) **field_declaration** `const static DWORD FLAG;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L89) **field_declaration** `const static char NAME[];`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L96) **field_declaration** `virtual void GetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer );`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L97) **field_declaration** `virtual void SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L113) **field_declaration** `TILING_PROPERTY m_Property;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L118) **field_declaration** `DWORD m_dwFlag;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L120) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L121) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L123) **field_declaration** `DWORD m_dwVertices;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L124) **field_declaration** `DWORD m_dwFaces;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L126) **field_declaration** `DWORD m_dwUNIQUE_NUMBER;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L127) **field_declaration** `DWORD m_dwMaterials_B;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L129) **field_declaration** `D3DXMATRIX m_matFrameComb;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L136) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedSB;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L137) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawSB;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L139) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedSB_Select;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L140) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawSB_Select;`
- [L143–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L143-L150) **struct_specifier** `VERTEXCOLOR`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L145) **field_declaration** `D3DXVECTOR3 vPos;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L146) **field_declaration** `D3DXVECTOR3 vNor;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L147) **field_declaration** `D3DCOLOR dwColor;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L148) **field_declaration** `D3DXVECTOR2 vTex;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L149) **field_declaration** `const static DWORD FVF;`
- [L153–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L153-L160) **struct_specifier** `POINT`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L155) **field_declaration** `D3DXVECTOR3 vPos;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L156) **field_declaration** `D3DXVECTOR3 vNor;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L157) **field_declaration** `D3DXVECTOR2 vTex;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L158) **field_declaration** `DWORD dwFace_NUM;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L159) **field_declaration** `DWORD dwPointEx;`
- [L162–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L162-L176) **struct_specifier** `POINTA`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L164) **field_declaration** `DWORD dwIndex;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L165) **field_declaration** `POINTA* pNext;`
- [L178–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L178-L197) **struct_specifier** `POINTEX`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L180) **field_declaration** `POINTA* pPoint;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L181) **field_declaration** `D3DXVECTOR3 vPos;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L182) **field_declaration** `DWORD dwMaterial;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L183) **field_declaration** `DWORD dwColor;`
- [L200–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L200-L203) **struct_specifier** `SEPARATEOBJ`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L202) **field_declaration** `VERTEXCOLOR sVertex[3];`
- [L205–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L205-L214) **struct_specifier** `TRIANGLE`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L207) **field_declaration** `BOOL bBase;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L208) **field_declaration** `DWORD dwMaterial;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L216) **type_definition** `typedef std::list<DWORD> TRIANGLELIST;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L217) **type_definition** `typedef TRIANGLELIST::iterator TRIANGLELIST_ITER;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L219) **type_definition** `typedef std::list<SEPARATEOBJ> FACELIST;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L220) **type_definition** `typedef FACELIST::iterator FACELIST_ITER;`
- [L222–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L222-L241) **struct_specifier** `MATERIALEX`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L224) **field_declaration** `LPDIRECT3DTEXTUREQ pTexture;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L225) **field_declaration** `std::string strTexture;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L227) **field_declaration** `TRIANGLELIST listTriangle;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L228) **field_declaration** `FACELIST listFace;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L230) **field_declaration** `BOOL m_bAlpha;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L231) **field_declaration** `DxSingleTexMesh* m_pMeshList;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L240) **declaration** `~MATERIALEX();`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L244) **field_declaration** `void CreateAABBOctree ( LPDIRECT3DDEVICEQ pd3dDevice, MATERIALEX* pMaterialEX );`
- [L246–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L246-L251) **struct_specifier** `VERTEXDATA`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L248) **field_declaration** `BOOL bEqual;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L249) **field_declaration** `DWORD dwNUM;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L250) **field_declaration** `DWORD dwNUM_EX;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L254) **field_declaration** `POINT* m_pPoint;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L256) **field_declaration** `DWORD m_dwPointEX;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L257) **field_declaration** `POINTEX* m_pPointEX;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L259) **field_declaration** `DWORD m_dwPointEX_Load;`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L260) **field_declaration** `POINTEX* m_pPointEX_Load;`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L262) **field_declaration** `TRIANGLE* m_pTriangle;`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L264) **field_declaration** `DWORD m_dwMaterials;`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L265) **field_declaration** `DXMATERIAL* m_pMaterials;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L268) **field_declaration** `DWORD m_dwCurPOINT;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L269) **field_declaration** `DWORD m_dwCurPOINT_PREV;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L270) **field_declaration** `TRIANGLELIST m_listSelectTriangle;`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L273) **field_declaration** `DWORD m_dwCurTILE;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L274) **field_declaration** `D3DXCOLOR m_cCurCOLOR;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L275) **field_declaration** `D3DXCOLOR m_cCurRANDOM;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L276) **field_declaration** `BOOL m_bSelectDRAW;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L279) **type_definition** `typedef std::map<DWORD,MATERIALEX*> MATERIALMAP;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L280) **type_definition** `typedef MATERIALMAP::iterator MATERIALMAP_ITER;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L282) **field_declaration** `MATERIALMAP m_mapMaterials;`
- [L285–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L285-L289) **struct_specifier** `FINDEX`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L287) **field_declaration** `DWORD dwEX;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L288) **field_declaration** `D3DXVECTOR3 vPos;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L290) **type_definition** `typedef std::multimap<float,FINDEX> FINDEXMAP;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L291) **type_definition** `typedef FINDEXMAP::iterator FINDEXMAP_ITER;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L293) **field_declaration** `FINDEXMAP m_mapFindEX;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L296) **field_declaration** `virtual HRESULT AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L298) **field_declaration** `virtual HRESULT AdaptToDxFrame ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L299) **field_declaration** `virtual HRESULT AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L302) **field_declaration** `static HRESULT CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L303) **field_declaration** `static HRESULT ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L306) **field_declaration** `virtual HRESULT OneTimeSceneInit ();`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L307) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L308) **field_declaration** `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L310) **field_declaration** `virtual HRESULT InvalidateDeviceObjects ();`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L311) **field_declaration** `virtual HRESULT DeleteDeviceObjects ();`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L312) **field_declaration** `virtual HRESULT FinalCleanup();`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L315) **field_declaration** `virtual HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L316) **field_declaration** `virtual HRESULT Render ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L318) **field_declaration** `HRESULT Render_Select ( LPDIRECT3DDEVICEQ pd3dDevice, BOOL bCenter );`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L322) **field_declaration** `void SetBaseQuad( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs );`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L324) **field_declaration** `void SetPointData ( VERTEX* pVertices, WORD* pIndices );`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L325) **field_declaration** `void SetTriangleData ( DxMeshes *pmsMeshs );`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L327) **field_declaration** `BOOL DxFindPoint ( D3DXVECTOR3 vPos, DWORD _dwIndex );`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L329) **field_declaration** `BOOL CheckTriangleUSE ( MATERIALMAP_ITER& iter, TRIANGLELIST_ITER &iterTriangle, DWORD dwFaceNUM );`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L331) **field_declaration** `void CreateTiles ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L332) **field_declaration** `void CreateTile ( LPDIRECT3DDEVICEQ pd3dDevice, MATERIALMAP_ITER& iterMaterial );`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L334) **field_declaration** `void OneSrcTriangle ( VERTEXDATA* pData, FACELIST& pRoot );`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L335) **field_declaration** `void TwoSrcTriangle ( VERTEXDATA* pData, FACELIST& pRoot );`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L336) **field_declaration** `void ThrSrcTriangle ( VERTEXDATA* pData, FACELIST& pRoot );`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L337) **field_declaration** `void SetSeparateList ( FACELIST& pRoot, const VERTEXCOLOR& sVertex_0, const VERTEXCOLOR& sVertex_1, const VERTEXCOLOR& sVertex_2 );`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L339) **field_declaration** `void BaseTileSetting ();`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L341) **field_declaration** `void BlendTileSetting ();`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L343) **field_declaration** `void RenderTiles ( LPDIRECT3DDEVICEQ pd3dDevice, MATERIALMAP& mapMaterials );`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L344) **field_declaration** `void RenderTiles ( LPDIRECT3DDEVICEQ pd3dDevice, MATERIALEX* pMaterialEX );`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L347) **field_declaration** `BOOL IsTriangle ( D3DXVECTOR3 vPickRayOrig, D3DXVECTOR3 vPickRayDir );`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L348) **field_declaration** `void SetListBox ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L350) **field_declaration** `void TileEdit ( D3DXVECTOR3 vPickRayOrig, D3DXVECTOR3 vPickRayDir );`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L351) **field_declaration** `void DxLeftMouseClick ();`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L352) **field_declaration** `void DeleteClick ();`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L355) **field_declaration** `char* GetStrList( DWORD i );`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L356) **field_declaration** `BOOL SetStrList( LPDIRECT3DDEVICEQ pd3dDevice, const char* cName );`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L367) **field_declaration** `void DeleteColorALL();`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L371) **declaration** `DxEffectTiling ();`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L372) **declaration** `virtual ~DxEffectTiling ();`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L375) **field_declaration** `virtual void SaveBuffer ( CSerialFile &SFile );`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L376) **field_declaration** `virtual void LoadBufferSet ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L377) **field_declaration** `virtual void LoadBuffer ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L382) **field_declaration** `virtual HRESULT CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice );`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L5) `#if !defined(__DXEFFECTTILING__INCLUDED__)`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L6) `#define __DXEFFECTTILING__INCLUDED__`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L8) `#if _MSC_VER > 1000`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L10) `#endif`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L21) `#define USE_TEX_DRAW 0x0001`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L22) `#define USE_COLOR_DRAW 0x0002`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L385) `#endif`

## Function list
- [L40–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L40-L50) `TILING_PROPERTY_103 () : m_vMax(0.f,0.f,0.f), m_vMin(0.f,0.f,0.f), m_dwVertices(0), m_dwFaces(0), m_dwMaterials_B(0), m_dwUNIQUE_NUMBER(1), m_dwUnknown(0)` → [`TILING_PROPERTY_103`](../../../symbols/f4.md#sym-f42c36ac621f9765a85783ee7b2628524930e50f)
- [L69–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L69-L78) `TILING_PROPERTY () : m_vMax(0.f,0.f,0.f), m_vMin(0.f,0.f,0.f), m_dwVertices(0), m_dwFaces(0), m_dwMaterials_B(0), m_dwUNIQUE_NUMBER(1)` → [`TILING_PROPERTY`](../../../symbols/c2.md#sym-c29358826f1301d5a2e1fe625e6ffa8c8c318636)
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L92) `virtual DWORD GetTypeID ()` → [`GetTypeID`](../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L93) `virtual DWORD GetFlag ()` → [`GetFlag`](../../../symbols/f5.md#sym-f576cd270458ab637742f67325fc1ed7b9255fb2)
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L94) `virtual const char* GetName ()` → [`GetName`](../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L100–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L100-L103) `void SetProperty ( TILING_PROPERTY& Property )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L104) `TILING_PROPERTY& GetProperty ()` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L167–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L167-L170) `POINTA() : pNext(NULL)` → [`POINTA`](../../../symbols/bb.md#sym-bb257a77b2f933a604da2ea3f6fb8e5225234679)
- [L172–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L172-L175) `~POINTA()` → [`~POINTA`](../../../symbols/90.md#sym-9084faf455bf99f2cd15a906de41df1b1c88fe39)
- [L185–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L185-L191) `POINTEX() : pPoint(NULL), vPos(0.f,0.f,0.f), dwMaterial(0), dwColor(0x00ffffff)` → [`POINTEX`](../../../symbols/83.md#sym-83a5b3416dd2dbcc12ec6584cfc49a4c4505e2c9)
- [L193–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L193-L196) `~POINTEX()` → [`~POINTEX`](../../../symbols/b8.md#sym-b891aea9fc172c4e56e139176ec0014970db2260)
- [L210–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L210-L213) `TRIANGLE() : bBase(TRUE)` → [`TRIANGLE`](../../../symbols/cc.md#sym-cc3f02661e565c60af61c3eaace5ed21fe5a8457)
- [L233–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L233-L238) `MATERIALEX () : pTexture(NULL), m_bAlpha(FALSE), m_pMeshList(NULL)` → [`MATERIALEX`](../../../symbols/50.md#sym-5020bb1e066cfd606ff8a264da1f5ed85ce3b4fd)
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L358) `void SetCurMaterial ( DWORD i )` → [`SetCurMaterial`](../../../symbols/c4.md#sym-c4c849099fecf9352856b57aaecbea243935c034)
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L359) `DWORD GetCurMaterial ()` → [`GetCurMaterial`](../../../symbols/e4.md#sym-e48a93cdd45e38f7ce2242765645b8ca47f0cf65)
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L360) `void SetCurColor ( D3DXCOLOR cColor )` → [`SetCurColor`](../../../symbols/f3.md#sym-f34692de8a64985ff0c2c9e18db12f5b9b581112)
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L361) `D3DXCOLOR GetCurColor ()` → [`GetCurColor`](../../../symbols/b4.md#sym-b49a1c8b1e91987db3c66372cfcce7d844d620ed)
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L362) `void SetColorRandom ( D3DXCOLOR cRandom )` → [`SetColorRandom`](../../../symbols/6a.md#sym-6a1b64f0d83f1f9e0fd9bb7e2ae2eeaebefa210b)
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L363) `D3DXCOLOR GetColorRandom ()` → [`GetColorRandom`](../../../symbols/bc.md#sym-bcdba3ed5306c52d52fe0fefc9938daa4e0b7c33)
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L364) `void SetSelectDraw ( BOOL bUse )` → [`SetSelectDraw`](../../../symbols/19.md#sym-193e02279cb33a6006ea4ed3c00cb3b46aecb71e)
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L365) `BOOL GetSelectDraw ()` → [`GetSelectDraw`](../../../symbols/bc.md#sym-bc7c71f6635531f9b464b680ced8c2e99654eac8)

### TILING_PROPERTY_103 — [L40–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L40-L50)

`TILING_PROPERTY_103 () : m_vMax(0.f,0.f,0.f), m_vMin(0.f,0.f,0.f), m_dwVertices(0), m_dwFaces(0), m_dwMaterials_B(0), m_dwUNIQUE_NUMBER(1), m_dwUnknown(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L49) **assignment_expression** `m_dwFlag = USE_TEX_DRAW`

### TILING_PROPERTY — [L69–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L69-L78)

`TILING_PROPERTY () : m_vMax(0.f,0.f,0.f), m_vMin(0.f,0.f,0.f), m_dwVertices(0), m_dwFaces(0), m_dwMaterials_B(0), m_dwUNIQUE_NUMBER(1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L77) **assignment_expression** `m_dwFlag = USE_TEX_DRAW`

### GetTypeID — [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L92)

`virtual DWORD GetTypeID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L92) **return_statement** `return TYPEID;`

### GetFlag — [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L93)

`virtual DWORD GetFlag ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L93) **return_statement** `return FLAG;`

### GetName — [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L94)

`virtual const char* GetName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L94) **return_statement** `return NAME;`

### SetProperty — [L100–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L100-L103)

`void SetProperty ( TILING_PROPERTY& Property )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L102) **assignment_expression** `m_Property = Property`

### GetProperty — [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L104)

`TILING_PROPERTY& GetProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L104) **return_statement** `return m_Property;`

### POINTA — [L167–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L167-L170)

`POINTA() : pNext(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~POINTA — [L172–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L172-L175)

`~POINTA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L174) **call_expression** `SAFE_DELETE ( pNext )`

### POINTEX — [L185–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L185-L191)

`POINTEX() : pPoint(NULL), vPos(0.f,0.f,0.f), dwMaterial(0), dwColor(0x00ffffff)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~POINTEX — [L193–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L193-L196)

`~POINTEX()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L195) **call_expression** `SAFE_DELETE ( pPoint )`

### TRIANGLE — [L210–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L210-L213)

`TRIANGLE() : bBase(TRUE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### MATERIALEX — [L233–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L233-L238)

`MATERIALEX () : pTexture(NULL), m_bAlpha(FALSE), m_pMeshList(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SetCurMaterial — [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L358)

`void SetCurMaterial ( DWORD i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L358) **assignment_expression** `m_dwCurTILE=i`

### GetCurMaterial — [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L359)

`DWORD GetCurMaterial ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L359) **return_statement** `return m_dwCurTILE;`

### SetCurColor — [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L360)

`void SetCurColor ( D3DXCOLOR cColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L360) **assignment_expression** `m_cCurCOLOR=cColor`

### GetCurColor — [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L361)

`D3DXCOLOR GetCurColor ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L361) **return_statement** `return m_cCurCOLOR;`

### SetColorRandom — [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L362)

`void SetColorRandom ( D3DXCOLOR cRandom )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L362) **assignment_expression** `m_cCurRANDOM=cRandom`

### GetColorRandom — [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L363)

`D3DXCOLOR GetColorRandom ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L363) **return_statement** `return m_cCurRANDOM;`

### SetSelectDraw — [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L364)

`void SetSelectDraw ( BOOL bUse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L364) **assignment_expression** `m_bSelectDRAW=bUse`

### GetSelectDraw — [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L365)

`BOOL GetSelectDraw ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L365) **return_statement** `return m_bSelectDRAW;`

## Global, member initializer and inline expression evidence
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L5) **unary_expression** `!defined(__DXEFFECTTILING__INCLUDED__)`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L8) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L174), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L195)

## Lexical fallback (review macro or parser coverage)
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L165) `POINTA* pNext;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L180) `POINTA* pPoint;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L231) `DxSingleTexMesh* m_pMeshList;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L244) `void CreateAABBOctree ( LPDIRECT3DDEVICEQ pd3dDevice, MATERIALEX* pMaterialEX );`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L254) `POINT* m_pPoint;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L257) `POINTEX* m_pPointEX;`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L260) `POINTEX* m_pPointEX_Load;`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L262) `TRIANGLE* m_pTriangle;`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L265) `DXMATERIAL* m_pMaterials;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L279) `typedef std::map<DWORD,MATERIALEX*> MATERIALMAP;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L296) `virtual HRESULT AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L298) `virtual HRESULT AdaptToDxFrame ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L299) `virtual HRESULT AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L316) `virtual HRESULT Render ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L322) `void SetBaseQuad( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs );`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L324) `void SetPointData ( VERTEX* pVertices, WORD* pIndices );`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L325) `void SetTriangleData ( DxMeshes *pmsMeshs );`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L334) `void OneSrcTriangle ( VERTEXDATA* pData, FACELIST& pRoot );`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L335) `void TwoSrcTriangle ( VERTEXDATA* pData, FACELIST& pRoot );`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L336) `void ThrSrcTriangle ( VERTEXDATA* pData, FACELIST& pRoot );`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L344) `void RenderTiles ( LPDIRECT3DDEVICEQ pd3dDevice, MATERIALEX* pMaterialEX );`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L355) `char* GetStrList( DWORD i );`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L356) `BOOL SetStrList( LPDIRECT3DDEVICEQ pd3dDevice, const char* cName );`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h#L382) `virtual HRESULT CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice );`
