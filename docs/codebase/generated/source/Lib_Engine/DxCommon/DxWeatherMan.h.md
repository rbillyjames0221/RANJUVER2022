# RanSource/Lib_Engine/DxCommon/DxWeatherMan.h

Source: [RanSource/Lib_Engine/DxCommon/DxWeatherMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h)

- Encoding: `cp949`; lines: 538
- Parsed function definitions: 35; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L11) `../G-Logic/GLDefine.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L6-L7) **preproc_def** `#define _DXWEATHERMAN_H__INCLUDED_`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L14) **class_specifier** `CSerialFile`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L16-L17) **preproc_def** `#define ISACTIVE 0x0001 // 활성화`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L19-L20) **preproc_def** `#define ISRAIN 0x0010 // 비 // 봄 여름 가을`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L20-L21) **preproc_def** `#define ISSNOW 0x0020 // 눈 // 겨울`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L21-L22) **preproc_def** `#define ISLEAVES 0x0040 // 낙엽 // 가을`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L22-L23) **preproc_def** `#define ISSPORE 0x0080 // 포자 // 봄`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L24-L25) **preproc_def** `#define ISRAINDOING 0x0100 // 비 // 봄 여름 가을 // 강제실행`
- [L25–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L25-L26) **preproc_def** `#define ISSNOWDOING 0x0200 // 눈 // 겨울 // 강제실행`
- [L26–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L26-L27) **preproc_def** `#define ISLEAVESDOING 0x0400 // 낙엽 // 가을 // 강제실행`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L27-L28) **preproc_def** `#define ISSPOREDOING 0x0800 // 포자 // 봄 // 강제실행`
- [L29–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L29-L35) **enum_specifier** `WEATHERSTATS`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L31) **enumerator** `EMWS_NULL = 0`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L32) **enumerator** `EMWS_STARTING = 1`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L33) **enumerator** `EMWS_PLAYING = 2`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L34) **enumerator** `EMWS_ENDING = 3`
- [L39–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L39-L50) **struct_specifier** `RAIN_PROPERTY_101`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L41) **field_declaration** `DWORD m_dwFaces;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L42) **field_declaration** `int m_iRadius;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L43) **field_declaration** `int m_iHeight;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L44) **field_declaration** `float m_fLength;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L45) **field_declaration** `float m_fSpeed;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L46) **field_declaration** `float m_fLimit;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L48) **field_declaration** `D3DCOLOR m_vColorStart;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L49) **field_declaration** `D3DCOLOR m_vColorEnd;`
- [L52–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L52-L61) **struct_specifier** `RAIN_PROPERTY_103`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L54) **field_declaration** `DWORD m_dwFaces;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L55) **field_declaration** `int m_iRadius;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L56) **field_declaration** `int m_iHeight;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L57) **field_declaration** `float m_fLength;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L58) **field_declaration** `float m_fSpeed;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L59) **field_declaration** `float m_fLimit;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L60) **field_declaration** `D3DCOLOR m_vColor;`
- [L63–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L63-L83) **struct_specifier** `RAIN_PROPERTY`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L65) **field_declaration** `DWORD m_dwFaces;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L66) **field_declaration** `D3DCOLOR m_vColor;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L67) **field_declaration** `int m_iHeight;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L68) **field_declaration** `float m_fLength;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L69) **field_declaration** `float m_fSpeed;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L70) **field_declaration** `int m_iRadius;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L71) **field_declaration** `float m_fLimit;`
- [L86–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L86-L185) **class_specifier** `DxEffectRain`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L89) **field_declaration** `const static DWORD VERSION;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L95) **field_declaration** `RAIN_PROPERTY m_Property;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L99) **field_declaration** `DWORD m_dwFaces;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L100) **field_declaration** `D3DCOLOR m_vColor;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L101) **field_declaration** `int m_iHeight;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L102) **field_declaration** `float m_fLength;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L103) **field_declaration** `float m_fSpeed;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L104) **field_declaration** `int m_iRadius;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L105) **field_declaration** `float m_fLimit;`
- [L117–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L117-L123) **struct_specifier** `VERTEX`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L119) **field_declaration** `D3DXVECTOR3 vPos;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L120) **field_declaration** `D3DCOLOR cColor;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L121) **field_declaration** `D3DXVECTOR2 vTex;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L122) **field_declaration** `static const DWORD FVF;`
- [L125–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L125-L129) **struct_specifier** `INFORMATION_RAIN`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L127) **field_declaration** `D3DXVECTOR3 vPos;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L128) **field_declaration** `D3DXVECTOR3 vDirect;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L132) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ m_pVB;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L133) **field_declaration** `LPDIRECT3DINDEXBUFFERQ m_pIB;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L134) **field_declaration** `std::string m_szRainTex;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L135) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L137) **field_declaration** `INFORMATION_RAIN* m_pInforRain;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L140) **field_declaration** `BOOL m_bPrevUse;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L141) **field_declaration** `float m_fTime;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L142) **field_declaration** `D3DXVECTOR3 m_vDirection;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L143) **field_declaration** `DWORD m_dwPlayFaces;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L144) **field_declaration** `float m_fApplyRate;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L146) **field_declaration** `WEATHERSTATS m_emRainStats;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L149) **field_declaration** `const static float RAIN_WIDTH_SCALE;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L150) **field_declaration** `const static float RAIN_TURN_TIME;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L153) **field_declaration** `HRESULT PlayThunder();`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L156) **field_declaration** `HRESULT StopSound ();`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L165) **field_declaration** `HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 vDirec, float fPower );`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L166) **field_declaration** `HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L168) **field_declaration** `HRESULT InvalidateDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L169) **field_declaration** `HRESULT DeleteDeviceObjects ();`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L172) **field_declaration** `HRESULT FrameMove ( float fElapsedTime, D3DXVECTOR3 vDirec, float fPower, BOOL bUse );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L173) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L176) **field_declaration** `HRESULT ResetMesh ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L179) **field_declaration** `void SaveSet ( CSerialFile &SFile );`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L180) **field_declaration** `void LoadSet ( CSerialFile &SFile );`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L183) **declaration** `DxEffectRain();`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L184) **declaration** `virtual ~DxEffectRain();`
- [L189–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L189-L207) **struct_specifier** `SNOW_PROPERTY_101`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L191) **field_declaration** `DWORD m_dwVertex;`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L193) **field_declaration** `int m_iRadius;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L194) **field_declaration** `float m_fLength;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L195) **field_declaration** `float m_fLimit;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L196) **field_declaration** `int m_iHeight;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L197) **field_declaration** `float m_fSpeed;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L199) **field_declaration** `D3DCOLOR m_vColor;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L201) **field_declaration** `char m_szTexture[MAX_PATH];`
- [L209–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L209-L217) **struct_specifier** `SNOW_PROPERTY`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L211) **field_declaration** `DWORD m_dwFlags;`
- [L221–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L221-L270) **class_specifier** `DxEffectSnow`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L224) **field_declaration** `const static DWORD VERSION;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L231) **field_declaration** `SNOW_PROPERTY m_Property;`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L235) **field_declaration** `DWORD m_dwFlags;`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L247) **field_declaration** `float m_fTime;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L248) **field_declaration** `float m_fApplyRate;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L249) **field_declaration** `WEATHERSTATS m_emSnowStats;`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L252) **field_declaration** `const static float SNOW_TURN_TIME;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L261) **field_declaration** `HRESULT FrameMove ( float fElapsedTime, D3DXVECTOR3 vDirec, float fPower, BOOL bUse );`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L264) **field_declaration** `void SaveSet ( CSerialFile &SFile );`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L265) **field_declaration** `void LoadSet ( CSerialFile &SFile );`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L268) **declaration** `DxEffectSnow();`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L269) **declaration** `virtual ~DxEffectSnow();`
- [L277–302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L277-L302) **class_specifier** `DxEffectLeaves`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L280) **field_declaration** `const static DWORD VERSION;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L283) **field_declaration** `float m_fTime;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L284) **field_declaration** `float m_fApplyRate;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L285) **field_declaration** `WEATHERSTATS m_emLeavesStats;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L288) **field_declaration** `const static float LEAVES_TURN_TIME;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L297) **field_declaration** `HRESULT FrameMove ( float fElapsedTime, D3DXVECTOR3 vDirec, float fPower, BOOL bUse );`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L300) **declaration** `DxEffectLeaves();`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L301) **declaration** `virtual ~DxEffectLeaves();`
- [L307–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L307-L312) **struct_specifier** `CLOUD_PROPERTY_100`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L309) **field_declaration** `bool m_bUse;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L310) **field_declaration** `float m_fWidth;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L311) **field_declaration** `char m_szTexture[MAX_PATH];`
- [L314–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L314-L326) **struct_specifier** `CLOUD_PROPERTY`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L316) **field_declaration** `bool m_bUse;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L317) **field_declaration** `char m_szTexture[MAX_PATH];`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L318) **field_declaration** `float m_fWidth;`
- [L330–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L330-L395) **class_specifier** `DxEffectCloud`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L333) **field_declaration** `const static DWORD VERSION;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L340) **field_declaration** `CLOUD_PROPERTY m_Property;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L344) **field_declaration** `bool m_bUse;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L345) **field_declaration** `char m_szTexture[MAX_PATH];`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L346) **field_declaration** `float m_fWidth;`
- [L359–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L359-L365) **struct_specifier** `CLOUDSHADOW`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L361) **field_declaration** `D3DXVECTOR3 vPos;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L362) **field_declaration** `D3DCOLOR vColor;`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L363) **field_declaration** `D3DXVECTOR2 vTex;`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L364) **field_declaration** `static const DWORD FVF;`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L367) **field_declaration** `CLOUDSHADOW m_CloudShadow[4];`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L368) **field_declaration** `D3DXVECTOR2 m_vCumulateTex[4];`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L370) **field_declaration** `LPDIRECT3DTEXTUREQ m_pddsTexture;`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L374) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedCloudSB;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L375) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pEffectCloudSB;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L378) **field_declaration** `HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L379) **field_declaration** `HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L381) **field_declaration** `HRESULT InvalidateDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L382) **field_declaration** `HRESULT DeleteDeviceObjects ();`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L385) **field_declaration** `HRESULT FrameMove ( float fElapsedTime );`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L386) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L389) **field_declaration** `void SaveSet ( CSerialFile &SFile );`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L390) **field_declaration** `void LoadSet ( CSerialFile &SFile );`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L393) **declaration** `DxEffectCloud();`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L394) **declaration** `virtual ~DxEffectCloud();`
- [L399–411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L399-L411) **struct_specifier** `WEATHER_PROPERTY_101`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L401) **field_declaration** `bool m_bActive;`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L403) **field_declaration** `bool m_bUse;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L404) **field_declaration** `bool m_bRain;`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L406) **field_declaration** `D3DXVECTOR3 m_vWindDirec;`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L407) **field_declaration** `float m_fWindPower;`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L409) **field_declaration** `float m_fClear;`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L410) **field_declaration** `float m_fRainy;`
- [L413–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L413-L418) **struct_specifier** `WEATHER_PROPERTY_102`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L415) **field_declaration** `DWORD m_dwFlag;`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L416) **field_declaration** `D3DXVECTOR3 m_vWindDirec;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L417) **field_declaration** `float m_fWindPower;`
- [L420–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L420-L432) **struct_specifier** `WEATHER_PROPERTY`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L422) **field_declaration** `DWORD m_dwFlag;`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L423) **field_declaration** `float m_fWindPower;`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L424) **field_declaration** `D3DXVECTOR3 m_vWindDirec;`
- [L434–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L434-L536) **class_specifier** `DxWeatherMan`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L437) **field_declaration** `const static DWORD VERSION;`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L450) **field_declaration** `WEATHER_PROPERTY m_Property;`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L454) **field_declaration** `DWORD m_dwFlag;`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L455) **field_declaration** `float m_fWindPower;`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L456) **field_declaration** `D3DXVECTOR3 m_vWindDirec;`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L461) **field_declaration** `float m_fTime;`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L462) **field_declaration** `float m_fElapsedTime;`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L464) **field_declaration** `bool m_bWhimsical;`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L466) **field_declaration** `DxEffectRain m_sRain;`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L467) **field_declaration** `DxEffectSnow m_sSnow;`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L468) **field_declaration** `DxEffectLeaves m_sLeaves;`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L469) **field_declaration** `DxEffectCloud m_sCloud;`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L471) **field_declaration** `WEATHERSTATS m_emWeatherStats;`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L472) **field_declaration** `float m_fApplyRate;`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L474) **field_declaration** `SNATIVEID m_currentMapID;`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L490) **field_declaration** `void ReSetSound ();`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L491) **field_declaration** `void ReceiveWhimsical ( DWORD dwWhimsical );`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L492) **field_declaration** `void ReceiveMapWhimsical ( WORD map_Mid, WORD map_Sid, DWORD dwWhimsical );`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L495) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L496) **field_declaration** `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L498) **field_declaration** `virtual HRESULT InvalidateDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L499) **field_declaration** `virtual HRESULT DeleteDeviceObjects ();`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L502) **field_declaration** `virtual HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L503) **field_declaration** `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L504) **field_declaration** `virtual HRESULT Render_Prev ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L507) **field_declaration** `static DWORD LoadSetProp ( CSerialFile &SFile, WEATHER_PROPERTY &sProperty );`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L510) **field_declaration** `void SaveSet ( CSerialFile &SFile );`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L511) **field_declaration** `void LoadSet ( CSerialFile &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L514) **field_declaration** `void CloneInstance ( DxWeatherMan* pWeatherMan, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L517) **declaration** `DxWeatherMan(void);`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L518) **declaration** `~DxWeatherMan(void);`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L521) **field_declaration** `static DxWeatherMan InstanceDefault;`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L522) **field_declaration** `static DxWeatherMan* pInstance;`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L5) `#if !defined(_DXWEATHERMAN_H__INCLUDED_)`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L6) `#define _DXWEATHERMAN_H__INCLUDED_`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L8) `#if _MSC_VER > 1000`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L10) `#endif`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L16) `#define ISACTIVE 0x0001`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L19) `#define ISRAIN 0x0010`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L20) `#define ISSNOW 0x0020`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L21) `#define ISLEAVES 0x0040`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L22) `#define ISSPORE 0x0080`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L24) `#define ISRAINDOING 0x0100`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L25) `#define ISSNOWDOING 0x0200`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L26) `#define ISLEAVESDOING 0x0400`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L27) `#define ISSPOREDOING 0x0800`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L538) `#endif`

