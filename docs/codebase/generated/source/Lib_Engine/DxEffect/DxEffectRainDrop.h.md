# RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h

Source: [RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h)

- Encoding: `cp949`; lines: 820
- Parsed function definitions: 21; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L11) `CMemPool.h` — basename-candidate: [RanSource/Lib_Engine/Common/CMemPool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CMemPool.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L13) `./DxEffectFrame.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectFrame.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectFrame.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L15) `Collision.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/Collision.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L6-L7) **preproc_def** `#define AFX_DXEFFECTRAINPOINT_H__INCLUDED_`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L17) **struct_specifier** `DxFrame`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L18) **struct_specifier** `DxMeshes`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L20-L21) **preproc_def** `#define PLAY_RAIN 0x001`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L21-L22) **preproc_def** `#define PLAY_SNOW 0x002`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L22-L23) **preproc_def** `#define PLAY_LEAVES 0x004`
- [L24–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L24-L73) **struct_specifier** `RAINPOINT_PROPERTY_100`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L26) **field_declaration** `bool m_bRain;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L27) **field_declaration** `float m_fRainRate;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L28) **field_declaration** `float m_fHeight;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L29) **field_declaration** `float m_fSpeed;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L30) **field_declaration** `float m_fScaleA;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L31) **field_declaration** `float m_fScaleB;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L32) **field_declaration** `float m_fRateUp;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L33) **field_declaration** `float m_fRateDown;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L34) **field_declaration** `float m_fSkyScaleA;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L35) **field_declaration** `float m_fSkyScaleB;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L36) **field_declaration** `float m_fSpeedA;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L37) **field_declaration** `float m_fSpeedB;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L38) **field_declaration** `float m_fAlphaA;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L39) **field_declaration** `float m_fAlphaB;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L41) **field_declaration** `float m_f11;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L42) **field_declaration** `float m_f12;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L43) **field_declaration** `float m_f13;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L44) **field_declaration** `float m_f14;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L46) **field_declaration** `float m_f21;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L47) **field_declaration** `float m_f22;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L48) **field_declaration** `float m_f23;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L49) **field_declaration** `float m_f24;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L51) **field_declaration** `float m_f31;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L52) **field_declaration** `float m_f32;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L53) **field_declaration** `float m_f33;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L54) **field_declaration** `float m_f34;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L56) **field_declaration** `float m_f41;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L57) **field_declaration** `float m_f42;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L58) **field_declaration** `float m_f43;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L59) **field_declaration** `float m_f44;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L61) **field_declaration** `char m_szTexture[MAX_PATH];`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L62) **field_declaration** `char m_szTexture2[MAX_PATH];`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L63) **field_declaration** `char m_szTexture3[MAX_PATH];`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L64) **field_declaration** `char m_szTexture4[MAX_PATH];`
- [L75–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L75-L106) **struct_specifier** `RAINPOINT_PROPERTY_101`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L77) **field_declaration** `float m_fRainRate;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L78) **field_declaration** `float m_fHeight;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L79) **field_declaration** `float m_fSpeed;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L80) **field_declaration** `float m_fScaleA;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L81) **field_declaration** `float m_fScaleB;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L82) **field_declaration** `float m_fRateUp;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L83) **field_declaration** `float m_fRateDown;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L84) **field_declaration** `float m_fSkyScaleA;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L85) **field_declaration** `float m_fSkyScaleB;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L86) **field_declaration** `float m_fSpeedA;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L87) **field_declaration** `float m_fSpeedB;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L88) **field_declaration** `float m_fAlphaA;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L89) **field_declaration** `float m_fAlphaB;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L91) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L92) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L94) **field_declaration** `char m_szRainTex[MAX_PATH];`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L95) **field_declaration** `char m_szRainTexZ[MAX_PATH];`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L96) **field_declaration** `char m_szSnowTex[MAX_PATH];`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L97) **field_declaration** `char m_szLeavesTex[MAX_PATH];`
- [L108–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L108-L143) **struct_specifier** `RAINPOINT_PROPERTY_102`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L110) **field_declaration** `float m_fRainRate;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L111) **field_declaration** `float m_fHeight;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L112) **field_declaration** `float m_fSpeed;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L113) **field_declaration** `float m_fScaleA;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L114) **field_declaration** `float m_fScaleB;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L115) **field_declaration** `float m_fRateUp;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L116) **field_declaration** `float m_fRateDown;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L117) **field_declaration** `float m_fSkyScaleA;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L118) **field_declaration** `float m_fSkyScaleB;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L119) **field_declaration** `float m_fSpeedA;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L120) **field_declaration** `float m_fSpeedB;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L121) **field_declaration** `float m_fAlphaA;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L122) **field_declaration** `float m_fAlphaB;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L124) **field_declaration** `float m_fSnowSize;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L125) **field_declaration** `float m_fLeavesSize;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L126) **field_declaration** `float m_fLeavesSpeed;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L128) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L129) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L131) **field_declaration** `char m_szRainTex[MAX_PATH];`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L132) **field_declaration** `char m_szRainTexZ[MAX_PATH];`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L133) **field_declaration** `char m_szSnowTex[MAX_PATH];`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L134) **field_declaration** `char m_szLeavesTex[MAX_PATH];`
- [L145–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L145-L186) **struct_specifier** `RAINPOINT_PROPERTY_105`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L147) **field_declaration** `float m_fRainRate;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L149) **field_declaration** `float m_fSnowSize;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L150) **field_declaration** `float m_fLeavesSize;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L151) **field_declaration** `float m_fLeavesSpeed;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L152) **field_declaration** `float m_fGroundSize;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L154) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L155) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L157) **field_declaration** `char m_szRainTex[MAX_PATH];`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L158) **field_declaration** `char m_szCircleTex[MAX_PATH];`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L159) **field_declaration** `char m_szRainDropTex[MAX_PATH];`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L160) **field_declaration** `char m_szSnowTex[MAX_PATH];`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L161) **field_declaration** `char m_szLeavesTex[MAX_PATH];`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L163) **field_declaration** `char m_szGroundTex[MAX_PATH];`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L164) **field_declaration** `char m_szRain_GTex[MAX_PATH];`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L165) **field_declaration** `char m_szSnow_GTex[MAX_PATH];`
- [L188–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L188-L208) **struct_specifier** `SParticleData`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L190) **field_declaration** `int Count;`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L191) **field_declaration** `float fMinDisappear;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L192) **field_declaration** `float fMaxDisappear;`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L193) **field_declaration** `float fMinFallSpeed;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L194) **field_declaration** `float fMaxFallSpeed;`
- [L210–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L210-L263) **struct_specifier** `RAINPOINT_PROPERTY`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L212) **field_declaration** `float m_fRainRate;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L214) **field_declaration** `float m_fSnowSize;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L215) **field_declaration** `float m_fLeavesSize;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L216) **field_declaration** `float m_fLeavesSpeed;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L217) **field_declaration** `float m_fGroundSize;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L219) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L220) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L222) **field_declaration** `bool m_bNewRainEffect;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L224) **field_declaration** `SParticleData m_SnowParticleData;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L225) **field_declaration** `SParticleData m_RainParticleData;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L226) **field_declaration** `SParticleData m_LeavesParticleData;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L228) **field_declaration** `char m_szRainTex[MAX_PATH];`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L229) **field_declaration** `char m_szCircleTex[MAX_PATH];`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L230) **field_declaration** `char m_szRainDropTex[MAX_PATH];`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L231) **field_declaration** `char m_szSnowTex[MAX_PATH];`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L232) **field_declaration** `char m_szLeavesTex[MAX_PATH];`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L234) **field_declaration** `char m_szGroundTex[MAX_PATH];`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L235) **field_declaration** `char m_szRain_GTex[MAX_PATH];`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L236) **field_declaration** `char m_szSnow_GTex[MAX_PATH];`
- [L265–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L265-L307) **struct_specifier** `SParticle`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L267) **field_declaration** `D3DXVECTOR3 vDir;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L268) **field_declaration** `D3DXVECTOR3 vPos;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L269) **field_declaration** `float fDisappearYPos;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L270) **field_declaration** `D3DXVECTOR2 vSize;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L271) **field_declaration** `float fAlpha;`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L272) **field_declaration** `float fFallSpeed;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L274) **field_declaration** `float fWaveRate;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L276) **field_declaration** `bool bRender;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L278) **field_declaration** `D3DXVECTOR3 vFirstCreatePos;`
- [L309–335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L309-L335) **struct_specifier** `SParticleArea`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L312) **field_declaration** `D3DXVECTOR3 vMin;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L313) **field_declaration** `D3DXVECTOR3 vMax;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L314) **field_declaration** `D3DXVECTOR3 vCenter;`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L316) **field_declaration** `std::vector<SParticle> vecSnowParticle;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L317) **field_declaration** `std::vector<SParticle> vecRainParticle;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L318) **field_declaration** `std::vector<SParticle> vecLeavesParticle;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L331) **field_declaration** `void FirstCreateParticle( const SParticleData snowData, const SParticleData rainData, const SParticleData leavesData );`
- [L337–818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L337-L818) **class_specifier** `DxEffectRainPoint`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L342) **field_declaration** `const static DWORD TYPEID;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L343) **field_declaration** `const static DWORD VERSION;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L344) **field_declaration** `const static DWORD FLAG;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L345) **field_declaration** `const static char NAME[];`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L350) **field_declaration** `virtual const char* GetName ();`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L352) **field_declaration** `virtual void GetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer );`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L353) **field_declaration** `virtual void SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer );`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L358) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSB_Effect;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L359) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSB_Snow;`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L360) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSB_Leaves;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L361) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSB_Ground;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L362) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSB_Effect_SAVE;`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L363) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSB_Snow_SAVE;`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L364) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSB_Leaves_SAVE;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L365) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSB_Ground_SAVE;`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L367) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSB_FireFly;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L368) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSB_FireFly_SAVE;`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L377) **field_declaration** `RAINPOINT_PROPERTY m_Property;`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L382) **field_declaration** `float m_fRainRate;`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L384) **field_declaration** `float m_fSnowSize;`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L385) **field_declaration** `float m_fLeavesSize;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L386) **field_declaration** `float m_fLeavesSpeed;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L387) **field_declaration** `float m_fGroundSize;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L389) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L390) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L392) **field_declaration** `bool m_bNewRainEffect;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L394) **field_declaration** `SParticleData m_SnowParticleData;`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L395) **field_declaration** `SParticleData m_RainParticleData;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L396) **field_declaration** `SParticleData m_LeavesParticleData;`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L398) **field_declaration** `char m_szRainTex[MAX_PATH];`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L399) **field_declaration** `char m_szCircleTex[MAX_PATH];`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L400) **field_declaration** `char m_szRainDropTex[MAX_PATH];`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L401) **field_declaration** `char m_szSnowTex[MAX_PATH];`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L402) **field_declaration** `char m_szLeavesTex[MAX_PATH];`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L404) **field_declaration** `char m_szGroundTex[MAX_PATH];`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L405) **field_declaration** `char m_szRain_GTex[MAX_PATH];`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L406) **field_declaration** `char m_szSnow_GTex[MAX_PATH];`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L418) **field_declaration** `float m_fRainSize;`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L420) **field_declaration** `LPDIRECT3DTEXTUREQ m_pRainTex;`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L421) **field_declaration** `LPDIRECT3DTEXTUREQ m_pCircleTex;`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L422) **field_declaration** `LPDIRECT3DTEXTUREQ m_pRainDropTex;`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L423) **field_declaration** `LPDIRECT3DTEXTUREQ m_pddsSnowTex;`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L424) **field_declaration** `LPDIRECT3DTEXTUREQ m_pddsLeavesTex;`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L426) **field_declaration** `LPDIRECT3DTEXTUREQ m_pGroundTex;`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L427) **field_declaration** `LPDIRECT3DTEXTUREQ m_pRain_GTex;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L428) **field_declaration** `LPDIRECT3DTEXTUREQ m_pSnow_GTex;`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L429) **field_declaration** `LPDIRECT3DTEXTUREQ m_pFireFlyTex;`
- [L431–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L431-L437) **struct_specifier** `VERTEX`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L433) **field_declaration** `D3DXVECTOR3 p;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L434) **field_declaration** `D3DXVECTOR3 n;`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L435) **field_declaration** `D3DXVECTOR2 t;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L436) **field_declaration** `static const DWORD FVF;`
- [L439–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L439-L446) **struct_specifier** `D3DVERTEX`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L441) **field_declaration** `D3DXVECTOR3 vPos;`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L442) **field_declaration** `D3DCOLOR Diffuse;`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L443) **field_declaration** `D3DXVECTOR2 vTex;`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L445) **field_declaration** `static const DWORD FVF;`
- [L448–458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L448-L458) **struct_specifier** `RAINVERTEX`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L450) **field_declaration** `D3DXVECTOR3 vPos;`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L451) **field_declaration** `D3DXVECTOR3 vDirect;`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L452) **field_declaration** `float fHeight;`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L453) **field_declaration** `float fSize;`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L454) **field_declaration** `float fAlpha;`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L455) **field_declaration** `float fRandom;`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L456) **field_declaration** `float fLoopSum;`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L457) **field_declaration** `BOOL bRainDrop;`
- [L460–467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L460-L467) **struct_specifier** `SNOWVERTEX`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L462) **field_declaration** `D3DXVECTOR3 vPos;`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L463) **field_declaration** `D3DXVECTOR3 vDirection;`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L464) **field_declaration** `float fSize;`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L465) **field_declaration** `float fRandom;`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L466) **field_declaration** `float fLoopSum;`
- [L469–478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L469-L478) **struct_specifier** `LEAVESVERTEX`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L471) **field_declaration** `D3DXVECTOR3 vPos;`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L472) **field_declaration** `D3DXVECTOR3 vDirection;`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L473) **field_declaration** `D3DXVECTOR2 vWindPos;`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L474) **field_declaration** `float fSize;`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L475) **field_declaration** `float fRandom;`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L476) **field_declaration** `float fLoopSum;`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L477) **field_declaration** `float fRotate;`
- [L480–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L480-L494) **struct_specifier** `FIREFLY`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L482) **field_declaration** `D3DXVECTOR3 vPos;`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L483) **field_declaration** `D3DXVECTOR3 vDirect;`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L484) **field_declaration** `float fSpeed;`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L485) **field_declaration** `float fLife;`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L486) **field_declaration** `float fLifeEnd;`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L487) **field_declaration** `BOOL bChangeUSE;`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L488) **field_declaration** `float fSize;`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L489) **field_declaration** `D3DXVECTOR4 vColor;`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L490) **field_declaration** `FIREFLY* pNext;`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L492) **declaration** `FIREFLY();`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L493) **declaration** `~FIREFLY();`
- [L496–500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L496-L500) **struct_specifier** `FIREFLYORIGINAL`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L498) **field_declaration** `float fCurTime;`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L499) **field_declaration** `float fEndTime;`
- [L502–508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L502-L508) **struct_specifier** `RAINRENDER`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L504) **field_declaration** `D3DXVECTOR3 vPos;`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L505) **field_declaration** `D3DCOLOR cColor;`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L506) **field_declaration** `D3DXVECTOR2 vTex;`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L507) **field_declaration** `const static DWORD FVF;`
- [L510–515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L510-L515) **struct_specifier** `SNOWRENDER`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L512) **field_declaration** `D3DXVECTOR3 vPos;`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L513) **field_declaration** `D3DXVECTOR2 vTex;`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L514) **field_declaration** `const static DWORD FVF;`
- [L517–523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L517-L523) **struct_specifier** `LEAVESRENDER`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L519) **field_declaration** `D3DXVECTOR3 vPos;`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L520) **field_declaration** `D3DXVECTOR3 vNor;`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L521) **field_declaration** `D3DXVECTOR2 vTex;`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L522) **field_declaration** `const static DWORD FVF;`
- [L525–529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L525-L529) **struct_specifier** `POSITIONBOOL`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L527) **field_declaration** `D3DXVECTOR3 vPos;`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L528) **field_declaration** `BOOL bUse;`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L531) **field_declaration** `POSITIONBOOL* m_pVertexArray;`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L532) **field_declaration** `DWORD m_dwFaces;`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L534) **field_declaration** `DxFrame *m_pframeCur;`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L537) **field_declaration** `static const float RAINTIME;`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L538) **field_declaration** `static const float RAINDROP_S;`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L539) **field_declaration** `static const float SNOWTIME;`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L540) **field_declaration** `static const float SNOWTIMEUP;`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L541) **field_declaration** `static const float SNOWTIMEDOWN;`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L542) **field_declaration** `static const float SNOWTIMEALPHA;`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L543) **field_declaration** `static const float LEAVESTIME;`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L544) **field_declaration** `static const float LEAVESTIMEUP;`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L545) **field_declaration** `static const float LEAVESTIMEDOWN;`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L546) **field_declaration** `static const float LEAVESTIMEALPHA;`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L548) **field_declaration** `static const float SEPARATELENGTH;`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L549) **field_declaration** `static const DWORD MAX_OBJECT;`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L550) **field_declaration** `static const DWORD MAX_OBJECT_LEAVES;`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L552) **field_declaration** `static LPDIRECT3DVERTEXBUFFERQ m_pVB;`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L553) **field_declaration** `static LPDIRECT3DVERTEXBUFFERQ m_pColorVB_1;`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L554) **field_declaration** `static LPDIRECT3DVERTEXBUFFERQ m_pColorVB_2;`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L555) **field_declaration** `static LPDIRECT3DVERTEXBUFFERQ m_pLeavesVB;`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L556) **field_declaration** `static LPDIRECT3DINDEXBUFFERQ m_pIB;`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L557) **field_declaration** `static LPDIRECT3DVERTEXBUFFERQ m_pNewSnowVB;`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L558) **field_declaration** `static LPDIRECT3DVERTEXBUFFERQ m_pNewLeavesVB;`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L560) **type_definition** `typedef CMemPool<FIREFLY> FIREFLYPOOL;`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L561) **field_declaration** `static FIREFLYPOOL* m_pFireFlyPool;`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L562) **field_declaration** `static FIREFLY* m_pFireFlyHead;`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L563) **field_declaration** `static D3DVERTEX* m_pFireFlyArray;`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L564) **field_declaration** `static DWORD m_dwFireFlyCount;`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L565) **field_declaration** `static const DWORD MAX_FIREFLY;`
- [L568–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L568-L610) **class_specifier** `CNEWRAINDATA`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L571) **field_declaration** `static float fElapsedTime;`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L572) **field_declaration** `static DWORD dwFlag;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L575) **field_declaration** `LPDIRECT3DTEXTUREQ pRainTex;`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L576) **field_declaration** `LPDIRECT3DTEXTUREQ pCircleTex;`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L577) **field_declaration** `LPDIRECT3DTEXTUREQ pRainDropTex;`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L578) **field_declaration** `LPDIRECT3DTEXTUREQ pSnowTex;`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L579) **field_declaration** `LPDIRECT3DTEXTUREQ pLeavesTex;`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L581) **field_declaration** `LPDIRECT3DTEXTUREQ pGroundTex;`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L582) **field_declaration** `LPDIRECT3DTEXTUREQ pRain_GTex;`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L583) **field_declaration** `LPDIRECT3DTEXTUREQ pSnow_GTex;`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L586) **field_declaration** `std::vector<SParticleArea> vecParticleArea;`
- [L593–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L593-L594) **field_declaration** `void CreateParticleArea( D3DXVECTOR3 vMin, D3DXVECTOR3 vMax, D3DXVECTOR3 vCenter, SParticleData SnowParticleData, SParticleData RainParticleData, SParticleData LeavesParticleData );`
- [L596–598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L596-L598) **field_declaration** `void SetTexture ( LPDIRECT3DTEXTUREQ _pRainTex, LPDIRECT3DTEXTUREQ _pCircleTex, LPDIRECT3DTEXTUREQ _pRainDropTex, LPDIRECT3DTEXTUREQ _pSnowTex, LPDIRECT3DTEXTUREQ _pLeavesTex, LPDIRECT3DTEXTUREQ _pGroundTex, LPDIRECT3DTEXTUREQ _pRain_GTex, LPDIRECT3DTEXTUREQ _pSnow_GTex );`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L600) **field_declaration** `void NewRender( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L602) **field_declaration** `bool UpdateNewSnow( SParticleArea &partArea );`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L603) **field_declaration** `bool UpdateNewRain( SParticleArea &partArea );`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L604) **field_declaration** `bool UpdateNewLeaves( SParticleArea &partArea );`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L605) **field_declaration** `void RenderNewSnow( SParticleArea &partArea, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L606) **field_declaration** `void RenderNewRain( SParticleArea &partArea, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L607) **field_declaration** `void RenderNewLeaves( SParticleArea &partArea, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L611–746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L611-L746) **class_specifier** `SEPERATEOBJ`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L614) **field_declaration** `float fTime;`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L615) **field_declaration** `static float fElapsedTime03;`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L616) **field_declaration** `static float m_fElapsedTime;`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L617) **field_declaration** `static DWORD dwFlag;`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L618) **field_declaration** `static float fRainSize;`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L619) **field_declaration** `static float fSnowSize;`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L620) **field_declaration** `static float fLeavesSize;`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L621) **field_declaration** `static float fLeavesSpeed;`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L624) **field_declaration** `LPDIRECT3DTEXTUREQ pRainTex;`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L625) **field_declaration** `LPDIRECT3DTEXTUREQ pCircleTex;`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L626) **field_declaration** `LPDIRECT3DTEXTUREQ pRainDropTex;`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L627) **field_declaration** `LPDIRECT3DTEXTUREQ pSnowTex;`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L628) **field_declaration** `LPDIRECT3DTEXTUREQ pLeavesTex;`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L630) **field_declaration** `LPDIRECT3DTEXTUREQ pGroundTex;`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L631) **field_declaration** `LPDIRECT3DTEXTUREQ pRain_GTex;`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L632) **field_declaration** `LPDIRECT3DTEXTUREQ pSnow_GTex;`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L635) **field_declaration** `DWORD dwFaces;`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L636) **field_declaration** `DWORD dwGroundFaces;`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L637) **field_declaration** `D3DXVECTOR3 vMax, vMin, vCenter;`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L638) **field_declaration** `D3DXVECTOR3* pVertexArray;`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L639) **field_declaration** `RAINVERTEX* pRainArray;`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L640) **field_declaration** `SNOWVERTEX* pSnowArray;`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L641) **field_declaration** `LEAVESVERTEX* pLeavesArray;`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L642) **field_declaration** `FIREFLYORIGINAL* pFireFlyArray;`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L646) **field_declaration** `SEPERATEOBJ* pNext;`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L684) **field_declaration** `HRESULT CreateSeperateVB ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L686–688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L686-L688) **field_declaration** `void SetTexture ( LPDIRECT3DTEXTUREQ _pRainTex, LPDIRECT3DTEXTUREQ _pCircleTex, LPDIRECT3DTEXTUREQ _pRainDropTex, LPDIRECT3DTEXTUREQ _pSnowTex, LPDIRECT3DTEXTUREQ _pLeavesTex, LPDIRECT3DTEXTUREQ _pGroundTex, LPDIRECT3DTEXTUREQ _pRain_GTex, LPDIRECT3DTEXTUREQ _pSnow_GTex );`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L690) **field_declaration** `void UpdateRain ( float fElapsedTime, float fAngle, DWORD dwRenderFaces );`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L691) **field_declaration** `void UpdateParticle ( float fElapsedTime, DWORD dwRenderFaces );`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L692) **field_declaration** `void UpdateLeaves ( float fElapsedTime, DWORD dwRenderFaces );`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L696) **field_declaration** `void CreateFireFly( const D3DXVECTOR3& vSrcPos );`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L698) **field_declaration** `float GetLengthRate ( D3DXVECTOR3 &vLookat );`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L736) **field_declaration** `void Save( CSerialFile &SFile );`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L737) **field_declaration** `void Load( CSerialFile &SFile, DWORD version );`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L740) **field_declaration** `HRESULT RenderRain ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L741) **field_declaration** `HRESULT RenderSnow ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L742) **field_declaration** `HRESULT RenderLeaves ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L743) **field_declaration** `void RenderFireFly( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L745) **field_declaration** `HRESULT RenderGround ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L750) **field_declaration** `D3DXMATRIX m_matWorld;`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L751) **field_declaration** `D3DXMATRIX m_matFrameComb;`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L752) **field_declaration** `SEPERATEOBJ* m_pSeperateList;`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L753) **field_declaration** `OBJAABBNode* m_pSeperateTree;`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L754) **field_declaration** `CNEWRAINDATA m_NewRainData;`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L757) **field_declaration** `static HRESULT CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L758) **field_declaration** `static HRESULT ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L760) **field_declaration** `static void CreateDevice_FireFly( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L761) **field_declaration** `static void ReleaseDevice_FireFly( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L764) **field_declaration** `HRESULT AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L767) **field_declaration** `HRESULT AdaptToDxFrame ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L769) **field_declaration** `HRESULT AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L774) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L775) **field_declaration** `virtual HRESULT DeleteDeviceObjects ();`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L778) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L779) **field_declaration** `HRESULT Render ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L784) **field_declaration** `void PutSleepFireFly( FIREFLY* pFireFlys );`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L785) **field_declaration** `void PutSleepFireFlys( FIREFLY* pFireFlys );`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L786) **field_declaration** `void FrameMoveFireFly( float fElapsedTime );`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L787) **field_declaration** `void RenderFireFly( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L790) **field_declaration** `HRESULT MakeEffRainMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs );`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L791) **field_declaration** `float CalcSurfaceArea(VERTEX* pFV[3]);`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L794) **field_declaration** `void SeparateVB ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 vMax, D3DXVECTOR3 vMin, float fDistance );`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L795) **field_declaration** `void FindPoint ( SEPERATEOBJ* pCur, D3DXVECTOR3 vMax, D3DXVECTOR3 vMin );`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L796) **field_declaration** `void SetSeperateTexture ();`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L798) **field_declaration** `HRESULT SetBoundBox ( LPD3DXMESH pMesh, D3DXMATRIX *matWorld );`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L801) **declaration** `DxEffectRainPoint();`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L802) **declaration** `virtual ~DxEffectRainPoint();`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L806) **field_declaration** `virtual void GetAABBSize( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin );`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L807) **field_declaration** `virtual BOOL IsDetectDivision( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin );`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L810) **field_declaration** `virtual void SaveBuffer ( CSerialFile &SFile );`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L811) **field_declaration** `virtual void LoadBufferSet ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L812) **field_declaration** `virtual void LoadBuffer ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L817) **field_declaration** `virtual HRESULT CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice );`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L5) `#if !defined(AFX_DXEFFECTRAINPOINT_H__INCLUDED_)`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L6) `#define AFX_DXEFFECTRAINPOINT_H__INCLUDED_`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L8) `#if _MSC_VER > 1000`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L10) `#endif`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L20) `#define PLAY_RAIN 0x001`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L21) `#define PLAY_SNOW 0x002`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L22) `#define PLAY_LEAVES 0x004`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L820) `#endif`

