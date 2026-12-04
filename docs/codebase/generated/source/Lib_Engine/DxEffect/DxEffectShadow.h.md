# RanSource/Lib_Engine/DxEffect/DxEffectShadow.h

Source: [RanSource/Lib_Engine/DxEffect/DxEffectShadow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h)

- Encoding: `cp949`; lines: 402
- Parsed function definitions: 16; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L11) `./DxEffectFrame.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectFrame.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectFrame.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L13) `map` — external/unresolved
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L73) `NsOCTree.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/NsOCTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTree.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L6-L7) **preproc_def** `#define AFX_DXEFFECTSHADOW_H__INCLUDED_`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L16) **struct_specifier** `DxFrame`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L17) **struct_specifier** `DxMeshes`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L18) **class_specifier** `DxFrameMesh`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L19) **class_specifier** `DxSetLandMan`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L21-L22) **preproc_def** `#define USESTATICSHADOW 0x001`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L22-L23) **preproc_def** `#define USEDIRECTSHADOW 0x002`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L23-L24) **preproc_def** `#define USEPOINTSHADOW 0x004`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L24-L25) **preproc_def** `#define USECHANGESHADOW 0x008`
- [L26–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L26-L50) **struct_specifier** `SHADOW_PROPERTY`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L28) **field_declaration** `DWORD m_dwFlag;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L29) **field_declaration** `D3DXVECTOR3 m_vViewMax;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L30) **field_declaration** `D3DXVECTOR3 m_vViewMin;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L31) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L32) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L33) **field_declaration** `DWORD m_dwTexSize;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L34) **field_declaration** `float m_fShadowD;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L35) **field_declaration** `float m_fShadowP;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L37) **field_declaration** `float m_fViewMoveX;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L38) **field_declaration** `float m_fViewMoveZ;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L40) **field_declaration** `char m_szFilter[MAX_PATH];`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L41) **field_declaration** `char m_szTexDayTime[MAX_PATH];`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L42) **field_declaration** `char m_szTexNight[MAX_PATH];`
- [L52–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L52-L72) **struct_specifier** `SHADOW_PROPERTY_100`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L54) **field_declaration** `DWORD m_dwFlag;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L55) **field_declaration** `D3DXVECTOR3 m_vViewMax;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L56) **field_declaration** `D3DXVECTOR3 m_vViewMin;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L57) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L58) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L59) **field_declaration** `DWORD m_dwTexSize;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L60) **field_declaration** `float m_fShadowD;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L61) **field_declaration** `float m_fShadowP;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L62) **field_declaration** `char m_szFilter[MAX_PATH];`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L63) **field_declaration** `char m_szTexDayTime[MAX_PATH];`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L64) **field_declaration** `char m_szTexNight[MAX_PATH];`
- [L76–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L76-L81) **struct_specifier** `SHADOW_TEX1`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L78) **field_declaration** `D3DXVECTOR3 vPos;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L79) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L80) **field_declaration** `static const DWORD FVF = D3DFVF_XYZ\|D3DFVF_TEX1;`
- [L83–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L83-L89) **struct_specifier** `SHADOW_TEX1_COLOR`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L85) **field_declaration** `D3DXVECTOR3 vPos;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L86) **field_declaration** `D3DCOLOR vColor;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L87) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L88) **field_declaration** `static const DWORD FVF = D3DFVF_XYZ\|D3DFVF_DIFFUSE\|D3DFVF_TEX1;`
- [L91–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L91-L190) **class_specifier** `DxShadowTree`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L96) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L97) **field_declaration** `float m_fMaxX, m_fMaxY, m_fMaxZ;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L101) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L102) **field_declaration** `float m_fMinX, m_fMinY, m_fMinZ;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L105) **field_declaration** `DxShadowTree *m_pLeftChild;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L106) **field_declaration** `DxShadowTree *m_pRightChild;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L108) **field_declaration** `float m_fDisX;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L109) **field_declaration** `float m_fDisY;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L110) **field_declaration** `float m_fDisZ;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L112) **field_declaration** `LPD3DXMESH m_pOcMesh;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L114) **field_declaration** `D3DXVECTOR3* m_pPosSRC;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L115) **field_declaration** `DWORD m_dwVertNUM;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L116) **field_declaration** `DWORD m_dwFaceNUM;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L119) **field_declaration** `DWORD m_dwFileCur;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L120) **field_declaration** `BOOL m_bLoad;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L122) **field_declaration** `D3DXVECTOR3 m_vViewMin;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L123) **field_declaration** `D3DXVECTOR3 m_vViewMax;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L124) **field_declaration** `float m_fMicroSize;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L126) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ m_pCharVB;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L127) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ m_pStaticVB;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L128) **field_declaration** `LPDIRECT3DINDEXBUFFERQ m_pStaticIB;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L138) **field_declaration** `void CreateVBIB ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L139) **field_declaration** `void CloneData ( LPDIRECT3DDEVICEQ pd3dDevice, DxShadowTree* pSrc );`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L140) **field_declaration** `void MakeCharShadowUV ( const D3DXMATRIX& matDirect );`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L141) **field_declaration** `void MakeStaticShadowUV ( const D3DXVECTOR3& vMin, const D3DXVECTOR3& vMax, const float fSize );`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L142) **field_declaration** `void StaticShadowDraw ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pTex );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L143) **field_declaration** `void CharShadowDraw ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pTex );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L146) **field_declaration** `void CleanUp();`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L147) **field_declaration** `void CreateVB ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3* pPos );`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L148) **field_declaration** `void MakeStaticShadowUV ( const D3DXVECTOR3* pPos, const D3DXVECTOR3& vMin, const D3DXVECTOR3& vMax, const float fSize );`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L149) **field_declaration** `void SetShadowUV_Day ( SHADOW_TEX1_COLOR& pVert, const D3DXVECTOR3& sPos, const D3DXMATRIX& matDirect );`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L152) **field_declaration** `void Save ( CSerialFile& SFile );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L153) **field_declaration** `void Load ( CSerialFile& SFile );`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L154) **field_declaration** `void DynamicLoad ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile );`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L191) **type_definition** `typedef DxShadowTree* PDXSHADOWTREE;`
- [L193–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L193-L231) **class_specifier** `DxShadowAABB`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L196) **field_declaration** `DxShadowTree* m_pTree;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L199) **field_declaration** `void Create ( LPDIRECT3DDEVICEQ pd3dDevice, VERTEX* pVert, WORD* pIndex, DWORD dwFace, D3DXMATRIX& matWorld );`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L200) **field_declaration** `void CloneTree ( LPDIRECT3DDEVICEQ pd3dDevice, DxShadowTree* pTree );`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L201) **field_declaration** `void MakeStaticShadowUV ( const D3DXVECTOR3& vMin, const D3DXVECTOR3& vMax, const float fSize );`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L204) **field_declaration** `void CleanUp();`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L205) **field_declaration** `void CloneTree ( LPDIRECT3DDEVICEQ pd3dDevice, PDXSHADOWTREE& pDest, DxShadowTree* pSrc );`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L206) **field_declaration** `void MakeStaticShadowUV ( DxShadowTree* pTree, const D3DXVECTOR3& vMin, const D3DXVECTOR3& vMax, const float fSize );`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L209) **field_declaration** `void RenderChar ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, LPDIRECT3DTEXTUREQ pTex, const D3DXMATRIX& matDirect, const BOOL bDynamicLoad );`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L210) **field_declaration** `void RenderStatic ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, LPDIRECT3DTEXTUREQ pTex, const BOOL bDynamicLoad );`
- [L213–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L213-L214) **field_declaration** `void RenderChar ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, DxShadowTree* pTree, LPDIRECT3DTEXTUREQ pTex, const D3DXMATRIX& matDirect, const BOOL bDynamicLoad );`
- [L215–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L215-L216) **field_declaration** `void RenderStatic ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, DxShadowTree* pTree, LPDIRECT3DTEXTUREQ pTex, const BOOL bDynamicLoad );`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L219) **field_declaration** `void Save ( CSerialFile& SFile );`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L220) **field_declaration** `void Load ( CSerialFile& SFile );`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L221) **field_declaration** `void DynamicLoad ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, const CLIPVOLUME &sCV );`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L224) **field_declaration** `void Save ( CSerialFile& SFile, DxShadowTree* pTree );`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L225) **field_declaration** `void Load ( CSerialFile& SFile, PDXSHADOWTREE& pTree );`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L226) **field_declaration** `void DynamicLoad ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, const CLIPVOLUME &sCV, DxShadowTree* pTree );`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L229) **declaration** `DxShadowAABB();`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L230) **declaration** `~DxShadowAABB();`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L235) **declaration** `void MakeShadow ( PDXSHADOWTREE& pTree, D3DXVECTOR3* pVertex, DWORD dwFace );`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L236) **declaration** `void MakeMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxShadowTree* pTree );`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L237) **declaration** `void MakeOptimizeMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxShadowTree* pTree );`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L238) **declaration** `void MakeVBIB ( LPDIRECT3DDEVICEQ pd3dDevice, DxShadowTree* pTree );`
- [L241–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L241-L400) **class_specifier** `DxEffectShadow`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L246) **field_declaration** `const static DWORD TYPEID;`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L247) **field_declaration** `const static DWORD VERSION;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L248) **field_declaration** `const static DWORD FLAG;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L249) **field_declaration** `const static char NAME[];`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L252) **field_declaration** `static char m_szPath[MAX_PATH];`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L263) **field_declaration** `virtual void GetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer );`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L264) **field_declaration** `virtual void SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer );`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L274) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedColorSB;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L275) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pEffectColorSB;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L277) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedFilerSB;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L278) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pEffectFilerSB;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L280) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedAddSB;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L281) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pEffectAddSB;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L283) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedBlurSB;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L284) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pEffectBlurSB;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L287) **field_declaration** `DxShadowAABB m_sShadowAABB;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L296) **field_declaration** `SHADOW_PROPERTY m_Property;`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L301) **field_declaration** `DWORD m_dwFlag;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L302) **field_declaration** `D3DXVECTOR3 m_vViewMax;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L303) **field_declaration** `D3DXVECTOR3 m_vViewMin;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L304) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L305) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L306) **field_declaration** `DWORD m_dwTexSize;`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L307) **field_declaration** `float m_fShadowD;`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L308) **field_declaration** `float m_fShadowP;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L310) **field_declaration** `float m_fViewMoveX;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L311) **field_declaration** `float m_fViewMoveZ;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L313) **field_declaration** `char m_szFilter[MAX_PATH];`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L314) **field_declaration** `char m_szTexDayTime[MAX_PATH];`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L315) **field_declaration** `char m_szTexNight[MAX_PATH];`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L320) **field_declaration** `LPDIRECT3DTEXTUREQ m_pSSDayTex;`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L321) **field_declaration** `LPDIRECT3DTEXTUREQ m_pSSNightTex;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L322) **field_declaration** `LPDIRECT3DTEXTUREQ m_pFilterTex;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L324) **field_declaration** `float m_fDistance;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L325) **field_declaration** `DWORD m_dwVertices;`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L327) **field_declaration** `BOOL* m_pUse;`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L330) **field_declaration** `DxFrame* m_pThisFrame;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L331) **field_declaration** `D3DXMATRIX m_matWorld;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L334) **field_declaration** `LPDIRECT3DTEXTUREQ m_pATexture;`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L335) **field_declaration** `LPDIRECT3DSURFACEQ m_pASurface;`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L337) **field_declaration** `LPDIRECT3DTEXTUREQ m_pBTexture;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L338) **field_declaration** `LPDIRECT3DSURFACEQ m_pBSurface;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L340) **field_declaration** `LPDIRECT3DTEXTUREQ m_pSShadowTexture;`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L341) **field_declaration** `LPDIRECT3DSURFACEQ m_pSShadowSurface;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L344) **field_declaration** `static HRESULT CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L345) **field_declaration** `static HRESULT ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L348) **field_declaration** `HRESULT AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L351) **field_declaration** `HRESULT AdaptToDxFrame ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L352) **field_declaration** `virtual HRESULT AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L355) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L356) **field_declaration** `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L357) **field_declaration** `virtual HRESULT InvalidateDeviceObjects ();`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L358) **field_declaration** `virtual HRESULT DeleteDeviceObjects ();`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L361) **field_declaration** `HRESULT Render ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L364) **field_declaration** `HRESULT CreateShadow ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs, D3DXMATRIX matWorld, DxFrame *pframeCur );`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L367) **field_declaration** `HRESULT MakeStaticShadow ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szFile, DxSetLandMan *pSetLandMan, DWORD dwTexSize );`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L368) **field_declaration** `VOID ReSetTexUV ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh );`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L369) **field_declaration** `VOID ReSetTexUV ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DWORD dwTexSize );`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L371) **field_declaration** `void SetView_Max_Min ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame *pframeCur );`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L374) **field_declaration** `HRESULT ProjectionObjD ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame *pframeShadow, BOOL bTest, DxSetLandMan *pSetLandMan );`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L375) **field_declaration** `HRESULT ProjectionObjP ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame *pframeShadow, DxSetLandMan *pSetLandMan );`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L376) **field_declaration** `HRESULT ProjectionObj ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur, CLIPVOLUME *pCV, D3DXVECTOR3 *vDir );`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L377) **field_declaration** `HRESULT PickingObjD ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur, DxFrame *pframeShadow, CLIPVOLUME *pCV, D3DXVECTOR3 *vDir, DxSetLandMan *pSetLandMan );`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L378) **field_declaration** `HRESULT PickingObjP ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur, DxFrame *pframeShadow, CLIPVOLUME *pCV, DxSetLandMan *pSetLandMan );`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L379) **field_declaration** `HRESULT PickingObjP ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur, DxFrame *pframeShadow, CLIPVOLUME *pCV, D3DXVECTOR3 *vPos, float fRange, DxSetLandMan *pSetLandMan );`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L380) **field_declaration** `HRESULT RenderObjD ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur );`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L381) **field_declaration** `HRESULT RenderObjP ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur );`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L382) **field_declaration** `BOOL CheckViewPort ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur, float fDistance, DWORD dwTexSize );`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L383) **field_declaration** `HRESULT SetTexUV ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur );`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L384) **field_declaration** `HRESULT ResetLocalMeshs ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur, DWORD dwFVF );`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L385) **field_declaration** `VOID ImageBlur ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L386) **field_declaration** `VOID ImageBlur ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DSURFACEQ pSrcSurface, LPDIRECT3DTEXTUREQ pSrcTexture, LPDIRECT3DSURFACEQ pDestSurface );`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L387) **field_declaration** `VOID DeleteFaces ( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMESH pMesh, D3DXVECTOR3 vDelVert );`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L390) **declaration** `DxEffectShadow();`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L391) **declaration** `virtual ~DxEffectShadow();`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L394) **field_declaration** `virtual void SaveBuffer ( CSerialFile &SFile );`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L395) **field_declaration** `virtual void LoadBufferSet ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L396) **field_declaration** `virtual void LoadBuffer ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L399) **field_declaration** `virtual HRESULT CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice );`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L5) `#if !defined(AFX_DXEFFECTSHADOW_H__INCLUDED_)`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L6) `#define AFX_DXEFFECTSHADOW_H__INCLUDED_`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L8) `#if _MSC_VER > 1000`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L10) `#endif`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L21) `#define USESTATICSHADOW 0x001`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L22) `#define USEDIRECTSHADOW 0x002`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L23) `#define USEPOINTSHADOW 0x004`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L24) `#define USECHANGESHADOW 0x008`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L402) `#endif`

