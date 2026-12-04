# RanSource/Lib_Engine/DxEffect/DxFrameAni.h

Source: [RanSource/Lib_Engine/DxEffect/DxFrameAni.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h)

- Encoding: `cp949`; lines: 150
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L2) `map` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L4) `./DxTextureEffMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxTextureEffMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTextureEffMan.h)

## Types, fields, declarations, enumerators and macros
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L7) **struct_specifier** `DxFrame`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L8) **class_specifier** `DxAnimationMan`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L9) **class_specifier** `DxTexEffBase`
- [L14–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L14-L41) **class_specifier** `DxFrameAttribute`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L17) **field_declaration** `DxFrame* m_pFrameLink;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L18) **field_declaration** `DWORD m_dwVertexStart;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L19) **field_declaration** `DWORD m_dwVertexCount;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L20) **field_declaration** `DWORD m_dwFaceStart;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L21) **field_declaration** `DWORD m_dwFaceCount;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L24) **field_declaration** `DxFrameAttribute* m_pNext;`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L27-L28) **field_declaration** `void SetFrameAttribute( DxFrame* pFrame, const DWORD& dwVertexStart, const DWORD& dwVertexCount, const DWORD& dwFaceStart, const DWORD& dwFaceCount );`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L31) **field_declaration** `void Render( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L34) **field_declaration** `void Save( CSerialFile& SFile );`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L35) **field_declaration** `void Load( CSerialFile& SFile, DxAnimationMan* pAniManHead );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L36) **field_declaration** `void CleanUp();`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L39) **declaration** `DxFrameAttribute();`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L40) **declaration** `~DxFrameAttribute();`
- [L47–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L47-L120) **class_specifier** `DxFrameAniVBTEX`
- [L50–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L50-L56) **struct_specifier** `VERTEX`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L52) **field_declaration** `D3DXVECTOR3 vPos;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L53) **field_declaration** `D3DXVECTOR3 vNor;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L54) **field_declaration** `D3DXVECTOR2 vTex;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L55) **field_declaration** `static const DWORD FVF;`
- [L58–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L58-L77) **struct_specifier** `ANIMESH`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L60) **field_declaration** `DWORD m_dwVertices;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L61) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ m_pVB;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L62) **field_declaration** `DWORD m_dwFaces;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L63) **field_declaration** `LPDIRECT3DINDEXBUFFERQ m_pIB;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L64) **field_declaration** `DxFrameAttribute* m_pFrameAttrib;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L66) **field_declaration** `ANIMESH* m_pNext;`
- [L68–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L68-L69) **field_declaration** `void CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, VERTEX* pArrayVB, const DWORD& dwVertices, WORD* pArrayIB, const DWORD& dwFaces, DxFrameAttribute* pAttribute );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L71) **field_declaration** `void Save( CSerialFile& SFile );`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L72) **field_declaration** `void Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxAnimationMan* pAniManHead );`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L73) **field_declaration** `void CleanUp();`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L75) **declaration** `ANIMESH();`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L76) **declaration** `~ANIMESH();`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L80) **field_declaration** `static const DWORD VERSION;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L83) **field_declaration** `DWORD m_dwNumVB;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L84) **field_declaration** `VERTEX* m_pArrayVB;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L85) **field_declaration** `DWORD m_dwFaces;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L86) **field_declaration** `WORD* m_pArrayIB;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L88) **field_declaration** `DxFrameAttribute* m_pFrameAttribHead;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L91) **field_declaration** `ANIMESH* m_pAniMesh;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L92) **field_declaration** `char* m_pTexName;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L93) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTex;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L94) **field_declaration** `TextureManager::EM_TEXTYPE m_emType;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L95) **field_declaration** `DWORD m_dwFlag;`
- [L98–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L98-L100) **field_declaration** `void AddCloneMesh( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pFrame, LPD3DXMESH pMesh, const DWORD& dwVertexStart, const DWORD& dwVertexCount, const DWORD& dwFaceStart, const DWORD& dwFaceCount );`
- [L101–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L101-L102) **field_declaration** `void AddCloneMesh( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pFrame, LPDIRECT3DVERTEXBUFFERQ pVB, LPDIRECT3DINDEXBUFFERQ pIB, const DWORD& dwVertexStart, const DWORD& dwVertexCount, const DWORD& dwFaceStart, const DWORD& dwFaceCount );`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L104) **field_declaration** `void CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, const char* pName, DxTextureEffMan* pTexEffMan );`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L105) **field_declaration** `void CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L108) **field_declaration** `void Render( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L109) **field_declaration** `void RenderTexEff( LPDIRECT3DDEVICEQ pd3dDevice, DxTextureEffMan::MAPTEXEFF* pTexEffList );`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L110) **field_declaration** `void RenderOnly( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L113) **field_declaration** `void Save( CSerialFile& SFile );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L114) **field_declaration** `void Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxAnimationMan* pAniManHead, const char* pName );`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L115) **field_declaration** `void CleanUp();`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L118) **declaration** `DxFrameAniVBTEX();`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L119) **declaration** `~DxFrameAniVBTEX();`
- [L126–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L126-L150) **class_specifier** `DxFrameAni`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L129) **field_declaration** `static const DWORD VERSION;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L132) **type_definition** `typedef std::map<std::string,DxFrameAniVBTEX*> MAPTEXFRAMEANI;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L133) **type_definition** `typedef MAPTEXFRAMEANI::iterator MAPTEXFRAMEANI_ITER;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L135) **field_declaration** `MAPTEXFRAMEANI m_mapFrameAni;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L138) **field_declaration** `void SetFrameLink( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pFrame );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L139) **field_declaration** `void CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, DxTextureEffMan* pTexEffMan );`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L140) **field_declaration** `void Render( LPDIRECT3DDEVICEQ pd3dDevice, DxTextureEffMan::MAPTEXEFF* pTexEffList );`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L141) **field_declaration** `void Render_EDIT( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L144) **field_declaration** `void Save( CSerialFile& SFile );`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L145) **field_declaration** `void Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxAnimationMan* pAniManHead );`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L148) **declaration** `DxFrameAni();`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L149) **declaration** `~DxFrameAni();`

## Lexical fallback (review macro or parser coverage)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L17) `DxFrame* m_pFrameLink;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L24) `DxFrameAttribute* m_pNext;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L27) `void SetFrameAttribute( DxFrame* pFrame, const DWORD& dwVertexStart, const DWORD& dwVertexCount,`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L35) `void Load( CSerialFile& SFile, DxAnimationMan* pAniManHead );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L64) `DxFrameAttribute* m_pFrameAttrib;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L66) `ANIMESH* m_pNext;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L68) `void CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, VERTEX* pArrayVB, const DWORD& dwVertices,`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L69) `WORD* pArrayIB, const DWORD& dwFaces, DxFrameAttribute* pAttribute );`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L72) `void Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxAnimationMan* pAniManHead );`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L84) `VERTEX* m_pArrayVB;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L86) `WORD* m_pArrayIB;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L88) `DxFrameAttribute* m_pFrameAttribHead;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L91) `ANIMESH* m_pAniMesh;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L92) `char* m_pTexName;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L98) `void AddCloneMesh( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pFrame, LPD3DXMESH pMesh,`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L101) `void AddCloneMesh( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pFrame, LPDIRECT3DVERTEXBUFFERQ pVB, LPDIRECT3DINDEXBUFFERQ pIB,`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L104) `void CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, const char* pName, DxTextureEffMan* pTexEffMan );`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L109) `void RenderTexEff( LPDIRECT3DDEVICEQ pd3dDevice, DxTextureEffMan::MAPTEXEFF* pTexEffList );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L114) `void Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxAnimationMan* pAniManHead, const char* pName );`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L132) `typedef std::map<std::string,DxFrameAniVBTEX*> MAPTEXFRAMEANI;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L138) `void SetFrameLink( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pFrame );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L139) `void CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, DxTextureEffMan* pTexEffMan );`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L140) `void Render( LPDIRECT3DDEVICEQ pd3dDevice, DxTextureEffMan::MAPTEXEFF* pTexEffList );`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h#L145) `void Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxAnimationMan* pAniManHead );`
