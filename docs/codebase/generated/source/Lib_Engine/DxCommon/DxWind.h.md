# RanSource/Lib_Engine/DxCommon/DxWind.h

Source: [RanSource/Lib_Engine/DxCommon/DxWind.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h)

- Encoding: `cp949`; lines: 81
- Parsed function definitions: 3; syntax errors: 19
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L3–4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L3-L4) **preproc_def** `#define INTERPOLATION 100 //보간 간격 상수`
- [L4–5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L4-L5) **preproc_def** `#define RANDOMCONSTANT 1000 //랜덤 상수`
- [L6–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L6-L67) **class_specifier** `DxWind`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L9) **field_declaration** `int m_nSeed;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L10) **field_declaration** `float m_fRandomTable[100];`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L11) **field_declaration** `float m_fConstant;`
- [L46–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L46-L66) **field_declaration** `D3DXVECTOR3 DxWind::RandomForce(void) { D3DXVECTOR3 vForce = D3DXVECTOR3( 0.0f, 0.0f, 0.0f ); srand( m_nSeed ); int nIndex = rand()%INTERPOLATION; vForce.x = m_fRandomTable[ nIndex ]; //vForce.y = m_fRandomTable[ nIndex ]; vForce.z = m_fRandomTable[ nIndex ]; m_nSeed++; m_nSeed = m_nSeed % RANDOMCONSTANT; return vForce; } void DxWind::SetConstant( float fConstant ) { m_fConstant = fConstant;`

## Conditional compilation and directives
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L3) `#define INTERPOLATION 100`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L4) `#define RANDOMCONSTANT 1000`