## Function list
- [L44–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L44-L49) `SHADOW_PROPERTY()` → [`SHADOW_PROPERTY`](../../../symbols/b7.md#sym-b7663cb2e24a91960d7ede108b52b6ed2ea2d029)
- [L66–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L66-L71) `SHADOW_PROPERTY_100()` → [`SHADOW_PROPERTY_100`](../../../symbols/0c.md#sym-0c01c62216fa406a3059554621b74b3025523827)
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L131) `DWORD GetFaceNUM()` → [`GetFaceNUM`](../../../symbols/8b.md#sym-8b3f026aae6f9dcb0f8931b06a82cfaca57a1df4)
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L132) `BOOL IsLoad()` → [`IsLoad`](../../../symbols/fc.md#sym-fcc8d9188306ed76160d431804f91e111c592ffa)
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L133) `BOOL IsOcMesh()` → [`IsOcMesh`](../../../symbols/3c.md#sym-3cf6a66b9b93b42365c6e62c2a6f68613516d2ce)
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L134) `BOOL IsCharVB()` → [`IsCharVB`](../../../symbols/23.md#sym-23e8e1e39bc3d278399fcb02f2214b7bbaa5f418)
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L135) `BOOL IsStaticVB()` → [`IsStaticVB`](../../../symbols/5d.md#sym-5d4026bf2d19290cc9d166615f5e913e06815dcd)
- [L157–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L157-L181) `DxShadowTree () : m_vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), m_vMin(FLT_MAX,FLT_MAX,FLT_MAX), m_pLeftChild(NULL), m_pRightChild(NULL), m_fDisX(0.f), m_fDisY(0.f), m_fDisZ(0.f), m_pOcMesh(NULL), m_pPosSRC(NULL), m_dwVertNUM(0L), m_dwFaceNUM(0L), m_dwFileCur(0), m_bLoad(FALSE), m_vViewMin(FLT_MAX,FLT_MAX,FLT_MAX), m_vViewMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), m_fMicroSize(0.f), m_pCharVB(NULL), m_pStaticVB(NULL), m_pStaticIB(NULL)` → [`DxShadowTree`](../../../symbols/f9.md#sym-f96ed564a472f20ea3cd7f0b83bd5f04fe3f6e49)
- [L183–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L183-L189) `~DxShadowTree ()` → [`~DxShadowTree`](../../../symbols/ec.md#sym-ec8bcc7662ba8c48b2f07f880baef1563a60248c)
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L255) `static void SetPath ( char* szPath )` → [`SetPath`](../../../symbols/d2.md#sym-d20669fa98c1461938f67711d64837d1b2f025d8)
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L256) `static char* GetPath ()` → [`GetPath`](../../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040)
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L259) `virtual DWORD GetTypeID ()` → [`GetTypeID`](../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L260) `virtual DWORD GetFlag ()` → [`GetFlag`](../../../symbols/f5.md#sym-f576cd270458ab637742f67325fc1ed7b9255fb2)
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L261) `virtual const char* GetName ()` → [`GetName`](../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L267–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L267-L270) `void SetProperty ( SHADOW_PROPERTY& Property )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L271) `SHADOW_PROPERTY& GetProperty ()` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)

### SHADOW_PROPERTY — [L44–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L44-L49)

`SHADOW_PROPERTY()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L46) **binary_expression** `sizeof(char)*MAX_PATH`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L46) **call_expression** `memset( m_szFilter, 0, sizeof(char)*MAX_PATH )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L46) **sizeof_expression** `sizeof(char)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L47) **binary_expression** `sizeof(char)*MAX_PATH`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L47) **call_expression** `memset( m_szTexDayTime, 0, sizeof(char)*MAX_PATH )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L47) **sizeof_expression** `sizeof(char)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L48) **binary_expression** `sizeof(char)*MAX_PATH`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L48) **call_expression** `memset( m_szTexNight, 0, sizeof(char)*MAX_PATH )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L48) **sizeof_expression** `sizeof(char)`

### SHADOW_PROPERTY_100 — [L66–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L66-L71)

`SHADOW_PROPERTY_100()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L68) **binary_expression** `sizeof(char)*MAX_PATH`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L68) **call_expression** `memset( m_szFilter, 0, sizeof(char)*MAX_PATH )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L68) **sizeof_expression** `sizeof(char)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L69) **binary_expression** `sizeof(char)*MAX_PATH`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L69) **call_expression** `memset( m_szTexDayTime, 0, sizeof(char)*MAX_PATH )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L69) **sizeof_expression** `sizeof(char)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L70) **binary_expression** `sizeof(char)*MAX_PATH`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L70) **call_expression** `memset( m_szTexNight, 0, sizeof(char)*MAX_PATH )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L70) **sizeof_expression** `sizeof(char)`

### GetFaceNUM — [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L131)

`DWORD GetFaceNUM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L131) **return_statement** `return m_dwFaceNUM;`