## Function list
- [L66–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L66-L72) `RAINPOINT_PROPERTY_100()` → [`RAINPOINT_PROPERTY_100`](../../../symbols/4b.md#sym-4b1fe75b08a59de4ee8f3e46a2eb0208e62f3b99)
- [L99–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L99-L105) `RAINPOINT_PROPERTY_101()` → [`RAINPOINT_PROPERTY_101`](../../../symbols/fc.md#sym-fce638d17d8fb1ec0e1cc0d3879e9c3dc41ba5e4)
- [L136–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L136-L142) `RAINPOINT_PROPERTY_102()` → [`RAINPOINT_PROPERTY_102`](../../../symbols/27.md#sym-2776bee53f9f2d4b8082c6d75b38d5e475c83595)
- [L167–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L167-L185) `RAINPOINT_PROPERTY_105::RAINPOINT_PROPERTY_105 () : m_fRainRate(3.f), m_fSnowSize(0.25f), // 눈 크기 m_fLeavesSize(0.25f), // 낙엽 크기 m_fLeavesSpeed(5.f), m_fGroundSize(10.f), m_vMax(0.f,0.f,0.f), m_vMin(0.f,0.f,0.f)` → [`RAINPOINT_PROPERTY_105`](../../../symbols/ce.md#sym-ce227c314508e497404272044e262ccefd9e670b)
- [L196–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L196-L198) `SParticleData()` → [`SParticleData`](../../../symbols/c0.md#sym-c057f3a81d748aed80fecdc1905ac134aaaa95b8)
- [L200–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L200-L207) `SParticleData( int count, float fmindisappear, float fmaxdisappear, float fminfallspeed, float fmaxfallspeed )` → [`SParticleData`](../../../symbols/c0.md#sym-c057f3a81d748aed80fecdc1905ac134aaaa95b8)
- [L238–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L238-L262) `RAINPOINT_PROPERTY::RAINPOINT_PROPERTY () : m_fRainRate(3.f), m_fSnowSize(0.25f), // 눈 크기 m_fLeavesSize(0.25f), // 낙엽 크기 m_fLeavesSpeed(5.f), m_fGroundSize(10.f), m_vMax(0.f,0.f,0.f), m_vMin(0.f,0.f,0.f), m_SnowParticleData( 40, -10.0f, -7.0f, 5.0f, 10.0f ), m_RainParticleData( 20, -15.0f, -14.0f, 6.0f, 11.0f ), m_LeavesParticleData( 20, -10.0f, -7.0f, 12.0f, 18.0f ), m_bNewRainEffect( FALSE )` → [`RAINPOINT_PROPERTY`](../../../symbols/24.md#sym-2455ca05e47345736222c6bd548f76a82d6bd78a)
- [L280–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L280-L292) `SParticle() : vDir(0.0f,0.0f,0.0f), vPos(0.0f,0.0f,0.0f), fDisappearYPos(0.0f), vSize(1.0f,1.0f), fAlpha(1.0f), fFallSpeed(0.0f), fWaveRate( 0.0f ), vFirstCreatePos(0.0f,0.0f,0.0f)` → [`SParticle`](../../../symbols/70.md#sym-70ca698c93a7ebb5f4923a33a92ab485422e11cb)
- [L294–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L294-L306) `void CreateParticle( D3DXVECTOR3 vInputDir, D3DXVECTOR3 vInputPos, float fInputDisappearYPos, float fInputFallSpeed, float fInputWaveRate, D3DXVECTOR3 vInputFirstCreatePos = D3DXVECTOR3( 0.0f, 0.0f, 0.0f ) )` → [`CreateParticle`](../../../symbols/6c.md#sym-6cd1c9fecf3aec0f72e19a1ab44a1c31f77703bf)
- [L320–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L320-L328) `SParticleArea() : vMin(0.0f,0.0f,0.0f), vMax(0.0f,0.0f,0.0f), vCenter(0.0f,0.0f,0.0f)` → [`SParticleArea`](../../../symbols/89.md#sym-89fee21734ee5c798a38c744f38efe34f9c75a4a)
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L348) `virtual DWORD GetTypeID ()` → [`GetTypeID`](../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L349) `virtual DWORD GetFlag ()` → [`GetFlag`](../../../symbols/f5.md#sym-f576cd270458ab637742f67325fc1ed7b9255fb2)
- [L411–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L411-L414) `void SetProperty ( RAINPOINT_PROPERTY& Property )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L415) `RAINPOINT_PROPERTY& GetProperty ()` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L588–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L588-L591) `CNEWRAINDATA()` → [`CNEWRAINDATA`](../../../symbols/1d.md#sym-1dd13f51f980d4746c780a45e407bdb0ff6bf26b)
- [L651–672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L651-L672) `SEPERATEOBJ () : fTime(0.f), dwFaces(0), dwGroundFaces(0), vMax(0,0,0), vMin(0,0,0), pVertexArray(NULL), pRainArray(NULL), pSnowArray(NULL), pLeavesArray(NULL), pFireFlyArray(NULL), pRainTex(NULL), pCircleTex(NULL), pRainDropTex(NULL), pSnowTex(NULL), pLeavesTex(NULL), pGroundTex(NULL), pRain_GTex(NULL), pSnow_GTex(NULL), pNext(0)` → [`SEPERATEOBJ`](../../../symbols/d4.md#sym-d4ba05f7517b065f0e84d55c414a31f8f2df4918)
- [L674–682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L674-L682) `~SEPERATEOBJ ()` → [`~SEPERATEOBJ`](../../../symbols/7b.md#sym-7b23af6ca41337408ac6f71d012a1e5745d90ab8)
- [L700–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L700-L703) `virtual void GetAABBSize ( D3DXVECTOR3 &_vMax, D3DXVECTOR3 &_vMin )` → [`GetAABBSize`](../../../symbols/89.md#sym-8957c64d8b540f246f788b13ea31481167306ef6)
- [L705–708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L705-L708) `virtual BOOL IsDetectDivision ( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )` → [`IsDetectDivision`](../../../symbols/2d.md#sym-2d006c0c2da7b27b8fd5feb142463cbc1b79c503)
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L710) `virtual OBJAABB* GetNext ()` → [`GetNext`](../../../symbols/29.md#sym-2978b3aecbb61edf38df141820e36ba96a5c8b88)
- [L712–733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L712-L733) `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)

### RAINPOINT_PROPERTY_100 — [L66–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L66-L72)

`RAINPOINT_PROPERTY_100()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L68) **binary_expression** `sizeof(char)*MAX_PATH`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L68) **call_expression** `memset( m_szTexture, 0, sizeof(char)*MAX_PATH )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L68) **sizeof_expression** `sizeof(char)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L69) **binary_expression** `sizeof(char)*MAX_PATH`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L69) **call_expression** `memset( m_szTexture2, 0, sizeof(char)*MAX_PATH )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L69) **sizeof_expression** `sizeof(char)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L70) **binary_expression** `sizeof(char)*MAX_PATH`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L70) **call_expression** `memset( m_szTexture3, 0, sizeof(char)*MAX_PATH )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L70) **sizeof_expression** `sizeof(char)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L71) **binary_expression** `sizeof(char)*MAX_PATH`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L71) **call_expression** `memset( m_szTexture4, 0, sizeof(char)*MAX_PATH )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L71) **sizeof_expression** `sizeof(char)`

### RAINPOINT_PROPERTY_101 — [L99–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L99-L105)

`RAINPOINT_PROPERTY_101()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L101) **binary_expression** `sizeof(char)*MAX_PATH`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L101) **call_expression** `memset( m_szRainTex, 0, sizeof(char)*MAX_PATH )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L101) **sizeof_expression** `sizeof(char)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L102) **binary_expression** `sizeof(char)*MAX_PATH`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L102) **call_expression** `memset( m_szRainTexZ, 0, sizeof(char)*MAX_PATH )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L102) **sizeof_expression** `sizeof(char)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L103) **binary_expression** `sizeof(char)*MAX_PATH`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L103) **call_expression** `memset( m_szSnowTex, 0, sizeof(char)*MAX_PATH )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L103) **sizeof_expression** `sizeof(char)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L104) **binary_expression** `sizeof(char)*MAX_PATH`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L104) **call_expression** `memset( m_szLeavesTex, 0, sizeof(char)*MAX_PATH )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L104) **sizeof_expression** `sizeof(char)`

### RAINPOINT_PROPERTY_102 — [L136–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L136-L142)

`RAINPOINT_PROPERTY_102()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L138) **binary_expression** `sizeof(char)*MAX_PATH`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L138) **call_expression** `memset( m_szRainTex, 0, sizeof(char)*MAX_PATH )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L138) **sizeof_expression** `sizeof(char)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L139) **binary_expression** `sizeof(char)*MAX_PATH`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L139) **call_expression** `memset( m_szRainTexZ, 0, sizeof(char)*MAX_PATH )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L139) **sizeof_expression** `sizeof(char)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L140) **binary_expression** `sizeof(char)*MAX_PATH`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L140) **call_expression** `memset( m_szSnowTex, 0, sizeof(char)*MAX_PATH )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L140) **sizeof_expression** `sizeof(char)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L141) **binary_expression** `sizeof(char)*MAX_PATH`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L141) **call_expression** `memset( m_szLeavesTex, 0, sizeof(char)*MAX_PATH )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L141) **sizeof_expression** `sizeof(char)`

