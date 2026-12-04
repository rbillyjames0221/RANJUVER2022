# RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h

Source: [RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h)

- Encoding: `cp949`; lines: 314
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L5) `CMemPool.h` — basename-candidate: [RanSource/Lib_Engine/Common/CMemPool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CMemPool.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L7) `DxEffSingle.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Single/DxEffSingle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingle.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L2-L3) **preproc_def** `#define __CLIGHTING_H_`
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L9-L10) **preproc_def** `#define USEIN 0x00000001 // 안 사용`
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L10-L11) **preproc_def** `#define USEOUT 0x00000002 // 밖 사용`
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L11-L12) **preproc_def** `#define USERANROTATE 0x00000004 // 랜덤하게 휘도록 만든다.`
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L12-L13) **preproc_def** `#define USESTART 0x00000010 // 시작 모임`
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L13-L14) **preproc_def** `#define USEEND 0x00000020 // 끝 모임`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L16-L17) **preproc_function_def** `#define Clamp(x, min, max) ( x = (x<min ? min : x<max ? x : max) )`
- [L18–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L18-L188) **struct_specifier** `LIGHTNING_PROPERTY`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L20) **enumerator** `TYPEID = EFFSINGLE_LIGHTING`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L21) **field_declaration** `static const char NAME[];`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L22) **field_declaration** `const static DWORD VERSION;`
- [L27–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L27-L64) **struct_specifier** `PROPERTY_100`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L31) **field_declaration** `DWORD m_dwFlag;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L33) **field_declaration** `DWORD m_dwLightning;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L35) **field_declaration** `DWORD m_dwDivision;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L37) **field_declaration** `float m_fWidth_In;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L38) **field_declaration** `float m_fWidth_Out;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L40) **field_declaration** `DWORD m_dwMaxLenth;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L41) **field_declaration** `DWORD m_dwVelocity;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L43) **field_declaration** `float m_fAlphaRate1;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L44) **field_declaration** `float m_fAlphaRate2;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L46) **field_declaration** `float m_fAlphaStart;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L47) **field_declaration** `float m_fAlphaMid1;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L48) **field_declaration** `float m_fAlphaMid2;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L49) **field_declaration** `float m_fAlphaEnd;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L51) **field_declaration** `D3DXCOLOR m_cColorStart;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L52) **field_declaration** `D3DXCOLOR m_cColorEnd;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L54) **field_declaration** `int m_nBlend;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L56) **field_declaration** `char m_szTexture_In[256];`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L57) **field_declaration** `char m_szTexture_Out[256];`
- [L66–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L66-L103) **struct_specifier** `PROPERTY`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L70) **field_declaration** `DWORD m_dwFlag;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L72) **field_declaration** `DWORD m_dwLightning;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L74) **field_declaration** `DWORD m_dwDivision;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L76) **field_declaration** `float m_fWidth_In;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L77) **field_declaration** `float m_fWidth_Out;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L79) **field_declaration** `float m_fMaxLenth;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L80) **field_declaration** `float m_fVelocity;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L82) **field_declaration** `float m_fAlphaRate1;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L83) **field_declaration** `float m_fAlphaRate2;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L85) **field_declaration** `float m_fAlphaStart;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L86) **field_declaration** `float m_fAlphaMid1;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L87) **field_declaration** `float m_fAlphaMid2;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L88) **field_declaration** `float m_fAlphaEnd;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L90) **field_declaration** `D3DXCOLOR m_cColorStart;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L91) **field_declaration** `D3DXCOLOR m_cColorEnd;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L93) **field_declaration** `int m_nBlend;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L95) **field_declaration** `char m_szTexture_In[256];`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L96) **field_declaration** `char m_szTexture_Out[256];`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L109) **field_declaration** `PROPERTY m_Property;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L116) **field_declaration** `DWORD m_dwFlag;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L118) **field_declaration** `DWORD m_dwLightning;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L120) **field_declaration** `DWORD m_dwDivision;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L122) **field_declaration** `float m_fWidth_In;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L123) **field_declaration** `float m_fWidth_Out;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L125) **field_declaration** `float m_fMaxLenth;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L126) **field_declaration** `float m_fVelocity;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L128) **field_declaration** `float m_fAlphaRate1;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L129) **field_declaration** `float m_fAlphaRate2;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L131) **field_declaration** `float m_fAlphaStart;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L132) **field_declaration** `float m_fAlphaMid1;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L133) **field_declaration** `float m_fAlphaMid2;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L134) **field_declaration** `float m_fAlphaEnd;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L136) **field_declaration** `D3DXCOLOR m_cColorStart;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L137) **field_declaration** `D3DXCOLOR m_cColorEnd;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L139) **field_declaration** `int m_nBlend;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L141) **field_declaration** `char m_szTexture_In[256];`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L142) **field_declaration** `char m_szTexture_Out[256];`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L148) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture_In;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L149) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture_Out;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L153) **field_declaration** `virtual DxEffSingle* NEWOBJ ();`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L154) **field_declaration** `virtual HRESULT LoadFile ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L155) **field_declaration** `virtual HRESULT SaveFile ( CSerialFile &SFile );`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L157) **field_declaration** `virtual HRESULT InitDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L158) **field_declaration** `virtual HRESULT DeleteDeviceObjects();`
- [L190–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L190-L312) **class_specifier** `DxEffectLightning`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L195) **field_declaration** `const static DWORD TYPEID;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L196) **field_declaration** `const static DWORD FLAG;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L197) **field_declaration** `const static char NAME[];`
- [L207–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L207-L214) **struct_specifier** `D3DVERTEX`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L209) **field_declaration** `D3DXVECTOR3 vPos;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L210) **field_declaration** `D3DCOLOR Diffuse;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L211) **field_declaration** `D3DXVECTOR2 vTex;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L213) **field_declaration** `static const DWORD FVF;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L216) **field_declaration** `D3DVERTEX* m_pVertex;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L217) **field_declaration** `D3DVERTEX* m_pVertex_Out;`
- [L219–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L219-L224) **struct_specifier** `D3DROOT`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L221) **field_declaration** `D3DXVECTOR3 vPos;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L222) **field_declaration** `D3DXVECTOR3 vLookatCross;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L223) **field_declaration** `D3DXVECTOR3 vAccumulation;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L225) **field_declaration** `D3DROOT* m_pRootVertex;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L230) **field_declaration** `static BOOL VAILEDDEVICE;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L233) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedRenderStats;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L234) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawRenderStats;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L237) **field_declaration** `D3DXVECTOR3 DirectSum ( D3DROOT* pPos, int i, int End );`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L238) **field_declaration** `void UpdatePos ( D3DXVECTOR3 vPos );`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L239) **field_declaration** `void UpdatePos_Out ();`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L242) **field_declaration** `static HRESULT CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L243) **field_declaration** `static HRESULT ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L244) **field_declaration** `static void OnInitDevice_STATIC();`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L245) **field_declaration** `static void OnDeleteDevice_STATIC();`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L248) **field_declaration** `virtual void ReStartEff ();`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L249) **field_declaration** `virtual void CheckAABBBox( D3DXVECTOR3& vMax, D3DXVECTOR3& vMin );`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L252) **field_declaration** `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L253) **field_declaration** `virtual HRESULT InvalidateDeviceObjects ();`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L256) **field_declaration** `virtual HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L257) **field_declaration** `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX &matComb );`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L259) **field_declaration** `virtual HRESULT FinalCleanup();`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L262) **declaration** `DxEffectLightning();`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L263) **declaration** `virtual ~DxEffectLightning();`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L266) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L269) **field_declaration** `std::string m_strTexture_IN;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L270) **field_declaration** `std::string m_strTexture_OUT;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L271) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture_In;`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L272) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture_Out;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L275) **field_declaration** `DWORD m_dwFlag;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L277) **field_declaration** `DWORD m_dwLightning;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L279) **field_declaration** `int m_nBlend;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L281) **field_declaration** `int m_nVertexNum;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L282) **field_declaration** `int m_dwOriginNum;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L284) **field_declaration** `float m_fWidth_In;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L285) **field_declaration** `float m_fWidth_Out;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L287) **field_declaration** `float m_fMaxLenth;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L288) **field_declaration** `float m_fVelocity;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L290) **field_declaration** `float m_fAlpha;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L292) **field_declaration** `float m_fAlphaDelta1;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L293) **field_declaration** `float m_fAlphaDelta2;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L294) **field_declaration** `float m_fAlphaDelta3;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L296) **field_declaration** `float m_fAlphaTime1;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L297) **field_declaration** `float m_fAlphaTime2;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L299) **field_declaration** `D3DXCOLOR m_cColor;`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L300) **field_declaration** `D3DXCOLOR m_cColorDelta;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L302) **field_declaration** `float m_fAlphaStart;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L303) **field_declaration** `D3DXCOLOR m_cColorStart;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L305) **field_declaration** `float m_fElapsedTime;`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L307) **field_declaration** `BOOL m_bFirstPlay;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L310) **type_definition** `typedef CMemPool<DxEffectLightning> LIGHTINGPOOL;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L311) **field_declaration** `static LIGHTINGPOOL* m_pPool;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L1) `#ifndef __CLIGHTING_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L2) `#define __CLIGHTING_H_`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L9) `#define USEIN 0x00000001`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L10) `#define USEOUT 0x00000002`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L11) `#define USERANROTATE 0x00000004`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L12) `#define USESTART 0x00000010`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L13) `#define USEEND 0x00000020`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L16) `#define Clamp(x, min, max) ( x = (x<min ? min : x<max ? x : max) )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L314) `#endif`