### IsLoad — [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L132)

`BOOL IsLoad()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L132) **return_statement** `return m_bLoad;`

### IsOcMesh — [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L133)

`BOOL IsOcMesh()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L133) **conditional_expression** `m_pOcMesh ? TRUE : FALSE`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L133) **return_statement** `return m_pOcMesh ? TRUE : FALSE;`

### IsCharVB — [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L134)

`BOOL IsCharVB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L134) **conditional_expression** `m_pCharVB ? TRUE : FALSE`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L134) **return_statement** `return m_pCharVB ? TRUE : FALSE;`

### IsStaticVB — [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L135)

`BOOL IsStaticVB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L135) **conditional_expression** `m_pStaticVB ? TRUE : FALSE`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L135) **return_statement** `return m_pStaticVB ? TRUE : FALSE;`

### DxShadowTree — [L157–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L157-L181)

`DxShadowTree () : m_vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), m_vMin(FLT_MAX,FLT_MAX,FLT_MAX), m_pLeftChild(NULL), m_pRightChild(NULL), m_fDisX(0.f), m_fDisY(0.f), m_fDisZ(0.f), m_pOcMesh(NULL), m_pPosSRC(NULL), m_dwVertNUM(0L), m_dwFaceNUM(0L), m_dwFileCur(0), m_bLoad(FALSE), m_vViewMin(FLT_MAX,FLT_MAX,FLT_MAX), m_vViewMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), m_fMicroSize(0.f), m_pCharVB(NULL), m_pStaticVB(NULL), m_pStaticIB(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L158) **unary_expression** `-FLT_MAX`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L174) **unary_expression** `-FLT_MAX`

### ~DxShadowTree — [L183–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L183-L189)

`~DxShadowTree ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L185) **call_expression** `CleanUp()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L187) **call_expression** `SAFE_DELETE(m_pLeftChild)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L188) **call_expression** `SAFE_DELETE(m_pRightChild)`

