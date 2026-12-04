# RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h

Source: [RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h)

- Encoding: `cp949`; lines: 449
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L2) `vector` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L4) `CMemPool.h` — basename-candidate: [RanSource/Lib_Engine/Common/CMemPool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CMemPool.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L5) `DxVertexFVF.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxVertexFVF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxVertexFVF.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L6) `DxSequenceUV.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxSequenceUV.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L7) `DxEffChar.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Char/DxEffChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffChar.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L9) `set` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L12-L13) **preproc_def** `#define BONELISTEFF_TEXNAME_SIZE 64`
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L13-L14) **preproc_def** `#define MAX_FACE 500`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L15) **struct_specifier** `EFF_PROPGROUP`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L16) **class_specifier** `DxEffSingleGroup`
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L18-L19) **preproc_def** `#define USE_REMAIN 0x0001 // 파티클을 남긴다.`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L20-L21) **preproc_def** `#define USE_RANDOMRANGE 0x0004 // 랜덤한 범위`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L21-L22) **preproc_def** `#define USE_SEQUENCE 0x0008 // 시퀀스 사용`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L22-L23) **preproc_def** `#define USE_ROTATE 0x0010 // 회전 사용`
- [L24–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L24-L47) **struct_specifier** `EFFCHAR_PROPERTY_LINE2BONEEFF_0100`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L26) **field_declaration** `DWORD m_dwFlag;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L27) **field_declaration** `DWORD m_dwOtherColor;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L28) **field_declaration** `DWORD m_dwParticlePec;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L29) **field_declaration** `DWORD m_dwColor;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L30) **field_declaration** `DWORD m_dwColor2;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L31) **field_declaration** `D3DXVECTOR2 m_vLife;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L32) **field_declaration** `D3DXVECTOR3 m_vSize;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L33) **field_declaration** `D3DXVECTOR2 m_vScaleX;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L34) **field_declaration** `D3DXVECTOR3 m_vScaleY;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L35) **field_declaration** `float m_fShake;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L36) **field_declaration** `DWORD m_dwSequenceCol;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L37) **field_declaration** `DWORD m_dwSequenceRow;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L38) **field_declaration** `float m_fCreateLength;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L39) **field_declaration** `char m_szTexture[BONELISTEFF_TEXNAME_SIZE];`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L40) **field_declaration** `char m_szTexture2[BONELISTEFF_TEXNAME_SIZE];`
- [L49–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L49-L75) **struct_specifier** `EFFCHAR_PROPERTY_LINE2BONEEFF_0101`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L51) **field_declaration** `DWORD m_dwFlag;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L52) **field_declaration** `DWORD m_dwOtherColor;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L53) **field_declaration** `DWORD m_dwParticlePec;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L54) **field_declaration** `DWORD m_dwColor;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L55) **field_declaration** `DWORD m_dwColor2;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L56) **field_declaration** `D3DXVECTOR2 m_vLife;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L57) **field_declaration** `D3DXVECTOR3 m_vSize;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L58) **field_declaration** `D3DXVECTOR2 m_vScaleX;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L59) **field_declaration** `D3DXVECTOR3 m_vScaleY;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L60) **field_declaration** `float m_fShake;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L61) **field_declaration** `DWORD m_dwSequenceCol;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L62) **field_declaration** `DWORD m_dwSequenceRow;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L63) **field_declaration** `float m_fCreateLength;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L64) **field_declaration** `CMinMax<float> m_fMinMaxDist;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L65) **field_declaration** `CMinMax<float> m_fMinMaxTexRotate;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L66) **field_declaration** `bool m_bWithCamMove;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L67) **field_declaration** `char m_szTexture[BONELISTEFF_TEXNAME_SIZE];`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L68) **field_declaration** `char m_szTexture2[BONELISTEFF_TEXNAME_SIZE];`
- [L77–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L77-L103) **struct_specifier** `EFFCHAR_PROPERTY_LINE2BONEEFF_0102`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L79) **field_declaration** `DWORD m_dwFlag;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L80) **field_declaration** `DWORD m_dwOtherColor;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L81) **field_declaration** `DWORD m_dwParticlePec;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L82) **field_declaration** `DWORD m_dwColor;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L83) **field_declaration** `DWORD m_dwColor2;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L84) **field_declaration** `DWORD m_dwSequenceCol;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L85) **field_declaration** `DWORD m_dwSequenceRow;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L86) **field_declaration** `float m_fShake;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L87) **field_declaration** `float m_fCreateLength;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L88) **field_declaration** `BOOL m_bWithCamMove;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L89) **field_declaration** `D3DXVECTOR2 m_vLife;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L90) **field_declaration** `D3DXVECTOR3 m_vSize;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L91) **field_declaration** `D3DXVECTOR2 m_vScaleX;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L92) **field_declaration** `D3DXVECTOR3 m_vScaleY;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L93) **field_declaration** `CMinMax<float> m_fMinMaxDist;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L94) **field_declaration** `CMinMax<float> m_fMinMaxTexRotate;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L95) **field_declaration** `char m_szTexture[BONELISTEFF_TEXNAME_SIZE];`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L96) **field_declaration** `char m_szTexture2[BONELISTEFF_TEXNAME_SIZE];`
- [L105–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L105-L158) **struct_specifier** `EFFCHAR_PROPERTY_LINE2BONEEFF`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L107) **field_declaration** `DWORD m_dwFlag;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L108) **field_declaration** `DWORD m_dwOtherColor;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L109) **field_declaration** `DWORD m_dwParticlePec;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L110) **field_declaration** `DWORD m_dwColor;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L111) **field_declaration** `DWORD m_dwColor2;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L112) **field_declaration** `DWORD m_dwSequenceCol;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L113) **field_declaration** `DWORD m_dwSequenceRow;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L114) **field_declaration** `float m_fShake;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L115) **field_declaration** `float m_fCreateLength;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L116) **field_declaration** `BOOL m_bWithCamMove;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L117) **field_declaration** `D3DXVECTOR2 m_vLife;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L118) **field_declaration** `D3DXVECTOR3 m_vSize;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L119) **field_declaration** `D3DXVECTOR2 m_vScaleX;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L120) **field_declaration** `D3DXVECTOR3 m_vScaleY;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L121) **field_declaration** `CMinMax<float> m_fMinMaxDist;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L122) **field_declaration** `CMinMax<float> m_fMinMaxTexRotate;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L123) **field_declaration** `char m_szTexture[BONELISTEFF_TEXNAME_SIZE];`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L124) **field_declaration** `char m_szTexture2[BONELISTEFF_TEXNAME_SIZE];`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L155) **field_declaration** `void Assign( EFFCHAR_PROPERTY_LINE2BONEEFF_0100 &sOldProperty );`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L156) **field_declaration** `void Assign( EFFCHAR_PROPERTY_LINE2BONEEFF_0101 &sOldProperty );`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L157) **field_declaration** `void Assign( EFFCHAR_PROPERTY_LINE2BONEEFF_0102 &sOldProperty );`
- [L183–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L183-L447) **class_specifier** `DxEffCharLine2BoneEff`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L186) **field_declaration** `static DWORD TYPEID;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L187) **field_declaration** `static DWORD VERSION;`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L188) **field_declaration** `static char NAME[MAX_PATH];`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L199) **field_declaration** `EFFCHAR_PROPERTY_LINE2BONEEFF m_Property;`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L204) **field_declaration** `DWORD m_dwFlag;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L205) **field_declaration** `DWORD m_dwOtherColor;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L206) **field_declaration** `DWORD m_dwParticlePec;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L207) **field_declaration** `DWORD m_dwColor;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L208) **field_declaration** `DWORD m_dwColor2;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L209) **field_declaration** `DWORD m_dwSequenceCol;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L210) **field_declaration** `DWORD m_dwSequenceRow;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L211) **field_declaration** `float m_fShake;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L212) **field_declaration** `float m_fCreateLength;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L213) **field_declaration** `BOOL m_bWithCamMove;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L214) **field_declaration** `D3DXVECTOR2 m_vLife;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L215) **field_declaration** `D3DXVECTOR3 m_vSize;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L216) **field_declaration** `D3DXVECTOR2 m_vScaleX;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L217) **field_declaration** `D3DXVECTOR3 m_vScaleY;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L218) **field_declaration** `CMinMax<float> m_fMinMaxDist;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L219) **field_declaration** `CMinMax<float> m_fMinMaxTexRotate;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L220) **field_declaration** `char m_szTexture[BONELISTEFF_TEXNAME_SIZE];`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L221) **field_declaration** `char m_szTexture2[BONELISTEFF_TEXNAME_SIZE];`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L237) **field_declaration** `static HRESULT CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L238) **field_declaration** `static HRESULT ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L241) **field_declaration** `virtual HRESULT OneTimeSceneInit ();`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L242) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L243) **field_declaration** `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L244) **field_declaration** `virtual HRESULT InvalidateDeviceObjects ();`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L245) **field_declaration** `virtual HRESULT DeleteDeviceObjects ();`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L246) **field_declaration** `virtual HRESULT FinalCleanup ();`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L249) **field_declaration** `virtual HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L250) **field_declaration** `virtual void RenderEff( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMATRIX pMatrix, const float fScale );`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L251) **field_declaration** `virtual void RenderEDIT( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMATRIX pMatrix, const float fScale );`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L256) **field_declaration** `float m_fSizeDiff;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L257) **field_declaration** `float m_fLifeDiff;`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L258) **field_declaration** `DxSequenceUV m_sSequenceUV;`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L262) **type_definition** `typedef std::set<float> SET_MAKEPARTICLE;`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L263) **type_definition** `typedef SET_MAKEPARTICLE::iterator SET_MAKEPARTICLE_ITER;`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L265) **field_declaration** `SET_MAKEPARTICLE m_setParticlePoint;`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L267) **field_declaration** `float m_fParticleADD;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L268) **field_declaration** `float m_fLengthFULL;`
- [L273–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L273-L284) **struct_specifier** `DXDATA`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L275) **field_declaration** `D3DXVECTOR3 vPos;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L276) **field_declaration** `D3DXVECTOR3 vDir;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L277) **field_declaration** `DWORD dwColorA;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L278) **field_declaration** `DWORD dwColorR;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L279) **field_declaration** `DWORD dwColorG;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L280) **field_declaration** `DWORD dwColorB;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L281) **field_declaration** `DWORD dwColorBASE;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L283) **field_declaration** `int nDiffColor[3];`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L287) **field_declaration** `DXDATA m_sPlayData;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L288) **field_declaration** `BOOL m_bEffStart;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L289) **field_declaration** `D3DXVECTOR3 m_vCharPos;`
- [L293–302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L293-L302) **struct_specifier** `BONEINF`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L295) **field_declaration** `TSTRING m_strName;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L296) **field_declaration** `DxBoneTrans* m_rBoneTran;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L304) **type_definition** `typedef std::vector<BONEINF*> VEC_BONEINF;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L305) **type_definition** `typedef VEC_BONEINF::iterator VEC_BONEINF_ITER;`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L307) **field_declaration** `VEC_BONEINF m_vecBoneINF;`
- [L311–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L311-L317) **struct_specifier** `BONELINE`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L313) **field_declaration** `DWORD m_dwBONEID[2];`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L314) **field_declaration** `float m_fLength;`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L315) **field_declaration** `float m_fLengthStart;`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L316) **field_declaration** `float m_fLengthEnd;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L318) **type_definition** `typedef std::vector<BONELINE*> VEC_BONELINE;`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L319) **type_definition** `typedef VEC_BONELINE::iterator VEC_BONELINE_ITER;`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L321) **field_declaration** `VEC_BONELINE m_vecBoneLINE;`
- [L325–386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L325-L386) **struct_specifier** `DXPARTICLE`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L327) **field_declaration** `DxBoneTrans* m_rBoneTran;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L328) **field_declaration** `D3DXMATRIX m_matLocal;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L331) **field_declaration** `float m_fLife;`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L332) **field_declaration** `D3DXVECTOR3 m_vPosOffSet;`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L335) **field_declaration** `float m_fTime;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L336) **field_declaration** `D3DXVECTOR3 m_vBasePos;`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L337) **field_declaration** `D3DXVECTOR3 m_vPos;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L338) **field_declaration** `D3DXVECTOR3 m_vPrevPos;`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L339) **field_declaration** `D3DXVECTOR3 m_vCharPosS;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L340) **field_declaration** `D3DXVECTOR3 m_vCenterToPos;`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L341) **field_declaration** `float m_fCameraCome;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L342) **field_declaration** `D3DXVECTOR3 m_vDir;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L343) **field_declaration** `float m_fSize;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L344) **field_declaration** `float m_fRotate;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L345) **field_declaration** `DWORD m_dwColor;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L346) **field_declaration** `float m_fRate;`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L347) **field_declaration** `DWORD m_dwSequenceCount;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L348) **field_declaration** `float m_fBoneToCamDist;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L349) **field_declaration** `float m_fUpdateTexRotate;`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L350) **field_declaration** `float m_fTexRotate;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L351) **field_declaration** `DWORD m_dwColor1[3];`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L352) **field_declaration** `DWORD m_dwColor2[3];`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L355) **field_declaration** `float m_fSizeBase;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L356) **field_declaration** `float m_fSizeDiff;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L357) **field_declaration** `float m_fRotateVel;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L359) **field_declaration** `DXPARTICLE* m_pNext;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L361) **field_declaration** `BOOL FrameMove( EFFCHAR_PROPERTY_LINE2BONEEFF& sProp, DXDATA& sData, float fElapsedTime );`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L387) **type_definition** `typedef CMemPool<DXPARTICLE> PARTICLEPOOL;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L390) **field_declaration** `static PARTICLEPOOL* m_pParticlePool;`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L391) **field_declaration** `static VERTEXCOLORTEX2 m_pVertices[MAX_FACE*4];`
- [L394–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L394-L412) **struct_specifier** `ParticleListTEX`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L396) **field_declaration** `TSTRING m_strTexName;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L397) **field_declaration** `DXPARTICLE* m_pParticleHEAD;`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L398) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L400) **field_declaration** `void CreateParticle( DXPARTICLE* pNew );`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L402) **field_declaration** `void OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice, const TCHAR* pName );`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L403) **field_declaration** `void OnDestroyDevice();`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L405) **field_declaration** `void FrameMove( EFFCHAR_PROPERTY_LINE2BONEEFF& sProp, DXDATA& sData, float fElapsedTime );`
- [L406–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L406-L407) **field_declaration** `void Render( LPDIRECT3DDEVICEQ pd3dDevice, const float fScale, const D3DXVECTOR3& vViewLeft, const D3DXVECTOR3& vViewUP, const EFFCHAR_PROPERTY_LINE2BONEEFF& sProp, DxSequenceUV& sSequenceUV );`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L409) **field_declaration** `void CleanUp();`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L411) **declaration** `ParticleListTEX();`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L413) **field_declaration** `ParticleListTEX m_sParticleListTEX[2];`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L414) **field_declaration** `float m_fElapsedTime;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L415) **field_declaration** `float m_fElapsedTimeADD;`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L418) **field_declaration** `void DxCreateParticle( const D3DXVECTOR3 vPos, DxBoneTrans* rBoneTran );`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L422) **field_declaration** `int m_nSelectIndexLine;`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L425) **field_declaration** `void InsertLine( const TCHAR* pName1, const TCHAR* pName2 );`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L426) **field_declaration** `void DeleteLine( int nIndex );`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L429) **field_declaration** `void GetBoneName( int nIndex, TSTRING& strBone1, TSTRING& strBone2 );`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L430) **field_declaration** `void SelectLine( int nIndex );`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L432) **field_declaration** `void RenderLineAndPoint( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L433) **field_declaration** `void RenderCountText( DWORD nCount, const D3DXVECTOR3& vPos );`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L435) **field_declaration** `virtual void SetSkeleton( DxSkeleton* pSkeleton );`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L439) **field_declaration** `virtual DxEffChar* CloneInstance ( LPDIRECT3DDEVICEQ pd3dDevice, DxCharPart* pCharPart, DxSkinPiece* pSkinPiece );`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L441) **field_declaration** `virtual HRESULT LoadFile ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L442) **field_declaration** `virtual HRESULT SaveFile ( basestream &SFile );`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L445) **declaration** `DxEffCharLine2BoneEff(void);`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L446) **declaration** `~DxEffCharLine2BoneEff(void);`

## Conditional compilation and directives
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L12) `#define BONELISTEFF_TEXNAME_SIZE 64`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L13) `#define MAX_FACE 500`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L18) `#define USE_REMAIN 0x0001`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L20) `#define USE_RANDOMRANGE 0x0004`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L21) `#define USE_SEQUENCE 0x0008`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L22) `#define USE_ROTATE 0x0010`