## Function list
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L24) `virtual DWORD GetTypeID ()` → [`GetTypeID`](../../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L25) `virtual const char* GetName ()` → [`GetName`](../../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L59–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L59-L63) `PROPERTY_100()` → [`PROPERTY_100`](../../../../symbols/a0.md#sym-a02dd21b833aee982bc7c439718271213d4f39f1)
- [L98–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L98-L102) `PROPERTY()` → [`PROPERTY`](../../../../symbols/27.md#sym-270be4f67efbcd132dfcd88a1e60b5ca9c489764)
- [L160–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L160-L187) `LIGHTNING_PROPERTY () : EFF_PROPERTY(), m_dwDivision(7), // 분할.! m_dwLightning(2), m_fWidth_In(1.f), m_fWidth_Out(0.2f), m_fMaxLenth(3.f), // 각각.. 휘도록 m_fVelocity(2.f), // 전체.. 휘도록 m_fAlphaRate1(25.0f), m_fAlphaRate2(75.0f), m_fAlphaStart(0.0f), m_fAlphaMid1(1.0f), m_fAlphaMid2(1.0f), m_fAlphaEnd(0.0f), m_cColorStart(1.0f,0.8f,0.5f,0.5f), m_cColorEnd(0.4f,0.5f,1.0f,0.0f), m_nBlend(1)` → [`LIGHTNING_PROPERTY`](../../../../symbols/81.md#sym-818db8da66b8dbbafb72f3ae64a7aa3f586a9141)
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L200) `virtual DWORD GetTypeID ()` → [`GetTypeID`](../../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L201) `virtual DWORD GetFlag ()` → [`GetFlag`](../../../../symbols/f5.md#sym-f576cd270458ab637742f67325fc1ed7b9255fb2)
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L202) `virtual const char* GetName ()` → [`GetName`](../../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)

### GetTypeID — [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L24)

`virtual DWORD GetTypeID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L24) **return_statement** `return TYPEID;`

### GetName — [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L25)

`virtual const char* GetName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L25) **return_statement** `return NAME;`

### PROPERTY_100 — [L59–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L59-L63)

`PROPERTY_100()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L61) **binary_expression** `sizeof(char)*256`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L61) **call_expression** `memset( m_szTexture_In, 0, sizeof(char)*256 )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L61) **sizeof_expression** `sizeof(char)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L62) **binary_expression** `sizeof(char)*256`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L62) **call_expression** `memset( m_szTexture_Out, 0, sizeof(char)*256 )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L62) **sizeof_expression** `sizeof(char)`