## Function list
- [L73–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L73-L82) `RAIN_PROPERTY () : m_dwFaces(0), m_iRadius(0), m_iHeight(0), m_fLength(0.0f), m_fSpeed(0.0f), m_fLimit(0.0f), m_vColor(0x000000)` → [`RAIN_PROPERTY`](../../../symbols/68.md#sym-68d3b535421a0aee28ec4a26ad72257bf5fbffb6)
- [L110–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L110-L113) `void SetProperty ( RAIN_PROPERTY& Property )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L114) `RAIN_PROPERTY& GetProperty ()` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L159) `void SetApplyRate ( float fApplyRate )` → [`SetApplyRate`](../../../symbols/67.md#sym-677701b898b6ec1bdb18544ffe746821a03c7c9c)
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L160) `void SetRainState ( WEATHERSTATS state)` → [`SetRainState`](../../../symbols/79.md#sym-79b850ec96a24831f212f929e1cf4a349eb48823)
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L161) `float GetApplyRate ()` → [`GetApplyRate`](../../../symbols/1e.md#sym-1e560324bc283f3360915c629ecd0d88e88b5db1)
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L162) `BOOL UseRain ()` → [`UseRain`](../../../symbols/13.md#sym-1333058ef35f4f4fda23c4b8d688196c4f09783a)
- [L203–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L203-L206) `SNOW_PROPERTY_101()` → [`SNOW_PROPERTY_101`](../../../symbols/66.md#sym-66d790af02d3c6056e9d4fac69cc1b596f6f6539)
- [L213–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L213-L216) `SNOW_PROPERTY () : m_dwFlags(NULL)` → [`SNOW_PROPERTY`](../../../symbols/7e.md#sym-7ec374314717b931f5422cf57a322478a5f3d7b9)
- [L240–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L240-L243) `void SetProperty ( SNOW_PROPERTY& Property )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L244) `SNOW_PROPERTY& GetProperty ()` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L255) `void SetApplyRate ( float fApplyRate )` → [`SetApplyRate`](../../../symbols/67.md#sym-677701b898b6ec1bdb18544ffe746821a03c7c9c)
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L256) `void SetSnowState ( WEATHERSTATS state)` → [`SetSnowState`](../../../symbols/a0.md#sym-a0ae00c1ff3731e5ad59c0b5cd83bbe7a6734444)
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L257) `float GetApplyRate ()` → [`GetApplyRate`](../../../symbols/1e.md#sym-1e560324bc283f3360915c629ecd0d88e88b5db1)
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L258) `BOOL UseSnow ()` → [`UseSnow`](../../../symbols/08.md#sym-080166b12e435ecfeb547b6bcd84796825810be3)
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L291) `void SetApplyRate ( float fApplyRate )` → [`SetApplyRate`](../../../symbols/67.md#sym-677701b898b6ec1bdb18544ffe746821a03c7c9c)
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L292) `void SetLeavesState ( WEATHERSTATS state)` → [`SetLeavesState`](../../../symbols/1b.md#sym-1ba760a34ae80d0ed47c84aa3b12328a7f611228)
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L293) `float GetApplyRate ()` → [`GetApplyRate`](../../../symbols/1e.md#sym-1e560324bc283f3360915c629ecd0d88e88b5db1)
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L294) `BOOL UseLeaves ()` → [`UseLeaves`](../../../symbols/a4.md#sym-a45b8d8faf26b74774746a043e18a99878fe1856)
- [L320–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L320-L325) `CLOUD_PROPERTY () : m_bUse(false), m_fWidth(0.0f)` → [`CLOUD_PROPERTY`](../../../symbols/92.md#sym-92769f62bcf02463f9e52f5b8ca86bd0ff827bb7)
- [L351–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L351-L354) `void SetProperty ( CLOUD_PROPERTY& Property )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L355) `CLOUD_PROPERTY& GetProperty ()` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L426–431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L426-L431) `WEATHER_PROPERTY () : m_fWindPower(2.f), m_vWindDirec( 1.f, 0.f, 1.f )` → [`WEATHER_PROPERTY`](../../../symbols/66.md#sym-66a7e9695ce12f1f40a1e0725d1ef267e5c094f0)
- [L439–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L439-L442) `void SetProperty ( WEATHER_PROPERTY& Property )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L443) `WEATHER_PROPERTY& GetProperty ()` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L478) `D3DXVECTOR3* GetWindDirec ()` → [`GetWindDirec`](../../../symbols/ad.md#sym-ad3ca61321bde21a8ca362428c58c15ad584182f)
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L479) `float GetWindPower ()` → [`GetWindPower`](../../../symbols/92.md#sym-9282c3a1f0023e7e911a19d110b3eebc730da90c)
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L480) `float SetWindPower ( float fPower)` → [`SetWindPower`](../../../symbols/11.md#sym-11b9bc30f6d7422e9893e3e401a19dd4aa09f271)
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L482) `DxEffectRain* GetRain ()` → [`GetRain`](../../../symbols/a1.md#sym-a1153dd3953c1243ae22fda2360dcd6080565926)
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L483) `DxEffectSnow* GetSnow ()` → [`GetSnow`](../../../symbols/ac.md#sym-ac2037732b0aad3dfa2eabb6c7cd81e4c6989a33)
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L484) `DxEffectLeaves* GetLeaves ()` → [`GetLeaves`](../../../symbols/b9.md#sym-b908992966413ba596eb21df10d0039603d83481)
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L485) `DxEffectCloud* GetCloud ()` → [`GetCloud`](../../../symbols/a7.md#sym-a7c1c78e1d111c6b024d55b2082f4f84174f9470)
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L487) `void SetMapID( SNATIVEID mapID )` → [`SetMapID`](../../../symbols/45.md#sym-45420af4f54c74ecf15caae7da586570241b3858)
- [L525–529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L525-L529) `static DxWeatherMan* GetInstance ()` → [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L531–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L531-L535) `static void SetInstance ( DxWeatherMan* pWeatherMan )` → [`SetInstance`](../../../symbols/8d.md#sym-8db7d52496b565d6612b1553276450f395dc733a)

### RAIN_PROPERTY — [L73–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L73-L82)

`RAIN_PROPERTY () : m_dwFaces(0), m_iRadius(0), m_iHeight(0), m_fLength(0.0f), m_fSpeed(0.0f), m_fLimit(0.0f), m_vColor(0x000000)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SetProperty — [L110–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L110-L113)

`void SetProperty ( RAIN_PROPERTY& Property )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L112) **assignment_expression** `m_Property = Property`

### GetProperty — [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L114)

`RAIN_PROPERTY& GetProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L114) **return_statement** `return m_Property;`

### SetApplyRate — [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L159)

`void SetApplyRate ( float fApplyRate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L159) **assignment_expression** `m_fApplyRate = fApplyRate`

### SetRainState — [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L160)

`void SetRainState ( WEATHERSTATS state)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L160) **assignment_expression** `m_emRainStats = state`

### GetApplyRate — [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L161)

`float GetApplyRate ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L161) **return_statement** `return m_fApplyRate;`