## Function list
- [L42–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L42-L46) `EFFCHAR_PROPERTY_LINE2BONEEFF_0100()` → [`EFFCHAR_PROPERTY_LINE2BONEEFF_0100`](../../../../symbols/73.md#sym-73d0b22c6f6f1c174be0ffad6b1be43e098aa65a)
- [L70–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L70-L74) `EFFCHAR_PROPERTY_LINE2BONEEFF_0101()` → [`EFFCHAR_PROPERTY_LINE2BONEEFF_0101`](../../../../symbols/65.md#sym-6566a03704d810ac38867e5120be6767d7b3ef65)
- [L98–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L98-L102) `EFFCHAR_PROPERTY_LINE2BONEEFF_0102()` → [`EFFCHAR_PROPERTY_LINE2BONEEFF_0102`](../../../../symbols/10.md#sym-102e86d152d510e74070721eb0e4a73a88fc0dfa)
- [L126–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L126-L153) `EFFCHAR_PROPERTY_LINE2BONEEFF() : m_dwFlag(0L), m_dwOtherColor(0), // 1,2,3 m_dwParticlePec(70), m_dwColor(0xffffffff), m_dwColor2(0xffffffff), m_dwSequenceCol(8), m_dwSequenceRow(8), m_fShake(0.1f), m_fCreateLength(1.f), m_bWithCamMove(TRUE), m_vLife(0.5f,0.5f), m_vSize(2.f,3.f,1.f), m_vScaleX(2.f,0.8f), m_vScaleY(10.f,1.f,0.f)` → [`EFFCHAR_PROPERTY_LINE2BONEEFF`](../../../../symbols/bb.md#sym-bbd97d12687b7a7a7321c62f3fb4197ce457e75c)
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L190) `virtual DWORD GetTypeID ()` → [`GetTypeID`](../../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L191) `virtual DWORD GetFlag ()` → [`GetFlag`](../../../../symbols/f5.md#sym-f576cd270458ab637742f67325fc1ed7b9255fb2)
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L192) `virtual const char* GetName ()` → [`GetName`](../../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L226–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L226-L229) `virtual void SetProperty ( EFFCHAR_PROPERTY *pProperty )` → [`SetProperty`](../../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L231–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L231-L234) `virtual EFFCHAR_PROPERTY* GetProperty ()` → [`GetProperty`](../../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L253) `virtual DWORD GetStateOrder () const` → [`GetStateOrder`](../../../../symbols/1a.md#sym-1a5aaf431e05922153d8e5089378396abf80b65b)
- [L298–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L298-L301) `BONEINF() : m_rBoneTran(NULL)` → [`BONEINF`](../../../../symbols/9e.md#sym-9e0018f896a7977878562aea2c0de4befffd322f)
- [L363–385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L363-L385) `DXPARTICLE() : m_rBoneTran(NULL), m_fTime(0.f), m_vBasePos(0.f,0.f,0.f), m_vPos(0.f,0.f,0.f), m_vPrevPos(0.f,0.f,0.f), m_vCharPosS(0.f,0.f,0.f), m_vCenterToPos(0.f,0.f,0.f), m_vDir(0.f,1.f,0.f), m_fRotate(0.f), m_dwColor(0L), m_fRate(0.f), m_dwSequenceCount(0L), m_fSizeBase(0.f), m_fSizeDiff(0.f), m_fRotateVel(0.f), m_pNext(NULL), m_fBoneToCamDist(4.0f), m_fUpdateTexRotate(0.0f), m_fTexRotate(0.0f)` → [`DXPARTICLE`](../../../../symbols/0c.md#sym-0c3acd7480dedb450f50e8c979cacff8e85350b8)
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L428) `DWORD GetLineSize()` → [`GetLineSize`](../../../../symbols/64.md#sym-64b2b6fed83be695a6c1ca24442798da5d45a616)

### EFFCHAR_PROPERTY_LINE2BONEEFF_0100 — [L42–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L42-L46)

`EFFCHAR_PROPERTY_LINE2BONEEFF_0100()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L44) **binary_expression** `sizeof(char)*BONELISTEFF_TEXNAME_SIZE`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L44) **call_expression** `SecureZeroMemory( m_szTexture, sizeof(char)*BONELISTEFF_TEXNAME_SIZE )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L44) **sizeof_expression** `sizeof(char)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L45) **binary_expression** `sizeof(char)*BONELISTEFF_TEXNAME_SIZE`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L45) **call_expression** `SecureZeroMemory( m_szTexture2, sizeof(char)*BONELISTEFF_TEXNAME_SIZE )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L45) **sizeof_expression** `sizeof(char)`

### EFFCHAR_PROPERTY_LINE2BONEEFF_0101 — [L70–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L70-L74)

`EFFCHAR_PROPERTY_LINE2BONEEFF_0101()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L72) **binary_expression** `sizeof(char)*BONELISTEFF_TEXNAME_SIZE`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L72) **call_expression** `SecureZeroMemory( m_szTexture, sizeof(char)*BONELISTEFF_TEXNAME_SIZE )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L72) **sizeof_expression** `sizeof(char)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L73) **binary_expression** `sizeof(char)*BONELISTEFF_TEXNAME_SIZE`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L73) **call_expression** `SecureZeroMemory( m_szTexture2, sizeof(char)*BONELISTEFF_TEXNAME_SIZE )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L73) **sizeof_expression** `sizeof(char)`

### EFFCHAR_PROPERTY_LINE2BONEEFF_0102 — [L98–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L98-L102)

`EFFCHAR_PROPERTY_LINE2BONEEFF_0102()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L100) **binary_expression** `sizeof(char)*BONELISTEFF_TEXNAME_SIZE`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L100) **call_expression** `SecureZeroMemory( m_szTexture, sizeof(char)*BONELISTEFF_TEXNAME_SIZE )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L100) **sizeof_expression** `sizeof(char)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L101) **binary_expression** `sizeof(char)*BONELISTEFF_TEXNAME_SIZE`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L101) **call_expression** `SecureZeroMemory( m_szTexture2, sizeof(char)*BONELISTEFF_TEXNAME_SIZE )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L101) **sizeof_expression** `sizeof(char)`