## Function list
- [L6–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L6-L76) `class DxWind { private: int m_nSeed; float m_fRandomTable[100]; float m_fConstant; public: void DxWind::CreateRandomTable(void) { float m_fGap = (D3DX_PI)/INTERPOLATION ; float m_fRadian = 0.0f; for( int i = 0 ; i < INTERPOLATION ; i++ ) //90도를 100개로 보간하는 부분 { m_fRandomTable[i] = cosf( m_fRadian ); m_fRadian += m_fGap; } } D3DXVECTOR3 DxWind::CalculateForce( D3DXVECTOR3 vDirection, D3DXVECTOR3 vNormal, float fForce, float fConstant ) { D3DXVECTOR3 vStokeForce; D3DXVECTOR3 vPositionDifference; D3DXVECTOR3 vWindForce; D3DXVec3Normalize( &vNormal, &vNormal ); D3DXVec3Normalize( &vDirection, &vDirection ); // //단면적 상수 R = 2로 하였다... vStokeForce = fConstant*(D3DX_PI*4)*fForce*fForce*D3DXVec3Dot( &vDirection, &vNormal )*vNormal; vWindForce = vStokeForce + RandomForce(); return vWindForce; } //무질서 하게 더해지는 값 D3DXVECTOR3 DxWind::RandomForce(void) { D3DXVECTOR3 vForce = D3DXVECTOR3( 0.0f, 0.0f, 0.0f ); srand( m_nSeed ); int nIndex = rand()%INTERPOLATION; vForce.x = m_fRandomTable[ nIndex ]; //vForce.y = m_fRandomTable[ nIndex ]; vForce.z = m_fRandomTable[ nIndex ]; m_nSeed++; m_nSeed = m_nSeed % RANDOMCONSTANT; return vForce; } void DxWind::SetConstant( float fConstant ) { m_fConstant = fConstant; } public: DxWind(void)` → [`DxWind`](../../../symbols/7d.md#sym-7df2cc818eaac832dfc2de6913b71dd29ccf7588)
- [L14–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L14-L42) `void DxWind::CreateRandomTable(void) { float m_fGap = (D3DX_PI)/INTERPOLATION ; float m_fRadian = 0.0f; for( int i = 0 ; i < INTERPOLATION ; i++ ) //90도를 100개로 보간하는 부분 { m_fRandomTable[i] = cosf( m_fRadian ); m_fRadian += m_fGap; } } D3DXVECTOR3 DxWind::CalculateForce( D3DXVECTOR3 vDirection, D3DXVECTOR3 vNormal, float fForce, float fConstant )` → [`DxWind`](../../../symbols/7d.md#sym-7df2cc818eaac832dfc2de6913b71dd29ccf7588)
- [L78–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L78-L80) `~DxWind(void)` → [`~DxWind`](../../../symbols/0c.md#sym-0ca077efb31dc520d81b65f5403dd9b1d70d47c4)

### DxWind — [L6–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L6-L76)

`class DxWind { private: int m_nSeed; float m_fRandomTable[100]; float m_fConstant; public: void DxWind::CreateRandomTable(void) { float m_fGap = (D3DX_PI)/INTERPOLATION ; float m_fRadian = 0.0f; for( int i = 0 ; i < INTERPOLATION ; i++ ) //90도를 100개로 보간하는 부분 { m_fRandomTable[i] = cosf( m_fRadian ); m_fRadian += m_fGap; } } D3DXVECTOR3 DxWind::CalculateForce( D3DXVECTOR3 vDirection, D3DXVECTOR3 vNormal, float fForce, float fConstant ) { D3DXVECTOR3 vStokeForce; D3DXVECTOR3 vPositionDifference; D3DXVECTOR3 vWindForce; D3DXVec3Normalize( &vNormal, &vNormal ); D3DXVec3Normalize( &vDirection, &vDirection ); // //단면적 상수 R = 2로 하였다... vStokeForce = fConstant*(D3DX_PI*4)*fForce*fForce*D3DXVec3Dot( &vDirection, &vNormal )*vNormal; vWindForce = vStokeForce + RandomForce(); return vWindForce; } //무질서 하게 더해지는 값 D3DXVECTOR3 DxWind::RandomForce(void) { D3DXVECTOR3 vForce = D3DXVECTOR3( 0.0f, 0.0f, 0.0f ); srand( m_nSeed ); int nIndex = rand()%INTERPOLATION; vForce.x = m_fRandomTable[ nIndex ]; //vForce.y = m_fRandomTable[ nIndex ]; vForce.z = m_fRandomTable[ nIndex ]; m_nSeed++; m_nSeed = m_nSeed % RANDOMCONSTANT; return vForce; } void DxWind::SetConstant( float fConstant ) { m_fConstant = fConstant; } public: DxWind(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L46-L64) **call_expression** `RandomForce(void) { D3DXVECTOR3 vForce = D3DXVECTOR3( 0.0f, 0.0f, 0.0f ); srand( m_nSeed ); int nIndex = rand()%INTERPOLATION; vForce.x = m_fRandomTable[ nIndex ]; //vForce.y = m_fRandomTable[ nIndex ]; vForce.z = m_fRandomTable[ nIndex ]; m_nSeed++; m_nSeed = m_nSeed % RANDOMCONSTANT; return vForce; } void DxWind::SetConstant( float fConstant )`
- [L46–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L46-L66) **assignment_expression** `RandomForce(void) { D3DXVECTOR3 vForce = D3DXVECTOR3( 0.0f, 0.0f, 0.0f ); srand( m_nSeed ); int nIndex = rand()%INTERPOLATION; vForce.x = m_fRandomTable[ nIndex ]; //vForce.y = m_fRandomTable[ nIndex ]; vForce.z = m_fRandomTable[ nIndex ]; m_nSeed++; m_nSeed = m_nSeed % RANDOMCONSTANT; return vForce; } void DxWind::SetConstant( float fConstant ) { m_fConstant = fConstant`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L48) **assignment_expression** `D3DXVECTOR3 vForce = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L48) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L50) **call_expression** `srand( m_nSeed )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L52) **assignment_expression** `nIndex = rand()%INTERPOLATION`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L52) **binary_expression** `rand()%INTERPOLATION`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L52) **call_expression** `rand()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L54) **assignment_expression** `vForce.x = m_fRandomTable[ nIndex ]`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L56) **assignment_expression** `vForce.z = m_fRandomTable[ nIndex ]`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L58) **update_expression** `m_nSeed++`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L59) **assignment_expression** `m_nSeed = m_nSeed % RANDOMCONSTANT`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L59) **binary_expression** `m_nSeed % RANDOMCONSTANT`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L73) **assignment_expression** `m_nSeed = 1`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L74) **assignment_expression** `m_fConstant = 1.0f`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L75) **call_expression** `CreateRandomTable()`

### DxWind — [L14–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L14-L42)

`void DxWind::CreateRandomTable(void) { float m_fGap = (D3DX_PI)/INTERPOLATION ; float m_fRadian = 0.0f; for( int i = 0 ; i < INTERPOLATION ; i++ ) //90도를 100개로 보간하는 부분 { m_fRandomTable[i] = cosf( m_fRadian ); m_fRadian += m_fGap; } } D3DXVECTOR3 DxWind::CalculateForce( D3DXVECTOR3 vDirection, D3DXVECTOR3 vNormal, float fForce, float fConstant )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L14–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L14-L27) **call_expression** `CreateRandomTable(void) { float m_fGap = (D3DX_PI)/INTERPOLATION ; float m_fRadian = 0.0f; for( int i = 0 ; i < INTERPOLATION ; i++ ) //90도를 100개로 보간하는 부분 { m_fRandomTable[i] = cosf( m_fRadian ); m_fRadian += m_fGap; } } D3DXVECTOR3 DxWind::CalculateForce( D3DXVECTOR3 vDirection, D3DXVECTOR3 vNormal, float fForce, float fConstant )`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L16) **assignment_expression** `m_fGap = (D3DX_PI)/INTERPOLATION`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L16) **binary_expression** `(D3DX_PI)/INTERPOLATION`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L17) **assignment_expression** `m_fRadian = 0.0f`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L19) **assignment_expression** `i = 0`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L19) **update_expression** `INTERPOLATION ; i++`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L21) **assignment_expression** `m_fRandomTable[i] = cosf( m_fRadian )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L21) **call_expression** `cosf( m_fRadian )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L22) **assignment_expression** `m_fRadian += m_fGap`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L33) **call_expression** `D3DXVec3Normalize( &vNormal, &vNormal )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L34) **call_expression** `D3DXVec3Normalize( &vDirection, &vDirection )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L37) **assignment_expression** `vStokeForce = fConstant*(D3DX_PI*4)*fForce*fForce*D3DXVec3Dot( &vDirection, &vNormal )*vNormal`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L37) **binary_expression** `D3DX_PI*4`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L37) **binary_expression** `fConstant*(D3DX_PI*4)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L37) **binary_expression** `fConstant*(D3DX_PI*4)*fForce`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L37) **binary_expression** `fConstant*(D3DX_PI*4)*fForce*fForce`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L37) **binary_expression** `fConstant*(D3DX_PI*4)*fForce*fForce*D3DXVec3Dot( &vDirection, &vNormal )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L37) **binary_expression** `fConstant*(D3DX_PI*4)*fForce*fForce*D3DXVec3Dot( &vDirection, &vNormal )*vNormal`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L37) **call_expression** `D3DXVec3Dot( &vDirection, &vNormal )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L39) **assignment_expression** `vWindForce = vStokeForce + RandomForce()`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L39) **binary_expression** `vStokeForce + RandomForce()`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L39) **call_expression** `RandomForce()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L41) **return_statement** `return vWindForce;`

### ~DxWind — [L78–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L78-L80)

`~DxWind(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`CreateRandomTable`](../../../symbols/47.md#sym-47327b3ca1109f676dbf464e815cb91d2641317e): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L14), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L75)
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L48)
- [`D3DXVec3Dot`](../../../symbols/2e.md#sym-2ecb41fb5aec4e1242d74ace28ff5f5efca6fe0b): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L37)
- [`D3DXVec3Normalize`](../../../symbols/5b.md#sym-5b88d5675080e19eff283f17bfcd066eda6e660c): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L33), [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L34)
- [`RandomForce`](../../../symbols/3b.md#sym-3b59860461b21ccd4350bdf815e21f7f82fdfe82): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L39), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L46)
- [`cosf`](../../../symbols/a5.md#sym-a5206deb29edd1d059475b85fbbecaba559e94f8): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L21)
- [`rand`](../../../symbols/52.md#sym-524005606ce5a9dca230b8d334e82c37526bd9a5): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L52)
- [`srand`](../../../symbols/51.md#sym-51480679cc628618e1f82224a11a2de1db4a36e5): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L50)

## Parser issue locations
- [L14–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L14-L27) ERROR
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L14) ERROR
- [L16–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L16-L19) ERROR
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L19) ERROR
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L19) ERROR
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L21) ERROR
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L22) ERROR
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L27) ERROR
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L27) ERROR
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L46) ERROR
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L46) ERROR
- [L48–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L48-L54) ERROR
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L48) ERROR
- [L56–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L56-L61) ERROR
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L61) ERROR
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L64) ERROR
- [L65–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L65-L66) ERROR
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L69) ERROR
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h#L81) ERROR
