# RanSource/Lib_Engine/DxCommon/DxEnvironment.h

Source: [RanSource/Lib_Engine/DxCommon/DxEnvironment.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h)

- Encoding: `cp949`; lines: 273
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L1) `DxViewPort.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L3) `DxLightMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxLightMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxLightMan.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L4) `./TextureManager.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/TextureManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/TextureManager.h)

## Types, fields, declarations, enumerators and macros
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L6) **class_specifier** `DxFrameMesh`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L7) **class_specifier** `DxLandMan`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L8) **class_specifier** `DxOctree`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L9) **class_specifier** `DxSkinChar`
- [L11–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L11-L273) **class_specifier** `DxEnvironment`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L14) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedBasePosTexSB;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L15) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawBasePosTexSB;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L17) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedWaveSB;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L18) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawWaveSB;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L20) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedDualSB;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L21) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawDualSB;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L23) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedWaveTexSB;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L24) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawWaveTexSB;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L26) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedNightViewSB;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L27) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawNightViewSB;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L30) **field_declaration** `D3DXMATRIX m_matReflectView;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L31) **field_declaration** `D3DXMATRIX m_matReflectProj;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L32) **field_declaration** `D3DXMATRIX m_matReflection;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L33) **field_declaration** `D3DXMATRIX m_matRefraction;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L35) **field_declaration** `D3DXVECTOR3 m_vCenter;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L36) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L37) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L38) **field_declaration** `BOOL m_bFar;`
- [L41–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L41-L45) **enum_specifier** `EM_USEREFLECT`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L43) **enumerator** `EMUR_PREV = 0`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L44) **enumerator** `EMUR_RECENT = 1`
- [L47–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L47-L52) **enum_specifier** `EM_HEIGHT_STATS`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L49) **enumerator** `EMHS_NODATA = 0`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L50) **enumerator** `EMHS_INIT = 1`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L51) **enumerator** `EMHS_END = 2`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L54) **field_declaration** `BOOL m_bHeightSAME;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L55) **field_declaration** `EM_HEIGHT_STATS m_emHeightStats;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L58) **field_declaration** `BOOL m_bUseTexture;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L59) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L62) **field_declaration** `LPDIRECT3DTEXTUREQ m_pSunSpecularTex;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L65) **field_declaration** `BOOL m_bRefractPlay;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L66) **field_declaration** `BOOL m_bReflectPlay;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L67) **field_declaration** `BOOL m_bReflectPlayEX;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L69) **field_declaration** `BOOL m_bFullTwistPlay;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L75) **field_declaration** `DWORD m_dwTexDetail;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L76) **field_declaration** `D3DXMATRIX m_matView;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L77) **field_declaration** `D3DXMATRIX m_matProj;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L78) **field_declaration** `D3DXVECTOR3 m_vViewMax;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L79) **field_declaration** `D3DXVECTOR3 m_vViewMin;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L81) **field_declaration** `D3DXMATRIX m_matLastVP;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L84) **field_declaration** `float m_fTime;`
- [L87–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L87-L102) **struct_specifier** `VERTEX`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L89) **field_declaration** `D3DXVECTOR3 vPos;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L90) **field_declaration** `D3DCOLOR cDiffuse;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L91) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L92) **field_declaration** `D3DXVECTOR2 vTex2;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L93) **field_declaration** `static const DWORD FVF;`
- [L104–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L104-L117) **struct_specifier** `POS_DIFF_TEX1`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L106) **field_declaration** `D3DXVECTOR3 vPos;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L107) **field_declaration** `D3DCOLOR cDiffuse;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L108) **field_declaration** `D3DXVECTOR2 vTex;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L109) **field_declaration** `static const DWORD FVF;`
- [L119–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L119-L130) **struct_specifier** `VERTEX_POS_TEX1`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L121) **field_declaration** `D3DXVECTOR3 vPos;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L122) **field_declaration** `D3DXVECTOR2 vTex;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L123) **field_declaration** `static const DWORD FVF;`
- [L132–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L132-L137) **struct_specifier** `D3DWAVETEX`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L134) **field_declaration** `D3DXVECTOR4 vPos;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L135) **field_declaration** `D3DXVECTOR2 vTex;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L136) **field_declaration** `static const DWORD FVF;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L140) **field_declaration** `static LPDIRECT3DVERTEXBUFFERQ m_pWaveTexVB;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L141) **field_declaration** `static LPDIRECT3DINDEXBUFFERQ m_pWaveTexIB;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L143) **field_declaration** `static LPDIRECT3DVERTEXBUFFERQ m_pTwistVB;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L144) **field_declaration** `static LPDIRECT3DINDEXBUFFERQ m_pTwistIB;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L146) **enumerator** `TWIST_FACES = 28`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L146) **enumerator** `TWIST_VERTEX = 21`
- [L148–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L148-L210) **class_specifier** `DxWave`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L151) **enumerator** `REFRACT_FACES = 6`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L151) **enumerator** `REFRACT_VERTEX = 8`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L153) **field_declaration** `static POS_DIFF_TEX1 aRefract[REFRACT_VERTEX];`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L154) **field_declaration** `static VERTEX_POS_TEX1 aTwist[TWIST_VERTEX];`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L157) **field_declaration** `BOOL bBiil;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L158) **field_declaration** `DWORD dwType;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L159) **field_declaration** `D3DXVECTOR3 vPos;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L160) **field_declaration** `D3DXMATRIX matWorld;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L161) **field_declaration** `DWORD dwVertics;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L162) **field_declaration** `DWORD dwFaces;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L163) **field_declaration** `float fSize;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L164) **field_declaration** `float fAlpha;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L165) **field_declaration** `float fBumpMat;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L166) **field_declaration** `float fLifeTime;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L167) **field_declaration** `float fSpeed;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L169) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ pVBuffer;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L170) **field_declaration** `LPDIRECT3DINDEXBUFFERQ pIBuffer;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L172) **field_declaration** `LPDIRECT3DTEXTUREQ pTexture;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L174) **field_declaration** `DxWave* pNext;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L199) **field_declaration** `HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L200) **field_declaration** `HRESULT InvalidateDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L202) **field_declaration** `HRESULT RenderVB ( LPDIRECT3DDEVICEQ pd3dDevice, float fTime, D3DXVECTOR3 vViewMax, D3DXVECTOR3 vViewMin, LPDIRECT3DTEXTUREQ pBumpTex, LPDIRECT3DTEXTUREQ pUserTex );`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L203) **field_declaration** `HRESULT RenderBlur ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pTwistTex );`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L204) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, float fTime, LPDIRECT3DTEXTUREQ pUserTex, LPDIRECT3DSURFACEQ pTwistSurface, LPDIRECT3DTEXTUREQ pTwistTex );`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L205) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L206) **field_declaration** `void DxTextureTwist ( LPDIRECT3DDEVICEQ pd3dDevice, float fTime, LPDIRECT3DTEXTUREQ pUserTex, LPDIRECT3DSURFACEQ pTwistSurface );`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L208) **field_declaration** `void DxInitTwistBillboard ();`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L209) **field_declaration** `void DxInitTwistGround ();`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L213) **field_declaration** `DxWave* m_pWaveList;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L216) **field_declaration** `void SetWave ( LPDIRECT3DDEVICEQ pd3dDevice, BOOL bBiil, DWORD dwType, D3DXVECTOR3& vPos, float fSize, float fAlpha, float fBumpMat, float fLifeTime, float fSpeed );`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L217) **field_declaration** `void SetWave ( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwType, LPDIRECT3DTEXTUREQ pTex );`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L218) **field_declaration** `void SetWave ( LPDIRECT3DDEVICEQ pd3dDevice, VERTEX* pData, DWORD dwFaces, float fAlpha );`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L219) **field_declaration** `void SetWaveWater ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX &matWorld, LPDIRECT3DVERTEXBUFFERQ pVB, LPDIRECT3DINDEXBUFFERQ pIB, DWORD dwVertics, DWORD dwFaces, float fAlpha );`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L220) **field_declaration** `void SetWaveBlur ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DVERTEXBUFFERQ pVB, DWORD dwVertics, DWORD dwFaces );`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L221) **field_declaration** `HRESULT RenderWave ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pBumpTex );`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L223) **field_declaration** `void DxUpdateWaveTex ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pUserTex, LPDIRECT3DSURFACEQ pTwistSurface );`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L236) **field_declaration** `void UserToRefraction ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L237) **field_declaration** `HRESULT SetReflection ( D3DXVECTOR3 vCenter, BOOL bHeight=FALSE, BOOL bFar=FALSE, D3DXVECTOR3 vMax = D3DXVECTOR3(0.f,0.f,0.f), D3DXVECTOR3 vMin = D3DXVECTOR3(0.f,0.f,0.f) );`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L240) **field_declaration** `void NightViewRender ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L243) **field_declaration** `HRESULT RenderReflection ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L244) **field_declaration** `HRESULT RenderReflectionEX ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L247) **field_declaration** `HRESULT RenderRefelctChar ( DxSkinChar *pSkinObj, D3DXMATRIX &matRot, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L250) **field_declaration** `HRESULT InitDeviceObjects ( LPDIRECT3DQ pD3D, LPDIRECT3DDEVICEQ pd3dDevice, D3DSURFACE_DESC &d3dsdBackBuffer );`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L251) **field_declaration** `HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L252) **field_declaration** `HRESULT InvalidateDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L253) **field_declaration** `HRESULT DeleteDeviceObjects();`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L255) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L256) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L266) **declaration** `DxEnvironment();`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L269) **declaration** `virtual ~DxEnvironment();`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L272) **field_declaration** `static DxEnvironment& GetInstance();`

