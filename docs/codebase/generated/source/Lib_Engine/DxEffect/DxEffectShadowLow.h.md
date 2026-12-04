# RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h

Source: [RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h)

- Encoding: `cp949`; lines: 316
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L11) `./DxEffectFrame.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectFrame.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectFrame.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L6-L7) **preproc_def** `#define AFX_DxEffectShadowLow_H__INCLUDED_`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L14) **struct_specifier** `DxFrame`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L15) **struct_specifier** `DxMeshes`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L16) **class_specifier** `DxFrameMesh`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L17) **class_specifier** `DxSetLandMan`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L19-L20) **preproc_def** `#define USESTATICSHADOW 0x001`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L20-L21) **preproc_def** `#define USEDIRECTSHADOW 0x002`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L21-L22) **preproc_def** `#define USEPOINTSHADOW 0x004`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L22-L23) **preproc_def** `#define USECHANGESHADOW 0x008`
- [L24–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L24-L29) **struct_specifier** `SHADOW_PROPERTY_L_100`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L26) **field_declaration** `bool m_bShadow;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L27) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L28) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L31–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L31-L52) **struct_specifier** `SHADOW_PROPERTY_L_101_102`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L33) **field_declaration** `BOOL m_bShadow;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L34) **field_declaration** `BOOL m_bDirect;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L35) **field_declaration** `BOOL m_bPoint;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L36) **field_declaration** `D3DXVECTOR3 m_vViewMax;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L37) **field_declaration** `D3DXVECTOR3 m_vViewMin;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L38) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L39) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L40) **field_declaration** `char m_szFilter[MAX_PATH];`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L41) **field_declaration** `char m_szTexDayTime[MAX_PATH];`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L42) **field_declaration** `char m_szTexNight[MAX_PATH];`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L43) **field_declaration** `char m_szTexNow[MAX_PATH];`
- [L54–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L54-L78) **struct_specifier** `SHADOW_PROPERTY_L_103_104`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L56) **field_declaration** `BOOL m_bShadow;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L57) **field_declaration** `BOOL m_bDirect;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L58) **field_declaration** `BOOL m_bPoint;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L59) **field_declaration** `D3DXVECTOR3 m_vViewMax;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L60) **field_declaration** `D3DXVECTOR3 m_vViewMin;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L61) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L62) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L63) **field_declaration** `DWORD m_dwTexSize;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L64) **field_declaration** `float m_fShadowD;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L65) **field_declaration** `float m_fShadowP;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L66) **field_declaration** `char m_szFilter[MAX_PATH];`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L67) **field_declaration** `char m_szTexDayTime[MAX_PATH];`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L68) **field_declaration** `char m_szTexNight[MAX_PATH];`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L69) **field_declaration** `char m_szTexNow[MAX_PATH];`
- [L80–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L80-L100) **struct_specifier** `SHADOW_PROPERTY_L`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L82) **field_declaration** `DWORD m_dwFlag;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L83) **field_declaration** `D3DXVECTOR3 m_vViewMax;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L84) **field_declaration** `D3DXVECTOR3 m_vViewMin;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L85) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L86) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L87) **field_declaration** `DWORD m_dwTexSize;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L88) **field_declaration** `float m_fShadowD;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L89) **field_declaration** `float m_fShadowP;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L90) **field_declaration** `char m_szFilter[MAX_PATH];`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L91) **field_declaration** `char m_szTexDayTime[MAX_PATH];`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L92) **field_declaration** `char m_szTexNight[MAX_PATH];`
- [L103–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L103-L314) **class_specifier** `DxEffectShadowLow`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L108) **field_declaration** `const static DWORD TYPEID;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L109) **field_declaration** `const static DWORD VERSION;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L110) **field_declaration** `const static DWORD FLAG;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L111) **field_declaration** `const static char NAME[];`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L114) **field_declaration** `static char m_szPath[MAX_PATH];`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L125) **field_declaration** `virtual void GetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer );`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L126) **field_declaration** `virtual void SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer );`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L136) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedTex1SSB;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L137) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawTex1SSB;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L139) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedTex1CSB;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L140) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawTex1CSB;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L142) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedTex1ColorSB;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L143) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawTex1ColorSB;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L145) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedTex2SB;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L146) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawTex2SB;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L148) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedTex2ColorSB;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L149) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawTex2ColorSB;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L159) **field_declaration** `SHADOW_PROPERTY_L m_Property;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L164) **field_declaration** `DWORD m_dwFlag;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L165) **field_declaration** `D3DXVECTOR3 m_vViewMax;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L166) **field_declaration** `D3DXVECTOR3 m_vViewMin;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L167) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L168) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L169) **field_declaration** `DWORD m_dwTexSize;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L170) **field_declaration** `float m_fShadowD;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L171) **field_declaration** `float m_fShadowP;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L172) **field_declaration** `char m_szFilter[MAX_PATH];`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L173) **field_declaration** `char m_szTexDayTime[MAX_PATH];`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L174) **field_declaration** `char m_szTexNight[MAX_PATH];`
- [L180–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L180-L186) **struct_specifier** `VERTEX`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L182) **field_declaration** `D3DXVECTOR3 vPos;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L183) **field_declaration** `D3DXVECTOR3 vNor;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L184) **field_declaration** `D3DXVECTOR2 vTex;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L185) **field_declaration** `static const DWORD FVF;`
- [L188–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L188-L193) **struct_specifier** `SHADOW_TEX1`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L190) **field_declaration** `D3DXVECTOR3 vPos;`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L191) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L192) **field_declaration** `static const DWORD FVF;`
- [L195–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L195-L201) **struct_specifier** `SHADOW_TEX1_COLOR`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L197) **field_declaration** `D3DXVECTOR3 vPos;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L198) **field_declaration** `D3DCOLOR vColor;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L199) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L200) **field_declaration** `static const DWORD FVF;`
- [L203–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L203-L209) **struct_specifier** `SHADOW_TEX2`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L205) **field_declaration** `D3DXVECTOR3 vPos;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L206) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L207) **field_declaration** `D3DXVECTOR2 vTex2;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L208) **field_declaration** `static const DWORD FVF;`
- [L211–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L211-L218) **struct_specifier** `SHADOW_TEX2_COLOR`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L213) **field_declaration** `D3DXVECTOR3 vPos;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L214) **field_declaration** `D3DCOLOR vColor;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L215) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L216) **field_declaration** `D3DXVECTOR2 vTex2;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L217) **field_declaration** `static const DWORD FVF;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L220) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ m_pShadowVB;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L221) **field_declaration** `D3DXVECTOR2* m_pShadowTex;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L223) **field_declaration** `LPDIRECT3DTEXTUREQ m_pSSDayTex;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L224) **field_declaration** `LPDIRECT3DTEXTUREQ m_pSSNightTex;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L225) **field_declaration** `LPDIRECT3DTEXTUREQ m_pFilterTex;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L227) **field_declaration** `float m_fDistance;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L228) **field_declaration** `DWORD m_dwVertices;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L230) **field_declaration** `BOOL* m_pUse;`
- [L233–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L233-L241) **enum_specifier** `VBSET`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L235) **enumerator** `EM_VBSET_NONE = 1`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L236) **enumerator** `EM_VBSET_1TEX_S = 2`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L237) **enumerator** `EM_VBSET_1TEX_C = 3`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L238) **enumerator** `EM_VBSET_1TEX_COLOR = 4`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L239) **enumerator** `EM_VBSET_2TEX = 5`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L240) **enumerator** `EM_VBSET_2TEX_COLOR = 6`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L243) **field_declaration** `VBSET m_emVBSET;`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L246) **field_declaration** `DxFrame* m_pThisFrame;`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L247) **field_declaration** `D3DXMATRIX m_matWorld;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L250) **field_declaration** `LPDIRECT3DTEXTUREQ m_pATexture;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L251) **field_declaration** `LPDIRECT3DSURFACEQ m_pASurface;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L253) **field_declaration** `LPDIRECT3DTEXTUREQ m_pBTexture;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L254) **field_declaration** `LPDIRECT3DSURFACEQ m_pBSurface;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L256) **field_declaration** `LPDIRECT3DTEXTUREQ m_pSShadowTexture;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L257) **field_declaration** `LPDIRECT3DSURFACEQ m_pSShadowSurface;`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L260) **field_declaration** `static HRESULT CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L261) **field_declaration** `static HRESULT ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L264) **field_declaration** `HRESULT AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L267) **field_declaration** `HRESULT AdaptToDxFrame ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L270) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L271) **field_declaration** `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L272) **field_declaration** `virtual HRESULT InvalidateDeviceObjects ();`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L273) **field_declaration** `virtual HRESULT DeleteDeviceObjects ();`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L276) **field_declaration** `HRESULT Render ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L279–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L279-L280) **field_declaration** `HRESULT RenderTnL ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwFVF, LPDIRECT3DSTATEBLOCK9 pSavedSB, LPDIRECT3DSTATEBLOCK9 pEffectSB );`
- [L282–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L282-L283) **field_declaration** `HRESULT RenderObjTex ( DxFrame* pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSSTexture, DWORD dwFVF, LPDIRECT3DSTATEBLOCK9 pSavedSB, LPDIRECT3DSTATEBLOCK9 pEffectSB );`
- [L285–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L285-L286) **field_declaration** `HRESULT RenderShadow ( DxFrame* pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSSTexture, DWORD dwFVF, LPDIRECT3DSTATEBLOCK9 pSavedSB, LPDIRECT3DSTATEBLOCK9 pEffectSB );`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L289) **field_declaration** `HRESULT SetShadowUV ( D3DXMATRIX matDirect, VBSET emVBSET );`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L291) **field_declaration** `void SetStaticShadowUV ( D3DXVECTOR3 &vMin, D3DXVECTOR3 &vMax, DWORD dwTexSize );`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L294) **field_declaration** `HRESULT CreateShadow ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs, D3DXMATRIX matWorld );`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L295) **field_declaration** `int CheckVBSET ();`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L296) **field_declaration** `void CreateVB ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes* pmsMeshs, VBSET emVBSET );`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L299) **field_declaration** `HRESULT MakeStaticShadow ( LPDIRECT3DDEVICEQ pd3dDevice, char* szFile, DxSetLandMan *pSetLandMan, DWORD dwTexSize );`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L301) **field_declaration** `VOID ReSetTexUV ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DWORD dwTexSize );`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L304) **declaration** `DxEffectShadowLow();`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L305) **declaration** `virtual ~DxEffectShadowLow();`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L308) **field_declaration** `virtual void SaveBuffer ( CSerialFile &SFile );`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L309) **field_declaration** `virtual void LoadBufferSet ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L310) **field_declaration** `virtual void LoadBuffer ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L313) **field_declaration** `virtual HRESULT CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice );`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L5) `#if !defined(AFX_DxEffectShadowLow_H__INCLUDED_)`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L6) `#define AFX_DxEffectShadowLow_H__INCLUDED_`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L8) `#if _MSC_VER > 1000`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L10) `#endif`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L19) `#define USESTATICSHADOW 0x001`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L20) `#define USEDIRECTSHADOW 0x002`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L21) `#define USEPOINTSHADOW 0x004`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L22) `#define USECHANGESHADOW 0x008`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L316) `#endif`