### SetPath — [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L255)

`static void SetPath ( char* szPath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L255) **call_expression** `StringCchCopy( m_szPath, MAX_PATH, szPath )`

### GetPath — [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L256)

`static char* GetPath ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L256) **return_statement** `return m_szPath;`

### GetTypeID — [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L259)

`virtual DWORD GetTypeID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L259) **return_statement** `return TYPEID;`

### GetFlag — [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L260)

`virtual DWORD GetFlag ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L260) **return_statement** `return FLAG;`

### GetName — [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L261)

`virtual const char* GetName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L261) **return_statement** `return NAME;`

### SetProperty — [L267–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L267-L270)

`void SetProperty ( SHADOW_PROPERTY& Property )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L269) **assignment_expression** `m_Property = Property`

### GetProperty — [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L271)

`SHADOW_PROPERTY& GetProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L271) **return_statement** `return m_Property;`

## Global, member initializer and inline expression evidence
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L5) **unary_expression** `!defined(AFX_DXEFFECTSHADOW_H__INCLUDED_)`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L8) **binary_expression** `_MSC_VER > 1000`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L80) **binary_expression** `D3DFVF_XYZ\|D3DFVF_TEX1`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L88) **binary_expression** `D3DFVF_XYZ\|D3DFVF_DIFFUSE`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L88) **binary_expression** `D3DFVF_XYZ\|D3DFVF_DIFFUSE\|D3DFVF_TEX1`

## Call-name cross-reference candidates
- [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L185)
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L187), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L188)
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L255)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L48), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L68), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L69), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L70)

## Lexical fallback (review macro or parser coverage)
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L105) `DxShadowTree *m_pLeftChild;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L106) `DxShadowTree *m_pRightChild;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L114) `D3DXVECTOR3* m_pPosSRC;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L139) `void CloneData ( LPDIRECT3DDEVICEQ pd3dDevice, DxShadowTree* pSrc );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L147) `void CreateVB ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3* pPos );`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L148) `void MakeStaticShadowUV ( const D3DXVECTOR3* pPos, const D3DXVECTOR3& vMin, const D3DXVECTOR3& vMax, const float fSize );`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L191) `typedef DxShadowTree* PDXSHADOWTREE;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L196) `DxShadowTree* m_pTree;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L199) `void Create ( LPDIRECT3DDEVICEQ pd3dDevice, VERTEX* pVert, WORD* pIndex, DWORD dwFace, D3DXMATRIX& matWorld );`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L200) `void CloneTree ( LPDIRECT3DDEVICEQ pd3dDevice, DxShadowTree* pTree );`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L205) `void CloneTree ( LPDIRECT3DDEVICEQ pd3dDevice, PDXSHADOWTREE& pDest, DxShadowTree* pSrc );`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L206) `void MakeStaticShadowUV ( DxShadowTree* pTree, const D3DXVECTOR3& vMin, const D3DXVECTOR3& vMax, const float fSize );`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L213) `void RenderChar ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, DxShadowTree* pTree,`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L215) `void RenderStatic ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, DxShadowTree* pTree,`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L224) `void Save ( CSerialFile& SFile, DxShadowTree* pTree );`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L226) `void DynamicLoad ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, const CLIPVOLUME &sCV, DxShadowTree* pTree );`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L235) `void MakeShadow ( PDXSHADOWTREE& pTree, D3DXVECTOR3* pVertex, DWORD dwFace );`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L236) `void MakeMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxShadowTree* pTree );`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L237) `void MakeOptimizeMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxShadowTree* pTree );`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L238) `void MakeVBIB ( LPDIRECT3DDEVICEQ pd3dDevice, DxShadowTree* pTree );`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L327) `BOOL* m_pUse;`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L330) `DxFrame* m_pThisFrame;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L348) `HRESULT AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L351) `HRESULT AdaptToDxFrame ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L352) `virtual HRESULT AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L361) `HRESULT Render ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L364) `HRESULT CreateShadow ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs, D3DXMATRIX matWorld, DxFrame *pframeCur );`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L367) `HRESULT MakeStaticShadow ( LPDIRECT3DDEVICEQ pd3dDevice, const char* szFile, DxSetLandMan *pSetLandMan, DWORD dwTexSize );`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L368) `VOID ReSetTexUV ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh );`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L369) `VOID ReSetTexUV ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DWORD dwTexSize );`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L371) `void SetView_Max_Min ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame *pframeCur );`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L374) `HRESULT ProjectionObjD ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame *pframeShadow, BOOL bTest, DxSetLandMan *pSetLandMan );`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L375) `HRESULT ProjectionObjP ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame *pframeShadow, DxSetLandMan *pSetLandMan );`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L376) `HRESULT ProjectionObj ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur, CLIPVOLUME *pCV, D3DXVECTOR3 *vDir );`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L377) `HRESULT PickingObjD ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur, DxFrame *pframeShadow, CLIPVOLUME *pCV, D3DXVECTOR3 *vDir, DxSetLandMan *pSetLandMan );`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L378) `HRESULT PickingObjP ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur, DxFrame *pframeShadow, CLIPVOLUME *pCV, DxSetLandMan *pSetLandMan );`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L379) `HRESULT PickingObjP ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur, DxFrame *pframeShadow, CLIPVOLUME *pCV, D3DXVECTOR3 *vPos, float fRange, DxSetLandMan *pSetLandMan );`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L380) `HRESULT RenderObjD ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur );`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L381) `HRESULT RenderObjP ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur );`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L382) `BOOL CheckViewPort ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur, float fDistance, DWORD dwTexSize );`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L383) `HRESULT SetTexUV ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur );`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L384) `HRESULT ResetLocalMeshs ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pframeCur, DWORD dwFVF );`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h#L399) `virtual HRESULT CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice );`