## Function list
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L72) `void SetRefractPlayON()` → [`SetRefractPlayON`](../../../symbols/c5.md#sym-c51236ac9ebf5b0c35b5e90ad66d99deef0f82fa)
- [L95–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L95-L101) `VERTEX () : vPos(0.f,0.f,0.f), cDiffuse(0xffffffff), vTex1(0.f,0.f), vTex2(0.f,0.f)` → [`VERTEX`](../../../symbols/a6.md#sym-a606839fd719ec58ed269e1a60c9416ea33a371d)
- [L111–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L111-L116) `POS_DIFF_TEX1 () : vPos(0.f,0.f,0.f), cDiffuse(0xffffffff), vTex(0.f,0.f)` → [`POS_DIFF_TEX1`](../../../symbols/b0.md#sym-b01362162adcdda8743923c944f084eaaedd13e9)
- [L125–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L125-L129) `VERTEX_POS_TEX1 () : vPos(0.f,0.f,0.f), vTex(0.f,0.f)` → [`VERTEX_POS_TEX1`](../../../symbols/dc.md#sym-dcc70f05b94e48baa1da1adfe933a8a7793ebacd)
- [L176–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L176-L192) `DxWave () : bBiil(TRUE), dwType(0), vPos(0.f,0.f,0.f), dwVertics(0), dwFaces(0), fSize(0), fAlpha(0), fBumpMat(3.f), fLifeTime(1.f), pVBuffer(NULL), pIBuffer(NULL), pTexture(NULL), pNext(NULL)` → [`DxWave`](../../../symbols/19.md#sym-19b3ac3ebf1456ad34369193596c158d59f3096c)
- [L194–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L194-L197) `~DxWave ()` → [`~DxWave`](../../../symbols/25.md#sym-2572536d2dd063f56f645838104954fe6731a9f5)
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L226) `D3DXVECTOR3 GetViewMax ()` → [`GetViewMax`](../../../symbols/da.md#sym-da9f32d5cf0bbbb5631d46dad10d76c2699834fb)
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L227) `D3DXVECTOR3 GetViewMin ()` → [`GetViewMin`](../../../symbols/ad.md#sym-ad2e663382536b76d725c4ab5b27b10c374453d7)
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L228) `D3DXVECTOR3 GetCenter ()` → [`GetCenter`](../../../symbols/1e.md#sym-1e24ff60fc2a546eefd85f9a842394e28f14f505)
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L229) `BOOL IsRecentReflect ()` → [`IsRecentReflect`](../../../symbols/62.md#sym-62e21ef05e496fdae90790aec63d9ff188c00f10)
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L232) `D3DXMATRIX GetMatrix_ReflectView ()` → [`GetMatrix_ReflectView`](../../../symbols/b7.md#sym-b75e16c3d0f928c4fc43188258561b2663459013)
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L233) `D3DXMATRIX GetMatrix_Reflection ()` → [`GetMatrix_Reflection`](../../../symbols/17.md#sym-175229f6b057ca328aef2fdd017a9e7a3fd003da)
- [L259–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L259-L263) `void ChangeMapInitData()` → [`ChangeMapInitData`](../../../symbols/4d.md#sym-4d1363d2d6de0502af7e354d8befe58e76c842e4)

### SetRefractPlayON — [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L72)

`void SetRefractPlayON()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L72) **assignment_expression** `m_bRefractPlay = TRUE`

### VERTEX — [L95–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L95-L101)

`VERTEX () : vPos(0.f,0.f,0.f), cDiffuse(0xffffffff), vTex1(0.f,0.f), vTex2(0.f,0.f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### POS_DIFF_TEX1 — [L111–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L111-L116)

`POS_DIFF_TEX1 () : vPos(0.f,0.f,0.f), cDiffuse(0xffffffff), vTex(0.f,0.f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### VERTEX_POS_TEX1 — [L125–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L125-L129)

`VERTEX_POS_TEX1 () : vPos(0.f,0.f,0.f), vTex(0.f,0.f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxWave — [L176–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L176-L192)

`DxWave () : bBiil(TRUE), dwType(0), vPos(0.f,0.f,0.f), dwVertics(0), dwFaces(0), fSize(0), fAlpha(0), fBumpMat(3.f), fLifeTime(1.f), pVBuffer(NULL), pIBuffer(NULL), pTexture(NULL), pNext(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L191) **call_expression** `D3DXMatrixIdentity ( &matWorld )`

### ~DxWave — [L194–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L194-L197)

`~DxWave ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L196) **call_expression** `SAFE_DELETE ( pNext )`

### GetViewMax — [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L226)

`D3DXVECTOR3 GetViewMax ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L226) **return_statement** `return m_vViewMax;`

### GetViewMin — [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L227)

`D3DXVECTOR3 GetViewMin ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L227) **return_statement** `return m_vViewMin;`

### GetCenter — [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L228)

`D3DXVECTOR3 GetCenter ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L228) **return_statement** `return m_vCenter;`

### IsRecentReflect — [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L229)

`BOOL IsRecentReflect ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L229) **return_statement** `return m_bHeightSAME;`

### GetMatrix_ReflectView — [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L232)

`D3DXMATRIX GetMatrix_ReflectView ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L232) **return_statement** `return m_matReflectView;`

### GetMatrix_Reflection — [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L233)

`D3DXMATRIX GetMatrix_Reflection ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L233) **return_statement** `return m_matReflection;`

### ChangeMapInitData — [L259–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L259-L263)

`void ChangeMapInitData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L261) **assignment_expression** `m_bHeightSAME = TRUE`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L262) **assignment_expression** `m_emHeightStats = EMHS_NODATA`

## Global, member initializer and inline expression evidence
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L237) **call_expression** `D3DXVECTOR3(0.f,0.f,0.f)`

## Call-name cross-reference candidates
- [`D3DXMatrixIdentity`](../../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L191)
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L237)
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L196)

## Lexical fallback (review macro or parser coverage)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L43) `EMUR_PREV = 0,`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L44) `EMUR_RECENT = 1,`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L49) `EMHS_NODATA = 0,`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L50) `EMHS_INIT = 1,`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L51) `EMHS_END = 2,`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L146) `enum { TWIST_VERTEX = 21, TWIST_FACES = 28 };`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L151) `enum { REFRACT_VERTEX = 8, REFRACT_FACES = 6 };`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L174) `DxWave* pNext;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L213) `DxWave* m_pWaveList;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L218) `void SetWave ( LPDIRECT3DDEVICEQ pd3dDevice, VERTEX* pData, DWORD dwFaces, float fAlpha );`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L243) `HRESULT RenderReflection ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L244) `HRESULT RenderReflectionEX ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L247) `HRESULT RenderRefelctChar ( DxSkinChar *pSkinObj, D3DXMATRIX &matRot, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h#L256) `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