### EFFCHAR_PROPERTY_LINE2BONEEFF — [L126–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L126-L153)

`EFFCHAR_PROPERTY_LINE2BONEEFF() : m_dwFlag(0L), m_dwOtherColor(0), // 1,2,3 m_dwParticlePec(70), m_dwColor(0xffffffff), m_dwColor2(0xffffffff), m_dwSequenceCol(8), m_dwSequenceRow(8), m_fShake(0.1f), m_fCreateLength(1.f), m_bWithCamMove(TRUE), m_vLife(0.5f,0.5f), m_vSize(2.f,3.f,1.f), m_vScaleX(2.f,0.8f), m_vScaleY(10.f,1.f,0.f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L142) **assignment_expression** `m_fMinMaxDist.min = 4.0f`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L143) **assignment_expression** `m_fMinMaxDist.max = 4.0f`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L144) **assignment_expression** `m_fMinMaxTexRotate.min = 0.0f`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L145) **assignment_expression** `m_fMinMaxTexRotate.max = 0.0f`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L146) **assignment_expression** `m_dwFlag = 0L`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L148) **binary_expression** `sizeof(char)*BONELISTEFF_TEXNAME_SIZE`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L148) **call_expression** `SecureZeroMemory( m_szTexture, sizeof(char)*BONELISTEFF_TEXNAME_SIZE )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L148) **sizeof_expression** `sizeof(char)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L149) **binary_expression** `sizeof(char)*BONELISTEFF_TEXNAME_SIZE`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L149) **call_expression** `SecureZeroMemory( m_szTexture2, sizeof(char)*BONELISTEFF_TEXNAME_SIZE )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L149) **sizeof_expression** `sizeof(char)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L151) **call_expression** `StringCchCopy( m_szTexture, BONELISTEFF_TEXNAME_SIZE, "<string>" )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L152) **call_expression** `StringCchCopy( m_szTexture2, BONELISTEFF_TEXNAME_SIZE, "<string>" )`