### PROPERTY — [L98–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L98-L102)

`PROPERTY()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L100) **binary_expression** `sizeof(char)*256`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L100) **call_expression** `memset( m_szTexture_In, 0, sizeof(char)*256 )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L100) **sizeof_expression** `sizeof(char)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L101) **binary_expression** `sizeof(char)*256`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L101) **call_expression** `memset( m_szTexture_Out, 0, sizeof(char)*256 )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L101) **sizeof_expression** `sizeof(char)`

### LIGHTNING_PROPERTY — [L160–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L160-L187)

`LIGHTNING_PROPERTY () : EFF_PROPERTY(), m_dwDivision(7), // 분할.! m_dwLightning(2), m_fWidth_In(1.f), m_fWidth_Out(0.2f), m_fMaxLenth(3.f), // 각각.. 휘도록 m_fVelocity(2.f), // 전체.. 휘도록 m_fAlphaRate1(25.0f), m_fAlphaRate2(75.0f), m_fAlphaStart(0.0f), m_fAlphaMid1(1.0f), m_fAlphaMid2(1.0f), m_fAlphaEnd(0.0f), m_cColorStart(1.0f,0.8f,0.5f,0.5f), m_cColorEnd(0.4f,0.5f,1.0f,0.0f), m_nBlend(1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L184) **assignment_expression** `m_dwFlag = USEIN \| USEOUT`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L184) **binary_expression** `USEIN \| USEOUT`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L185) **call_expression** `StringCchCopy( m_szTexture_In, 256, "<string>" )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L186) **call_expression** `StringCchCopy( m_szTexture_Out, 256, "<string>" )`

### GetTypeID — [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L200)

`virtual DWORD GetTypeID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L200) **return_statement** `return TYPEID;`

### GetFlag — [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L201)

`virtual DWORD GetFlag ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L201) **return_statement** `return FLAG;`

### GetName — [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L202)

`virtual const char* GetName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L202) **return_statement** `return NAME;`

## Call-name cross-reference candidates
- [`StringCchCopy`](../../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L185), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L186)
- [`memset`](../../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L61), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L62), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L100), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L101)

## Lexical fallback (review macro or parser coverage)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L20) `enum { TYPEID = EFFSINGLE_LIGHTING, };`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L153) `virtual DxEffSingle* NEWOBJ ();`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L216) `D3DVERTEX* m_pVertex;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L217) `D3DVERTEX* m_pVertex_Out;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L225) `D3DROOT* m_pRootVertex;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L237) `D3DXVECTOR3 DirectSum ( D3DROOT* pPos, int i, int End );`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h#L311) `static LIGHTINGPOOL* m_pPool;`