### RAINPOINT_PROPERTY_105::RAINPOINT_PROPERTY_105 — [L167–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L167-L185)

`RAINPOINT_PROPERTY_105::RAINPOINT_PROPERTY_105 () : m_fRainRate(3.f), m_fSnowSize(0.25f), // 눈 크기 m_fLeavesSize(0.25f), // 낙엽 크기 m_fLeavesSpeed(5.f), m_fGroundSize(10.f), m_vMax(0.f,0.f,0.f), m_vMin(0.f,0.f,0.f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L176) **call_expression** `StringCchCopy( m_szRainTex, MAX_PATH, "<string>" )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L177) **call_expression** `StringCchCopy( m_szCircleTex, MAX_PATH, "<string>" )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L178) **call_expression** `StringCchCopy( m_szRainDropTex, MAX_PATH, "<string>" )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L179) **call_expression** `StringCchCopy( m_szSnowTex, MAX_PATH, "<string>" )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L180) **call_expression** `StringCchCopy( m_szLeavesTex, MAX_PATH, "<string>" )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L182) **call_expression** `StringCchCopy( m_szGroundTex, MAX_PATH, "<string>" )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L183) **call_expression** `StringCchCopy( m_szRain_GTex, MAX_PATH, "<string>" )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L184) **call_expression** `StringCchCopy( m_szSnow_GTex, MAX_PATH, "<string>" )`