### GetTypeID — [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L190)

`virtual DWORD GetTypeID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L190) **return_statement** `return TYPEID;`

### GetFlag — [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L191)

`virtual DWORD GetFlag ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L191) **return_statement** `return NULL;`

### GetName — [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L192)

`virtual const char* GetName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L192) **return_statement** `return NAME;`

### SetProperty — [L226–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L226-L229)

`virtual void SetProperty ( EFFCHAR_PROPERTY *pProperty )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L228) **assignment_expression** `m_Property = *((EFFCHAR_PROPERTY_LINE2BONEEFF*)pProperty)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L228) **cast_expression** `(EFFCHAR_PROPERTY_LINE2BONEEFF*)pProperty`

### GetProperty — [L231–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L231-L234)

`virtual EFFCHAR_PROPERTY* GetProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L233) **return_statement** `return &m_Property;`

### GetStateOrder — [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L253)

`virtual DWORD GetStateOrder () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L253) **return_statement** `return EMEFFSO_SINGLE_EFF;`

### BONEINF — [L298–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L298-L301)

`BONEINF() : m_rBoneTran(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DXPARTICLE — [L363–385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L363-L385)

`DXPARTICLE() : m_rBoneTran(NULL), m_fTime(0.f), m_vBasePos(0.f,0.f,0.f), m_vPos(0.f,0.f,0.f), m_vPrevPos(0.f,0.f,0.f), m_vCharPosS(0.f,0.f,0.f), m_vCenterToPos(0.f,0.f,0.f), m_vDir(0.f,1.f,0.f), m_fRotate(0.f), m_dwColor(0L), m_fRate(0.f), m_dwSequenceCount(0L), m_fSizeBase(0.f), m_fSizeDiff(0.f), m_fRotateVel(0.f), m_pNext(NULL), m_fBoneToCamDist(4.0f), m_fUpdateTexRotate(0.0f), m_fTexRotate(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L384) **call_expression** `D3DXMatrixIdentity( &m_matLocal )`

### GetLineSize — [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L428)

`DWORD GetLineSize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L428) **call_expression** `m_vecBoneLINE.size()`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L428) **cast_expression** `(DWORD)m_vecBoneLINE.size()`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L428) **return_statement** `return (DWORD)m_vecBoneLINE.size();`