### UseRain — [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L162)

`BOOL UseRain ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L162) **return_statement** `return m_emRainStats;`

### SNOW_PROPERTY_101 — [L203–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L203-L206)

`SNOW_PROPERTY_101()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L205) **binary_expression** `sizeof(char)*MAX_PATH`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L205) **call_expression** `memset( m_szTexture, 0, sizeof(char)*MAX_PATH )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L205) **sizeof_expression** `sizeof(char)`

### SNOW_PROPERTY — [L213–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L213-L216)

`SNOW_PROPERTY () : m_dwFlags(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SetProperty — [L240–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L240-L243)

`void SetProperty ( SNOW_PROPERTY& Property )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L242) **assignment_expression** `m_Property = Property`

### GetProperty — [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L244)

`SNOW_PROPERTY& GetProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L244) **return_statement** `return m_Property;`

### SetApplyRate — [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L255)

`void SetApplyRate ( float fApplyRate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L255) **assignment_expression** `m_fApplyRate = fApplyRate`

### SetSnowState — [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L256)

`void SetSnowState ( WEATHERSTATS state)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L256) **assignment_expression** `m_emSnowStats = state`

### GetApplyRate — [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L257)

`float GetApplyRate ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L257) **return_statement** `return m_fApplyRate;`

### UseSnow — [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L258)

`BOOL UseSnow ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L258) **return_statement** `return m_emSnowStats;`