### SParticleData — [L196–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L196-L198)

`SParticleData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SParticleData — [L200–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L200-L207)

`SParticleData( int count, float fmindisappear, float fmaxdisappear, float fminfallspeed, float fmaxfallspeed )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L202) **assignment_expression** `Count = count`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L203) **assignment_expression** `fMinDisappear = fmindisappear`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L204) **assignment_expression** `fMaxDisappear = fmaxdisappear`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L205) **assignment_expression** `fMinFallSpeed = fminfallspeed`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L206) **assignment_expression** `fMaxFallSpeed = fmaxfallspeed`

### RAINPOINT_PROPERTY::RAINPOINT_PROPERTY — [L238–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L238-L262)

`RAINPOINT_PROPERTY::RAINPOINT_PROPERTY () : m_fRainRate(3.f), m_fSnowSize(0.25f), // 눈 크기 m_fLeavesSize(0.25f), // 낙엽 크기 m_fLeavesSpeed(5.f), m_fGroundSize(10.f), m_vMax(0.f,0.f,0.f), m_vMin(0.f,0.f,0.f), m_SnowParticleData( 40, -10.0f, -7.0f, 5.0f, 10.0f ), m_RainParticleData( 20, -15.0f, -14.0f, 6.0f, 11.0f ), m_LeavesParticleData( 20, -10.0f, -7.0f, 12.0f, 18.0f ), m_bNewRainEffect( FALSE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L253) **call_expression** `StringCchCopy( m_szRainTex, MAX_PATH, "<string>" )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L254) **call_expression** `StringCchCopy( m_szCircleTex, MAX_PATH, "<string>" )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L255) **call_expression** `StringCchCopy( m_szRainDropTex, MAX_PATH, "<string>" )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L256) **call_expression** `StringCchCopy( m_szSnowTex, MAX_PATH, "<string>" )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L257) **call_expression** `StringCchCopy( m_szLeavesTex, MAX_PATH, "<string>" )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L259) **call_expression** `StringCchCopy( m_szGroundTex, MAX_PATH, "<string>" )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L260) **call_expression** `StringCchCopy( m_szRain_GTex, MAX_PATH, "<string>" )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L261) **call_expression** `StringCchCopy( m_szSnow_GTex, MAX_PATH, "<string>" )`