## Function list
- [L45–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L45-L51) `SHADOW_PROPERTY_L_101_102()` → [`SHADOW_PROPERTY_L_101_102`](../../../symbols/4f.md#sym-4f0ce83cf1079eb0d1618916cccbb5c04503dd55)
- [L71–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L71-L77) `SHADOW_PROPERTY_L_103_104()` → [`SHADOW_PROPERTY_L_103_104`](../../../symbols/7e.md#sym-7e4d2f40241a65e4e326b6a95a13a15dd3483102)
- [L94–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L94-L99) `SHADOW_PROPERTY_L()` → [`SHADOW_PROPERTY_L`](../../../symbols/b7.md#sym-b79cad97e7b450ac22f5f7434909eb1fead664ac)
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L117) `static void SetPath ( char* szPath )` → [`SetPath`](../../../symbols/d2.md#sym-d20669fa98c1461938f67711d64837d1b2f025d8)
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L118) `static char* GetPath ()` → [`GetPath`](../../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040)
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L121) `virtual DWORD GetTypeID ()` → [`GetTypeID`](../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L122) `virtual DWORD GetFlag ()` → [`GetFlag`](../../../symbols/f5.md#sym-f576cd270458ab637742f67325fc1ed7b9255fb2)
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L123) `virtual const char* GetName ()` → [`GetName`](../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L129–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L129-L132) `void SetProperty ( SHADOW_PROPERTY_L& Property )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L133) `SHADOW_PROPERTY_L& GetProperty ()` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)

### SHADOW_PROPERTY_L_101_102 — [L45–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L45-L51)

`SHADOW_PROPERTY_L_101_102()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L47) **binary_expression** `sizeof(char)*MAX_PATH`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L47) **call_expression** `memset( m_szFilter, 0, sizeof(char)*MAX_PATH )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L47) **sizeof_expression** `sizeof(char)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L48) **binary_expression** `sizeof(char)*MAX_PATH`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L48) **call_expression** `memset( m_szTexDayTime, 0, sizeof(char)*MAX_PATH )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L48) **sizeof_expression** `sizeof(char)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L49) **binary_expression** `sizeof(char)*MAX_PATH`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L49) **call_expression** `memset( m_szTexNight, 0, sizeof(char)*MAX_PATH )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L49) **sizeof_expression** `sizeof(char)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L50) **binary_expression** `sizeof(char)*MAX_PATH`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L50) **call_expression** `memset( m_szTexNow, 0, sizeof(char)*MAX_PATH )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L50) **sizeof_expression** `sizeof(char)`

### SHADOW_PROPERTY_L_103_104 — [L71–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L71-L77)

`SHADOW_PROPERTY_L_103_104()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L73) **binary_expression** `sizeof(char)*MAX_PATH`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L73) **call_expression** `memset( m_szFilter, 0, sizeof(char)*MAX_PATH )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L73) **sizeof_expression** `sizeof(char)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L74) **binary_expression** `sizeof(char)*MAX_PATH`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L74) **call_expression** `memset( m_szTexDayTime, 0, sizeof(char)*MAX_PATH )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L74) **sizeof_expression** `sizeof(char)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L75) **binary_expression** `sizeof(char)*MAX_PATH`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L75) **call_expression** `memset( m_szTexNight, 0, sizeof(char)*MAX_PATH )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L75) **sizeof_expression** `sizeof(char)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L76) **binary_expression** `sizeof(char)*MAX_PATH`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L76) **call_expression** `memset( m_szTexNow, 0, sizeof(char)*MAX_PATH )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L76) **sizeof_expression** `sizeof(char)`

### SHADOW_PROPERTY_L — [L94–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L94-L99)

`SHADOW_PROPERTY_L()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L96) **binary_expression** `sizeof(char)*MAX_PATH`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L96) **call_expression** `memset( m_szFilter, 0, sizeof(char)*MAX_PATH )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L96) **sizeof_expression** `sizeof(char)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L97) **binary_expression** `sizeof(char)*MAX_PATH`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L97) **call_expression** `memset( m_szTexDayTime, 0, sizeof(char)*MAX_PATH )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L97) **sizeof_expression** `sizeof(char)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L98) **binary_expression** `sizeof(char)*MAX_PATH`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L98) **call_expression** `memset( m_szTexNight, 0, sizeof(char)*MAX_PATH )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L98) **sizeof_expression** `sizeof(char)`

### SetPath — [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L117)

`static void SetPath ( char* szPath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L117) **call_expression** `StringCchCopy( m_szPath, MAX_PATH, szPath )`