### SetApplyRate — [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L291)

`void SetApplyRate ( float fApplyRate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L291) **assignment_expression** `m_fApplyRate = fApplyRate`

### SetLeavesState — [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L292)

`void SetLeavesState ( WEATHERSTATS state)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L292) **assignment_expression** `m_emLeavesStats = state`

### GetApplyRate — [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L293)

`float GetApplyRate ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L293) **return_statement** `return m_fApplyRate;`

### UseLeaves — [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L294)

`BOOL UseLeaves ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L294) **return_statement** `return m_emLeavesStats;`

### CLOUD_PROPERTY — [L320–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L320-L325)

`CLOUD_PROPERTY () : m_bUse(false), m_fWidth(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L324) **binary_expression** `sizeof(char)*MAX_PATH`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L324) **call_expression** `memset( m_szTexture, 0, sizeof(char)*MAX_PATH )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L324) **sizeof_expression** `sizeof(char)`

### SetProperty — [L351–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L351-L354)

`void SetProperty ( CLOUD_PROPERTY& Property )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L353) **assignment_expression** `m_Property = Property`

### GetProperty — [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L355)

`CLOUD_PROPERTY& GetProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L355) **return_statement** `return m_Property;`

### WEATHER_PROPERTY — [L426–431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L426-L431)