### SParticle — [L280–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L280-L292)

`SParticle() : vDir(0.0f,0.0f,0.0f), vPos(0.0f,0.0f,0.0f), fDisappearYPos(0.0f), vSize(1.0f,1.0f), fAlpha(1.0f), fFallSpeed(0.0f), fWaveRate( 0.0f ), vFirstCreatePos(0.0f,0.0f,0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CreateParticle — [L294–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L294-L306)

`void CreateParticle( D3DXVECTOR3 vInputDir, D3DXVECTOR3 vInputPos, float fInputDisappearYPos, float fInputFallSpeed, float fInputWaveRate, D3DXVECTOR3 vInputFirstCreatePos = D3DXVECTOR3( 0.0f, 0.0f, 0.0f ) )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L295) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L297) **assignment_expression** `vDir = vInputDir`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L298) **assignment_expression** `vPos = vInputPos`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L299) **assignment_expression** `fWaveRate = fInputWaveRate`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L300) **assignment_expression** `fDisappearYPos = fInputDisappearYPos`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L301) **assignment_expression** `fFallSpeed = fInputFallSpeed`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L302) **binary_expression** `vInputFirstCreatePos.x != 0.0f`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L302) **if_statement** `if( vInputFirstCreatePos.x != 0.0f \|\| vInputFirstCreatePos.y != 0.0f \|\| vInputFirstCreatePos.z != 0.0f )`
- [L302–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L302-L303) **binary_expression** `vInputFirstCreatePos.x != 0.0f \|\| vInputFirstCreatePos.y != 0.0f`
- [L302–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L302-L304) **binary_expression** `vInputFirstCreatePos.x != 0.0f \|\| vInputFirstCreatePos.y != 0.0f \|\| vInputFirstCreatePos.z != 0.0f`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L303) **binary_expression** `vInputFirstCreatePos.y != 0.0f`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L304) **binary_expression** `vInputFirstCreatePos.z != 0.0f`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L305) **assignment_expression** `vFirstCreatePos = vInputFirstCreatePos`