## Global, member initializer and inline expression evidence
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L391) **binary_expression** `MAX_FACE*4`

## Call-name cross-reference candidates
- [`D3DXMatrixIdentity`](../../../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L384)
- [`SecureZeroMemory`](../../../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L45), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L72), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L73), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L100), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L101), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L148), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L149)
- [`StringCchCopy`](../../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L151), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L152)
- [`size`](../../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L428)

## Lexical fallback (review macro or parser coverage)
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L226) `virtual void SetProperty ( EFFCHAR_PROPERTY *pProperty )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L231) `virtual EFFCHAR_PROPERTY* GetProperty ()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L296) `DxBoneTrans* m_rBoneTran;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L304) `typedef std::vector<BONEINF*> VEC_BONEINF;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L318) `typedef std::vector<BONELINE*> VEC_BONELINE;`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L327) `DxBoneTrans* m_rBoneTran;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L359) `DXPARTICLE* m_pNext;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L390) `static PARTICLEPOOL* m_pParticlePool;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L397) `DXPARTICLE* m_pParticleHEAD;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L400) `void CreateParticle( DXPARTICLE* pNew );`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L402) `void OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice, const TCHAR* pName );`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L418) `void DxCreateParticle( const D3DXVECTOR3 vPos, DxBoneTrans* rBoneTran );`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L425) `void InsertLine( const TCHAR* pName1, const TCHAR* pName2 );`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L435) `virtual void SetSkeleton( DxSkeleton* pSkeleton );`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h#L439) `virtual DxEffChar* CloneInstance ( LPDIRECT3DDEVICEQ pd3dDevice, DxCharPart* pCharPart, DxSkinPiece* pSkinPiece );`