`WEATHER_PROPERTY () : m_fWindPower(2.f), m_vWindDirec( 1.f, 0.f, 1.f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L430) **assignment_expression** `m_dwFlag = 0L`

### SetProperty — [L439–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L439-L442)

`void SetProperty ( WEATHER_PROPERTY& Property )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L441) **assignment_expression** `m_Property = Property`

### GetProperty — [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L443)

`WEATHER_PROPERTY& GetProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L443) **return_statement** `return m_Property;`

### GetWindDirec — [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L478)

`D3DXVECTOR3* GetWindDirec ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L478) **return_statement** `return &m_vWindDirec;`

### GetWindPower — [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L479)

`float GetWindPower ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L479) **return_statement** `return m_fWindPower;`

### SetWindPower — [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L480)

`float SetWindPower ( float fPower)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L480) **assignment_expression** `m_fWindPower = fPower`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L480) **return_statement** `return m_fWindPower = fPower;`

### GetRain — [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L482)

`DxEffectRain* GetRain ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L482) **return_statement** `return &m_sRain;`

### GetSnow — [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L483)

`DxEffectSnow* GetSnow ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L483) **return_statement** `return &m_sSnow;`

### GetLeaves — [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L484)

`DxEffectLeaves* GetLeaves ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L484) **return_statement** `return &m_sLeaves;`

### GetCloud — [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L485)

`DxEffectCloud* GetCloud ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L485) **return_statement** `return &m_sCloud;`