### SParticleArea — [L320–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L320-L328)

`SParticleArea() : vMin(0.0f,0.0f,0.0f), vMax(0.0f,0.0f,0.0f), vCenter(0.0f,0.0f,0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L325) **call_expression** `vecSnowParticle.clear()`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L326) **call_expression** `vecRainParticle.clear()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L327) **call_expression** `vecLeavesParticle.clear()`

### GetTypeID — [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L348)

`virtual DWORD GetTypeID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L348) **return_statement** `return TYPEID;`

### GetFlag — [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L349)

`virtual DWORD GetFlag ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L349) **return_statement** `return FLAG;`

### SetProperty — [L411–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L411-L414)

`void SetProperty ( RAINPOINT_PROPERTY& Property )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L413) **assignment_expression** `m_Property = Property`

### GetProperty — [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L415)

`RAINPOINT_PROPERTY& GetProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L415) **return_statement** `return m_Property;`

### CNEWRAINDATA — [L588–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L588-L591)

`CNEWRAINDATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L590) **call_expression** `vecParticleArea.clear()`

### SEPERATEOBJ — [L651–672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L651-L672)

`SEPERATEOBJ () : fTime(0.f), dwFaces(0), dwGroundFaces(0), vMax(0,0,0), vMin(0,0,0), pVertexArray(NULL), pRainArray(NULL), pSnowArray(NULL), pLeavesArray(NULL), pFireFlyArray(NULL), pRainTex(NULL), pCircleTex(NULL), pRainDropTex(NULL), pSnowTex(NULL), pLeavesTex(NULL), pGroundTex(NULL), pRain_GTex(NULL), pSnow_GTex(NULL), pNext(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~SEPERATEOBJ — [L674–682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L674-L682)

`~SEPERATEOBJ ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L676) **call_expression** `SAFE_DELETE_ARRAY ( pVertexArray )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L677) **call_expression** `SAFE_DELETE_ARRAY ( pRainArray )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L678) **call_expression** `SAFE_DELETE_ARRAY ( pSnowArray )`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L679) **call_expression** `SAFE_DELETE_ARRAY ( pLeavesArray )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L680) **call_expression** `SAFE_DELETE_ARRAY ( pFireFlyArray )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L681) **call_expression** `SAFE_DELETE(pNext)`

### GetAABBSize — [L700–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L700-L703)

`virtual void GetAABBSize ( D3DXVECTOR3 &_vMax, D3DXVECTOR3 &_vMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L702) **assignment_expression** `_vMax = vMax`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L702) **assignment_expression** `_vMin = vMin`