### GetPath — [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L118)

`static char* GetPath ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L118) **return_statement** `return m_szPath;`

### GetTypeID — [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L121)

`virtual DWORD GetTypeID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L121) **return_statement** `return TYPEID;`

### GetFlag — [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L122)

`virtual DWORD GetFlag ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L122) **return_statement** `return FLAG;`

### GetName — [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L123)

`virtual const char* GetName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L123) **return_statement** `return NAME;`

### SetProperty — [L129–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L129-L132)

`void SetProperty ( SHADOW_PROPERTY_L& Property )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L131) **assignment_expression** `m_Property = Property`

### GetProperty — [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L133)

`SHADOW_PROPERTY_L& GetProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L133) **return_statement** `return m_Property;`

## Global, member initializer and inline expression evidence
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L5) **unary_expression** `!defined(AFX_DxEffectShadowLow_H__INCLUDED_)`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L8) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L117)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L49), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L50), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L73), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L74), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L75), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L76), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L96), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L97), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L98)

## Lexical fallback (review macro or parser coverage)
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L221) `D3DXVECTOR2* m_pShadowTex;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L230) `BOOL* m_pUse;`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L235) `EM_VBSET_NONE = 1,`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L236) `EM_VBSET_1TEX_S = 2,`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L237) `EM_VBSET_1TEX_C = 3,`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L238) `EM_VBSET_1TEX_COLOR = 4,`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L239) `EM_VBSET_2TEX = 5,`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L240) `EM_VBSET_2TEX_COLOR = 6,`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L246) `DxFrame* m_pThisFrame;`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L264) `HRESULT AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L267) `HRESULT AdaptToDxFrame ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L276) `HRESULT Render ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L279) `HRESULT RenderTnL ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwFVF,`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L282) `HRESULT RenderObjTex ( DxFrame* pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSSTexture,`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L285) `HRESULT RenderShadow ( DxFrame* pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSSTexture,`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L294) `HRESULT CreateShadow ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs, D3DXMATRIX matWorld );`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L296) `void CreateVB ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes* pmsMeshs, VBSET emVBSET );`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L299) `HRESULT MakeStaticShadow ( LPDIRECT3DDEVICEQ pd3dDevice, char* szFile, DxSetLandMan *pSetLandMan, DWORD dwTexSize );`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L301) `VOID ReSetTexUV ( LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DWORD dwTexSize );`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h#L313) `virtual HRESULT CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice );`