### SetMapID — [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L487)

`void SetMapID( SNATIVEID mapID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L487) **assignment_expression** `m_currentMapID = mapID`

### GetInstance — [L525–529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L525-L529)

`static DxWeatherMan* GetInstance ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L527) **if_statement** `if ( pInstance )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L527) **return_statement** `return pInstance;`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L528) **return_statement** `return &InstanceDefault;`

### SetInstance — [L531–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L531-L535)

`static void SetInstance ( DxWeatherMan* pWeatherMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L533) **assignment_expression** `pInstance = NULL`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L533) **binary_expression** `pWeatherMan==NULL`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L533) **if_statement** `if ( pWeatherMan==NULL )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L534) **assignment_expression** `pInstance = pWeatherMan`

## Global, member initializer and inline expression evidence
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L5) **unary_expression** `!defined(_DXWEATHERMAN_H__INCLUDED_)`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L8) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L205), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L324)

## Lexical fallback (review macro or parser coverage)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L31) `EMWS_NULL = 0,`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L32) `EMWS_STARTING = 1,`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L33) `EMWS_PLAYING = 2,`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L34) `EMWS_ENDING = 3,`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L137) `INFORMATION_RAIN* m_pInforRain;`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L514) `void CloneInstance ( DxWeatherMan* pWeatherMan, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L522) `static DxWeatherMan* pInstance;`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L525) `static DxWeatherMan* GetInstance ()`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h#L531) `static void SetInstance ( DxWeatherMan* pWeatherMan )`