### IsDetectDivision — [L705–708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L705-L708)

`virtual BOOL IsDetectDivision ( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L707) **binary_expression** `(vMax+vMin)/2`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L707) **binary_expression** `vMax+vMin`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L707) **call_expression** `COLLISION::IsWithInPoint ( vDivMax, vDivMin, (vMax+vMin)/2 )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L707) **return_statement** `return COLLISION::IsWithInPoint ( vDivMax, vDivMin, (vMax+vMin)/2 );`

### GetNext — [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L710)

`virtual OBJAABB* GetNext ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L710) **return_statement** `return pNext;`

### Render — [L712–733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L712-L733)

`virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L714) **assignment_expression** `fTime += m_fElapsedTime`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L716) **call_expression** `RenderGround ( pd3dDevice, pCV )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L719) **binary_expression** `dwFlag & PLAY_LEAVES`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L719) **call_expression** `RenderLeaves ( pd3dDevice, pCV )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L719) **if_statement** `if ( dwFlag & PLAY_LEAVES )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L721) **binary_expression** `PLAY_RAIN \| PLAY_SNOW`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L721) **binary_expression** `dwFlag & (PLAY_RAIN \| PLAY_SNOW)`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L721) **if_statement** `if( dwFlag & (PLAY_RAIN \| PLAY_SNOW) )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L723) **binary_expression** `dwFlag & PLAY_RAIN`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L723) **call_expression** `RenderRain ( pd3dDevice, pCV )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L723) **if_statement** `if ( dwFlag & PLAY_RAIN )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L724) **binary_expression** `dwFlag & PLAY_SNOW`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L724) **call_expression** `RenderSnow ( pd3dDevice, pCV )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L724) **if_statement** `if ( dwFlag & PLAY_SNOW )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L728) **call_expression** `RenderFireFly( pd3dDevice, pCV )`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L732) **return_statement** `return S_OK;`

