# RanSource/Lib_Engine/DxCommon/DxPhysical.h

Source: [RanSource/Lib_Engine/DxCommon/DxPhysical.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h)

- Encoding: `cp949`; lines: 124
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L3–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L3-L92) **class_specifier** `CPhysicalData`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L6) **field_declaration** `float m_fTime;`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L7) **field_declaration** `float m_fElapsedTime;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L10) **field_declaration** `static const float GRAVITY;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L13) **field_declaration** `float m_fFriction;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L14) **field_declaration** `float m_fAirResist;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L15) **field_declaration** `float m_fElastic;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L18) **field_declaration** `D3DXVECTOR3 m_vInitPos;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L19) **field_declaration** `D3DXVECTOR3 m_vInitVelocity;`
- [L22–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L22-L28) **enum_specifier** `EMOBJECTMOVE`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L24) **enumerator** `EMOM_UP = 0`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L25) **enumerator** `EMOM_DOWN = 1`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L26) **enumerator** `EMOM_GROUND = 2`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L27) **enumerator** `EMOM_DONTMOVE = 3`
- [L29–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L29-L34) **enum_specifier** `EMBESTHIGH`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L31) **enumerator** `EMBH_NONE = 0`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L32) **enumerator** `EMBH_OK = 1`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L33) **enumerator** `EMBH_NAVER = 2`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L35) **field_declaration** `EMOBJECTMOVE m_emObjectMove;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L36) **field_declaration** `EMBESTHIGH m_emBestHigh;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L38) **field_declaration** `float m_fHighY;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L39) **field_declaration** `float m_fHighTime;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L42) **field_declaration** `D3DXVECTOR3 m_vDir;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L43) **field_declaration** `D3DXVECTOR3 m_vDirAccel;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L44) **field_declaration** `D3DXVECTOR3 m_vVelocity;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L45) **field_declaration** `float m_fVelocity;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L46) **field_declaration** `float m_fAccel;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L49) **field_declaration** `D3DXVECTOR3 m_vPos;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L50) **field_declaration** `D3DXVECTOR3 m_vPos_Prev;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L51) **field_declaration** `float m_fRadius;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L54) **field_declaration** `void InitData ( D3DXVECTOR3 vPos, D3DXVECTOR3 vVelocity, float fRadius, float fFriction, float fElastic );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L56) **field_declaration** `void FrameMove ( float fElapsedTime );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L58) **field_declaration** `void Render ();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L59) **field_declaration** `void Render ( D3DXVECTOR3 vEndPos, float fAccel );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L61) **field_declaration** `D3DXVECTOR3 GetVec3Direct ();`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L65) **field_declaration** `BOOL IsReflect ( const D3DXVECTOR3& vTargetPOS, const D3DXVECTOR3& vNorDir, const D3DXVECTOR3& vVector, const int nColl );`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L78) **field_declaration** `BOOL IsReflect ( const D3DXVECTOR3& vTargetPOS, const D3DXVECTOR3& vNorDir );`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L82) **field_declaration** `void ComPuteVelocity ( D3DXVECTOR3& vVelocity, const float fTime );`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L84) **field_declaration** `void ComPuteHighData ();`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L86) **field_declaration** `void CheckObjectMove ();`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L89) **declaration** `CPhysicalData ();`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L91) **declaration** `~CPhysicalData ();`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L96) **declaration** `extern const float GRAVITY;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L97) **declaration** `extern const float RISE_SOMEPOWER;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L100) **declaration** `BOOL CHECK_SKY_GROUND ( float fElapsedTime, float& fPos, float& fTar, float& fDir, float& fVelocity );`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L109) **declaration** `D3DXVECTOR3 COMPUTE_DIR_V ( const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd, const float& fVelocity );`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L112) **declaration** `D3DXVECTOR3 COMPUTE_DIR_H ( const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd, float fHeight );`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L115) **declaration** `float COMPUTE_POWER ( const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd, const D3DXVECTOR3& _vDir );`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L118) **declaration** `BOOL CHECK_PASS ( const D3DXVECTOR3& vInitDir, const D3DXVECTOR3& vPos, const D3DXVECTOR3& vTarget );`

## Function list
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L67) `BOOL IsCheckBestHigh ()` → [`IsCheckBestHigh`](../../../symbols/ae.md#sym-aefb753b1bc35ac784895a688fa09774c089ebde)
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L68) `BOOL IsCheckDontMove ()` → [`IsCheckDontMove`](../../../symbols/f2.md#sym-f258743d5dfcbc0c19b7768f196000e12b0ef9cd)
- [L70–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L70-L74) `void SetDontMove()` → [`SetDontMove`](../../../symbols/1d.md#sym-1d1ff9ae8deadaf3266c19ae73b4d243e64d0c75)

### IsCheckBestHigh — [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L67)

`BOOL IsCheckBestHigh ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L67) **binary_expression** `m_emBestHigh==EMBH_OK`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L67) **conditional_expression** `(m_emBestHigh==EMBH_OK) ? 1 : 0`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L67) **return_statement** `return (m_emBestHigh==EMBH_OK) ? 1 : 0;`

### IsCheckDontMove — [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L68)

`BOOL IsCheckDontMove ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L68) **binary_expression** `m_emObjectMove==EMOM_DONTMOVE`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L68) **conditional_expression** `(m_emObjectMove==EMOM_DONTMOVE) ? 1 : 0`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L68) **return_statement** `return (m_emObjectMove==EMOM_DONTMOVE) ? 1 : 0;`

### SetDontMove — [L70–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L70-L74)

`void SetDontMove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L72) **assignment_expression** `m_emObjectMove = EMOM_DONTMOVE`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L73) **assignment_expression** `m_emBestHigh = EMBH_NAVER`

## Lexical fallback (review macro or parser coverage)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L24) `EMOM_UP = 0,`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L25) `EMOM_DOWN = 1,`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L26) `EMOM_GROUND = 2,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L27) `EMOM_DONTMOVE = 3,`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L31) `EMBH_NONE = 0,`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L32) `EMBH_OK = 1,`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h#L33) `EMBH_NAVER = 2,`