## Global, member initializer and inline expression evidence
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L5) **unary_expression** `!defined(AFX_DXEFFECTRAINPOINT_H__INCLUDED_)`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L8) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L295)
- [`IsWithInPoint`](../../../symbols/64.md#sym-6495633a2e0868b760cdc675032dbcde11dd88c1): [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L707)
- [`RenderFireFly`](../../../symbols/e5.md#sym-e5005838395c4da9a0716258256c9f566e52f400): [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L728)
- [`RenderGround`](../../../symbols/8c.md#sym-8c83a32d38db0f14871f9e6302633db9d761c8e0): [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L716)
- [`RenderLeaves`](../../../symbols/a5.md#sym-a5cdd432d9a53ba41a9c15b70b5574132e5be907): [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L719)
- [`RenderRain`](../../../symbols/40.md#sym-40aaa5f09ce2366b366a694d61f977977dba11d2): [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L723)
- [`RenderSnow`](../../../symbols/a6.md#sym-a6619bd0d83bce264ba4f4875fa76a7ceb68344e): [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L724)
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L681)
- [`SAFE_DELETE_ARRAY`](../../../symbols/28.md#sym-286ad9bf6f23a6016914363c7f6478364ab875e9): [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L676), [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L677), [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L678), [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L679), [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L680)
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L176), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L177), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L178), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L179), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L180), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L182), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L183), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L184), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L253), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L254), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L255), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L256), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L257), [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L259), [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L260), [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L261)
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L325), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L326), [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L327), [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L590)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L68), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L69), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L70), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L71), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L101), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L102), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L103), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L104), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L138), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L139), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L140), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L141)

## Lexical fallback (review macro or parser coverage)
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L247) `m_SnowParticleData( 40, -10.0f, -7.0f, 5.0f, 10.0f ),`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L248) `m_RainParticleData( 20, -15.0f, -14.0f, 6.0f, 11.0f ),`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L249) `m_LeavesParticleData( 20, -10.0f, -7.0f, 12.0f, 18.0f ),`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L350) `virtual const char* GetName ();`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L490) `FIREFLY* pNext;`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L531) `POSITIONBOOL* m_pVertexArray;`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L534) `DxFrame *m_pframeCur;`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L561) `static FIREFLYPOOL* m_pFireFlyPool;`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L562) `static FIREFLY* m_pFireFlyHead;`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L563) `static D3DVERTEX* m_pFireFlyArray;`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L638) `D3DXVECTOR3* pVertexArray;`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L639) `RAINVERTEX* pRainArray;`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L640) `SNOWVERTEX* pSnowArray;`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L641) `LEAVESVERTEX* pLeavesArray;`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L642) `FIREFLYORIGINAL* pFireFlyArray;`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L646) `SEPERATEOBJ* pNext;`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L712) `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV )`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L726) `else`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L740) `HRESULT RenderRain ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L741) `HRESULT RenderSnow ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L742) `HRESULT RenderLeaves ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L743) `void RenderFireFly( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L745) `HRESULT RenderGround ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L752) `SEPERATEOBJ* m_pSeperateList;`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L753) `OBJAABBNode* m_pSeperateTree;`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L764) `HRESULT AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L767) `HRESULT AdaptToDxFrame ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L769) `HRESULT AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L779) `HRESULT Render ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan );`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L784) `void PutSleepFireFly( FIREFLY* pFireFlys );`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L785) `void PutSleepFireFlys( FIREFLY* pFireFlys );`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L790) `HRESULT MakeEffRainMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs );`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L791) `float CalcSurfaceArea(VERTEX* pFV[3]);`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L795) `void FindPoint ( SEPERATEOBJ* pCur, D3DXVECTOR3 vMax, D3DXVECTOR3 vMin );`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L798) `HRESULT SetBoundBox ( LPD3DXMESH pMesh, D3DXMATRIX *matWorld );`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h#L817) `virtual HRESULT CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice );`
