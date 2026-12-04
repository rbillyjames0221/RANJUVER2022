# RanSource/Lib_Engine/DxCommon/DxPhysical.cpp

Source: [RanSource/Lib_Engine/DxCommon/DxPhysical.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp)

- Encoding: `cp949`; lines: 549
- Parsed function definitions: 17; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L2) `DxMethods.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxMethods.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L4) `DxPhysical.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxPhysical.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h)

## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L8-L9) **preproc_def** `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L11) **declaration** `const float CPhysicalData::GRAVITY = 9.8f*10.f;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L344) **declaration** `const float GRAVITY = 9.8f*10.f;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L345) **declaration** `const float RISE_SOMEPOWER = 0.5f;`

## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L7) `#ifdef _DEBUG`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L8) `#define new DEBUG_NEW`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L9) `#endif`

## Function list
- [L13–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L13-L31) `CPhysicalData::CPhysicalData() : m_fTime(0.f), m_fElapsedTime(0.f), m_emObjectMove(EMOM_DONTMOVE), m_emBestHigh(EMBH_NONE), m_vPos(0,0,0), m_vDir(1.f,1.f,0), m_vDirAccel(0,0,0), m_fVelocity(0.f), m_fAccel(0.f), m_fRadius(0.5f), m_fFriction(10.f), m_fAirResist(0.2f), m_fElastic(0.8f)` → [`CPhysicalData`](../../../symbols/c8.md#sym-c8057169f5662e89e2fa634d99b68ce5e9e90ec8)
- [L33–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L33-L35) `CPhysicalData::~CPhysicalData()` → [`~CPhysicalData`](../../../symbols/c4.md#sym-c43681e56fbcd78cf8f0c91c03e8646e985a1e1b)
- [L37–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L37-L49) `void CPhysicalData::InitData ( D3DXVECTOR3 vPos, D3DXVECTOR3 vVelocity, float fRadius, float fFriction, float fElastic )` → [`InitData`](../../../symbols/d3.md#sym-d367f3ed36a3c256af8c35605ca72bdefe91e45e)
- [L51–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L51-L55) `void CPhysicalData::FrameMove ( float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L57–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L57-L67) `void CPhysicalData::Render ()` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L69–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L69-L79) `void CPhysicalData::Render ( D3DXVECTOR3 vEndPos, float fAccel )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L81–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L81-L88) `D3DXVECTOR3 CPhysicalData::GetVec3Direct ()` → [`GetVec3Direct`](../../../symbols/a3.md#sym-a3eac1748e5ac35e2d1dcbeed300ee1422804804)
- [L90–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L90-L107) `void CPhysicalData::CheckObjectMove ()` → [`CheckObjectMove`](../../../symbols/7a.md#sym-7a7d4037b3ca1f76b2a869d062b7ae80892a07f0)
- [L109–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L109-L117) `void CPhysicalData::ComPuteVelocity ( D3DXVECTOR3& vVelocity, const float fTime )` → [`ComPuteVelocity`](../../../symbols/2c.md#sym-2cec9f897102f9eb0962b8e24a4e84c460979c2a)
- [L119–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L119-L137) `void CPhysicalData::ComPuteHighData ()` → [`ComPuteHighData`](../../../symbols/a3.md#sym-a37eedc9359b9346e614456eaf075b7e7f3ad626)
- [L139–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L139-L196) `BOOL CPhysicalData::IsReflect ( const D3DXVECTOR3& vTargetPOS, const D3DXVECTOR3& vNorDir, const D3DXVECTOR3& vVector, const int nColl )` → [`IsReflect`](../../../symbols/ca.md#sym-ca2b5bdc68de646a703b9aa5c7550138d6071504)
- [L198–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L198-L338) `BOOL CPhysicalData::IsReflect ( const D3DXVECTOR3& vTargetPOS, const D3DXVECTOR3& vTargetNOR )` → [`IsReflect`](../../../symbols/ca.md#sym-ca2b5bdc68de646a703b9aa5c7550138d6071504)
- [L347–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L347-L362) `BOOL CHECK_SKY_GROUND ( float fElapsedTime, float& fPos, float& fTar, float& fDir, float& fVelocity )` → [`CHECK_SKY_GROUND`](../../../symbols/bb.md#sym-bb09da5261dd99094ff089494fb834e40f39ad82)
- [L430–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L430-L456) `D3DXVECTOR3 COMPUTE_DIR_V ( const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd, const float& fVelocity )` → [`COMPUTE_DIR_V`](../../../symbols/f6.md#sym-f619b737ce309d4ac74c02c1e1393d9f7906a555)
- [L458–466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L458-L466) `D3DXVECTOR3 COMPUTE_DIR_H ( const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd, float fHeight )` → [`COMPUTE_DIR_H`](../../../symbols/48.md#sym-48833dc81bd479222d9e7c257f15b33b73a51654)
- [L468–484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L468-L484) `float COMPUTE_POWER ( const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd, const D3DXVECTOR3& _vDir )` → [`COMPUTE_POWER`](../../../symbols/5f.md#sym-5ff9aa6c3a1c1eb1762988c428d04fab2bf29da7)
- [L486–497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L486-L497) `BOOL CHECK_PASS ( const D3DXVECTOR3& vInitDir, const D3DXVECTOR3& vPos, const D3DXVECTOR3& vTarget )` → [`CHECK_PASS`](../../../symbols/fc.md#sym-fc6054391d9f6e583f6c5e20f0cec6bea04e5e08)

### CPhysicalData::CPhysicalData — [L13–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L13-L31)

`CPhysicalData::CPhysicalData() : m_fTime(0.f), m_fElapsedTime(0.f), m_emObjectMove(EMOM_DONTMOVE), m_emBestHigh(EMBH_NONE), m_vPos(0,0,0), m_vDir(1.f,1.f,0), m_vDirAccel(0,0,0), m_fVelocity(0.f), m_fAccel(0.f), m_fRadius(0.5f), m_fFriction(10.f), m_fAirResist(0.2f), m_fElastic(0.8f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CPhysicalData::~CPhysicalData — [L33–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L33-L35)

`CPhysicalData::~CPhysicalData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CPhysicalData::InitData — [L37–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L37-L49)

`void CPhysicalData::InitData ( D3DXVECTOR3 vPos, D3DXVECTOR3 vVelocity, float fRadius, float fFriction, float fElastic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L39) **assignment_expression** `m_fTime = 0.f`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L40) **assignment_expression** `m_vPos = vPos`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L41) **assignment_expression** `m_vInitPos = vPos`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L42) **assignment_expression** `m_vInitVelocity = vVelocity`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L43) **assignment_expression** `m_vVelocity = vVelocity`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L44) **assignment_expression** `m_fRadius = fRadius`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L45) **assignment_expression** `m_fFriction = fFriction`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L46) **assignment_expression** `m_fElastic = fElastic`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L48) **call_expression** `ComPuteHighData ()`

### CPhysicalData::FrameMove — [L51–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L51-L55)

`void CPhysicalData::FrameMove ( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L53) **assignment_expression** `m_fElapsedTime = fElapsedTime`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L54) **assignment_expression** `m_fTime += fElapsedTime`

### CPhysicalData::Render — [L57–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L57-L67)

`void CPhysicalData::Render ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L59) **assignment_expression** `m_vPos_Prev = m_vPos`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L62) **assignment_expression** `m_vPos.x = m_vInitPos.x + (m_vInitVelocity.x*m_fTime)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L62) **binary_expression** `m_vInitPos.x + (m_vInitVelocity.x*m_fTime)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L62) **binary_expression** `m_vInitVelocity.x*m_fTime`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L63) **assignment_expression** `m_vPos.z = m_vInitPos.z + (m_vInitVelocity.z*m_fTime)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L63) **binary_expression** `m_vInitPos.z + (m_vInitVelocity.z*m_fTime)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L63) **binary_expression** `m_vInitVelocity.z*m_fTime`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L64) **assignment_expression** `m_vPos.y = m_vInitPos.y + (m_vInitVelocity.y*m_fTime) - (0.5f*GRAVITY*m_fTime*m_fTime)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L64) **binary_expression** `0.5f*GRAVITY`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L64) **binary_expression** `0.5f*GRAVITY*m_fTime`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L64) **binary_expression** `0.5f*GRAVITY*m_fTime*m_fTime`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L64) **binary_expression** `m_vInitPos.y + (m_vInitVelocity.y*m_fTime)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L64) **binary_expression** `m_vInitPos.y + (m_vInitVelocity.y*m_fTime) - (0.5f*GRAVITY*m_fTime*m_fTime)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L64) **binary_expression** `m_vInitVelocity.y*m_fTime`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L66) **call_expression** `CheckObjectMove ()`

### CPhysicalData::Render — [L69–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L69-L79)

`void CPhysicalData::Render ( D3DXVECTOR3 vEndPos, float fAccel )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L71) **assignment_expression** `m_vPos_Prev = m_vPos`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L73) **binary_expression** `vEndPos - m_vPos`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L73) **init_declarator** `vDir = vEndPos - m_vPos`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L74) **assignment_expression** `m_vVelocity = m_vVelocity + (vDir*fAccel*m_fElapsedTime)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L74) **binary_expression** `m_vVelocity + (vDir*fAccel*m_fElapsedTime)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L74) **binary_expression** `vDir*fAccel`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L74) **binary_expression** `vDir*fAccel*m_fElapsedTime`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L75) **assignment_expression** `m_vVelocity.y = m_vVelocity.y - (GRAVITY*m_fElapsedTime)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L75) **binary_expression** `GRAVITY*m_fElapsedTime`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L75) **binary_expression** `m_vVelocity.y - (GRAVITY*m_fElapsedTime)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L78) **assignment_expression** `m_vPos = m_vPos + (m_vVelocity*m_fElapsedTime)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L78) **binary_expression** `m_vPos + (m_vVelocity*m_fElapsedTime)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L78) **binary_expression** `m_vVelocity*m_fElapsedTime`

### CPhysicalData::GetVec3Direct — [L81–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L81-L88)

`D3DXVECTOR3 CPhysicalData::GetVec3Direct ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L84) **call_expression** `ComPuteVelocity ( vVelocity, m_fTime )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L85) **call_expression** `D3DXVec3Normalize ( &vVelocity, &vVelocity )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L87) **return_statement** `return vVelocity;`

### CPhysicalData::CheckObjectMove — [L90–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L90-L107)

`void CPhysicalData::CheckObjectMove ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L92) **assignment_expression** `m_emBestHigh = EMBH_NAVER`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L92) **binary_expression** `m_emBestHigh == EMBH_OK`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L92) **if_statement** `if ( m_emBestHigh == EMBH_OK )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L94) **binary_expression** `m_emObjectMove == EMOM_GROUND`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L94) **if_statement** `if ( m_emObjectMove == EMOM_GROUND )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L94) **return_statement** `return;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L96) **assignment_expression** `m_emObjectMove = EMOM_UP`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L96) **binary_expression** `m_fTime < m_fHighTime`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L96) **if_statement** `if ( m_fTime < m_fHighTime )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L98) **binary_expression** `m_emObjectMove == EMOM_UP`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L98) **if_statement** `if ( m_emObjectMove == EMOM_UP )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L100) **binary_expression** `m_fTime >= m_fHighTime`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L100) **if_statement** `if ( m_fTime >= m_fHighTime )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L102) **assignment_expression** `m_emObjectMove = EMOM_DOWN`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L104) **assignment_expression** `m_emBestHigh = EMBH_OK`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L104) **binary_expression** `m_emBestHigh==EMBH_NONE`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L104) **if_statement** `if ( m_emBestHigh==EMBH_NONE )`

### CPhysicalData::ComPuteVelocity — [L109–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L109-L117)

`void CPhysicalData::ComPuteVelocity ( D3DXVECTOR3& vVelocity, const float fTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L111) **binary_expression** `(m_vInitVelocity.x==0.f) && (m_vInitVelocity.y==0.f)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L111) **binary_expression** `(m_vInitVelocity.x==0.f) && (m_vInitVelocity.y==0.f) && (m_vInitVelocity.z==0.f)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L111) **binary_expression** `m_vInitVelocity.x==0.f`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L111) **binary_expression** `m_vInitVelocity.y==0.f`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L111) **binary_expression** `m_vInitVelocity.z==0.f`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L111) **if_statement** `if ( (m_vInitVelocity.x==0.f) && (m_vInitVelocity.y==0.f) && (m_vInitVelocity.z==0.f) )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L112) **assignment_expression** `vVelocity = D3DXVECTOR3 ( 0.f, -0.001f, 0.f )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L112) **call_expression** `D3DXVECTOR3 ( 0.f, -0.001f, 0.f )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L114) **assignment_expression** `vVelocity.x = m_vInitVelocity.x`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L115) **assignment_expression** `vVelocity.z = m_vInitVelocity.z`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L116) **assignment_expression** `vVelocity.y = m_vInitVelocity.y - (GRAVITY*fTime)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L116) **binary_expression** `GRAVITY*fTime`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L116) **binary_expression** `m_vInitVelocity.y - (GRAVITY*fTime)`

### CPhysicalData::ComPuteHighData — [L119–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L119-L137)

`void CPhysicalData::ComPuteHighData ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L123) **binary_expression** `m_vInitVelocity.y <= 0.f`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L123) **if_statement** `if ( m_vInitVelocity.y <= 0.f )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L125) **assignment_expression** `m_emBestHigh = EMBH_NAVER`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L126) **assignment_expression** `m_fHighTime = 0.f`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L130) **assignment_expression** `m_fHighTime = m_vInitVelocity.y/GRAVITY`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L130) **binary_expression** `m_vInitVelocity.y/GRAVITY`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L136) **assignment_expression** `m_fHighY = m_vInitPos.y + ((m_vInitVelocity.y*m_vInitVelocity.y)/(2.f*GRAVITY))`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L136) **binary_expression** `(m_vInitVelocity.y*m_vInitVelocity.y)/(2.f*GRAVITY)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L136) **binary_expression** `2.f*GRAVITY`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L136) **binary_expression** `m_vInitPos.y + ((m_vInitVelocity.y*m_vInitVelocity.y)/(2.f*GRAVITY))`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L136) **binary_expression** `m_vInitVelocity.y*m_vInitVelocity.y`

### CPhysicalData::IsReflect — [L139–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L139-L196)

`BOOL CPhysicalData::IsReflect ( const D3DXVECTOR3& vTargetPOS, const D3DXVECTOR3& vNorDir, const D3DXVECTOR3& vVector, const int nColl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L142) **call_expression** `D3DXPlaneFromPointNormal ( &sPlane, &vTargetPOS, &vNorDir )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L146) **assignment_expression** `fDis = (sPlane.a*m_vPos_Prev.x) + (sPlane.b*m_vPos_Prev.y) + (sPlane.c*m_vPos_Prev.z) + sPlane.d`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L146) **binary_expression** `(sPlane.a*m_vPos_Prev.x) + (sPlane.b*m_vPos_Prev.y)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L146) **binary_expression** `(sPlane.a*m_vPos_Prev.x) + (sPlane.b*m_vPos_Prev.y) + (sPlane.c*m_vPos_Prev.z)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L146) **binary_expression** `(sPlane.a*m_vPos_Prev.x) + (sPlane.b*m_vPos_Prev.y) + (sPlane.c*m_vPos_Prev.z) + sPlane.d`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L146) **binary_expression** `sPlane.a*m_vPos_Prev.x`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L146) **binary_expression** `sPlane.b*m_vPos_Prev.y`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L146) **binary_expression** `sPlane.c*m_vPos_Prev.z`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L147) **binary_expression** `fDis > 0.f`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L147) **if_statement** `if ( fDis > 0.f )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L150) **assignment_expression** `fDis = (sPlane.a*m_vPos.x) + (sPlane.b*m_vPos.y) + (sPlane.c*m_vPos.z) + sPlane.d`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L150) **binary_expression** `(sPlane.a*m_vPos.x) + (sPlane.b*m_vPos.y)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L150) **binary_expression** `(sPlane.a*m_vPos.x) + (sPlane.b*m_vPos.y) + (sPlane.c*m_vPos.z)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L150) **binary_expression** `(sPlane.a*m_vPos.x) + (sPlane.b*m_vPos.y) + (sPlane.c*m_vPos.z) + sPlane.d`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L150) **binary_expression** `sPlane.a*m_vPos.x`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L150) **binary_expression** `sPlane.b*m_vPos.y`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L150) **binary_expression** `sPlane.c*m_vPos.z`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L152) **binary_expression** `fDis > m_fRadius`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L152) **if_statement** `if ( fDis > m_fRadius )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L152) **return_statement** `return FALSE;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L154) **assignment_expression** `vNor = vNorDir`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L158) **assignment_expression** `fDis = (sPlane.a*m_vPos.x) + (sPlane.b*m_vPos.y) + (sPlane.c*m_vPos.z) + sPlane.d`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L158) **binary_expression** `(sPlane.a*m_vPos.x) + (sPlane.b*m_vPos.y)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L158) **binary_expression** `(sPlane.a*m_vPos.x) + (sPlane.b*m_vPos.y) + (sPlane.c*m_vPos.z)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L158) **binary_expression** `(sPlane.a*m_vPos.x) + (sPlane.b*m_vPos.y) + (sPlane.c*m_vPos.z) + sPlane.d`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L158) **binary_expression** `sPlane.a*m_vPos.x`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L158) **binary_expression** `sPlane.b*m_vPos.y`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L158) **binary_expression** `sPlane.c*m_vPos.z`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L159) **binary_expression** `fDis < -m_fRadius`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L159) **if_statement** `if ( fDis < -m_fRadius )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L159) **return_statement** `return FALSE;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L159) **unary_expression** `-m_fRadius`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L161) **assignment_expression** `vNor = -vNorDir`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L161) **unary_expression** `-vNorDir`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L166) **binary_expression** `vNor*m_fRadius`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L166) **binary_expression** `vTargetPOS + (vNor*m_fRadius)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L166) **init_declarator** `vPos1 = vTargetPOS + (vNor*m_fRadius)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L167) **binary_expression** `vPos1 + vVector`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L167) **init_declarator** `vPos2 = vPos1 + vVector`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L169) **call_expression** `D3DXPlaneIntersectLine ( &vPos, &sPlane, &vPos1, &vPos2 )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L169) **if_statement** `if ( D3DXPlaneIntersectLine ( &vPos, &sPlane, &vPos1, &vPos2 ) )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L172) **assignment_expression** `vPos = vPos1 - vPos`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L172) **binary_expression** `vPos1 - vPos`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L173) **assignment_expression** `vPos = vTargetPOS + vPos`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L173) **binary_expression** `vTargetPOS + vPos`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L176) **binary_expression** `nColl > 10`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L176) **if_statement** `if ( nColl > 10 )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L179) **assignment_expression** `m_vPos_Prev = vPos`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L180) **assignment_expression** `m_vPos = vPos`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L182) **assignment_expression** `m_emObjectMove = EMOM_DONTMOVE`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L183) **assignment_expression** `m_emBestHigh = EMBH_NAVER`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L185) **return_statement** `return FALSE;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L189) **call_expression** `IsReflect ( vPos, vNor )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L189) **if_statement** `if ( IsReflect ( vPos, vNor ) )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L189) **return_statement** `return TRUE;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L190) **return_statement** `return FALSE;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L194) **return_statement** `return FALSE;`

### CPhysicalData::IsReflect — [L198–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L198-L338)

`BOOL CPhysicalData::IsReflect ( const D3DXVECTOR3& vTargetPOS, const D3DXVECTOR3& vTargetNOR )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L206) **if_statement** `if ( m_vInitVelocity.x )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L208) **assignment_expression** `fTime = (vTargetPOS.x-m_vInitPos.x)/m_vInitVelocity.x`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L208) **binary_expression** `(vTargetPOS.x-m_vInitPos.x)/m_vInitVelocity.x`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L208) **binary_expression** `vTargetPOS.x-m_vInitPos.x`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L210) **if_statement** `if ( m_vInitVelocity.z )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L212) **assignment_expression** `fTime = (vTargetPOS.z-m_vInitPos.z)/m_vInitVelocity.z`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L212) **binary_expression** `(vTargetPOS.z-m_vInitPos.z)/m_vInitVelocity.z`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L212) **binary_expression** `vTargetPOS.z-m_vInitPos.z`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L214) **binary_expression** `m_fHighY < vTargetPOS.y`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L214) **if_statement** `if ( m_fHighY < vTargetPOS.y )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L218) **assignment_expression** `m_fTime = 0.f`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L219) **assignment_expression** `m_vInitPos = vTargetPOS + (vTargetNOR*m_fRadius)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L219) **binary_expression** `vTargetNOR*m_fRadius`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L219) **binary_expression** `vTargetPOS + (vTargetNOR*m_fRadius)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L220) **assignment_expression** `m_vPos_Prev = m_vInitPos`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L221) **assignment_expression** `m_vPos = m_vInitPos`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L222) **assignment_expression** `m_vInitVelocity = D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L222) **call_expression** `D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L223) **assignment_expression** `m_vVelocity = m_vInitVelocity`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L224) **call_expression** `ComPuteHighData ()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L226) **return_statement** `return FALSE;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L233) **assignment_expression** `fData = (2.f*(m_fHighY-vTargetPOS.y))/GRAVITY`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L233) **binary_expression** `(2.f*(m_fHighY-vTargetPOS.y))/GRAVITY`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L233) **binary_expression** `2.f*(m_fHighY-vTargetPOS.y)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L233) **binary_expression** `m_fHighY-vTargetPOS.y`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L234) **assignment_expression** `fTime = sqrtf( fData )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L234) **call_expression** `sqrtf( fData )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L236) **binary_expression** `m_emBestHigh == EMBH_NONE`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L236) **if_statement** `if ( m_emBestHigh == EMBH_NONE )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L238) **assignment_expression** `fTime = m_fHighTime - fTime`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L238) **binary_expression** `m_fHighTime - fTime`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L251) **call_expression** `ComPuteVelocity ( vVelocity, fTime )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L253) **assignment_expression** `fPowerXZ = sqrtf( (vVelocity.x*vVelocity.x)+(vVelocity.y*vVelocity.y)+(vVelocity.z*vVelocity.z) )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L253) **binary_expression** `(vVelocity.x*vVelocity.x)+(vVelocity.y*vVelocity.y)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L253) **binary_expression** `(vVelocity.x*vVelocity.x)+(vVelocity.y*vVelocity.y)+(vVelocity.z*vVelocity.z)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L253) **binary_expression** `vVelocity.x*vVelocity.x`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L253) **binary_expression** `vVelocity.y*vVelocity.y`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L253) **binary_expression** `vVelocity.z*vVelocity.z`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L253) **call_expression** `sqrtf( (vVelocity.x*vVelocity.x)+(vVelocity.y*vVelocity.y)+(vVelocity.z*vVelocity.z) )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L255) **call_expression** `D3DXVec3Normalize ( &vDir, &vVelocity )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L260) **init_declarator** `_vDir = -vDir`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L260) **unary_expression** `-vDir`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L261) **call_expression** `D3DXVec3Dot ( &_vDir, &vTargetNOR )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L261) **init_declarator** `fDot3 = D3DXVec3Dot ( &_vDir, &vTargetNOR )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L265) **assignment_expression** `vDir = 2 * fDot3 * vTargetNOR + vDir`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L265) **binary_expression** `2 * fDot3`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L265) **binary_expression** `2 * fDot3 * vTargetNOR`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L265) **binary_expression** `2 * fDot3 * vTargetNOR + vDir`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L266) **call_expression** `D3DXVec3Normalize ( &vDir, &vDir )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L268) **assignment_expression** `fTime = m_fTime - fTime`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L268) **binary_expression** `m_fTime - fTime`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L272) **assignment_expression** `m_fTime = 0.f`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L273) **assignment_expression** `m_vInitPos = vTargetPOS`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L274) **assignment_expression** `m_vPos_Prev = m_vInitPos`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L275) **assignment_expression** `m_vPos = m_vInitPos`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L276) **assignment_expression** `m_vInitVelocity.x = vDir.x*fPowerXZ`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L276) **binary_expression** `vDir.x*fPowerXZ`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L277) **assignment_expression** `m_vInitVelocity.y = vDir.y*fPowerXZ`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L277) **binary_expression** `vDir.y*fPowerXZ`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L278) **assignment_expression** `m_vInitVelocity.z = vDir.z*fPowerXZ`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L278) **binary_expression** `vDir.z*fPowerXZ`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L281) **assignment_expression** `m_vVelocity = m_vInitVelocity`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L282) **call_expression** `ComPuteHighData ()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L284) **call_expression** `FrameMove ( fTime )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L315) **assignment_expression** `m_vPos.x = m_vInitPos.x + (m_vInitVelocity.x*m_fTime)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L315) **binary_expression** `m_vInitPos.x + (m_vInitVelocity.x*m_fTime)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L315) **binary_expression** `m_vInitVelocity.x*m_fTime`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L316) **assignment_expression** `m_vPos.z = m_vInitPos.z + (m_vInitVelocity.z*m_fTime)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L316) **binary_expression** `m_vInitPos.z + (m_vInitVelocity.z*m_fTime)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L316) **binary_expression** `m_vInitVelocity.z*m_fTime`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L317) **assignment_expression** `m_vPos.y = m_vInitPos.y + (m_vInitVelocity.y*m_fTime) - (0.5f*GRAVITY*m_fTime*m_fTime)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L317) **binary_expression** `0.5f*GRAVITY`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L317) **binary_expression** `0.5f*GRAVITY*m_fTime`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L317) **binary_expression** `0.5f*GRAVITY*m_fTime*m_fTime`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L317) **binary_expression** `m_vInitPos.y + (m_vInitVelocity.y*m_fTime)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L317) **binary_expression** `m_vInitPos.y + (m_vInitVelocity.y*m_fTime) - (0.5f*GRAVITY*m_fTime*m_fTime)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L317) **binary_expression** `m_vInitVelocity.y*m_fTime`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L318) **call_expression** `CheckObjectMove ()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L337) **return_statement** `return TRUE;`

### CHECK_SKY_GROUND — [L347–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L347-L362)

`BOOL CHECK_SKY_GROUND ( float fElapsedTime, float& fPos, float& fTar, float& fDir, float& fVelocity )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L349) **call_expression** `fabsf(fDir)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L349) **init_declarator** `_fDir = fabsf(fDir)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L350) **assignment_expression** `_fDir = _fDir*fVelocity`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L350) **binary_expression** `_fDir*fVelocity`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L352) **binary_expression** `fTar - fPos`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L352) **init_declarator** `fDistance = fTar - fPos`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L353) **assignment_expression** `fDistance = fabsf(fDistance)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L353) **call_expression** `fabsf(fDistance)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L355) **binary_expression** `(_fDir<1.f) && (fDistance<1.f)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L355) **binary_expression** `_fDir<1.f`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L355) **binary_expression** `fDistance<1.f`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L355) **if_statement** `if ( (_fDir<1.f) && (fDistance<1.f) )`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L357) **assignment_expression** `fDir = 0.f`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L358) **return_statement** `return FALSE;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L361) **return_statement** `return TRUE;`

### COMPUTE_DIR_V — [L430–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L430-L456)

`D3DXVECTOR3 COMPUTE_DIR_V ( const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd, const float& fVelocity )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L436) **binary_expression** `vEnd - vStart`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L436) **init_declarator** `vDir = vEnd - vStart`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L437) **binary_expression** `(vDir.x*vDir.x) + (vDir.z*vDir.z)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L437) **binary_expression** `vDir.x*vDir.x`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L437) **binary_expression** `vDir.z*vDir.z`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L437) **call_expression** `sqrtf((vDir.x*vDir.x) + (vDir.z*vDir.z))`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L437) **init_declarator** `fLength = sqrtf((vDir.x*vDir.x) + (vDir.z*vDir.z))`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L439) **binary_expression** `(fLength * GRAVITY) / (fVelocity * fVelocity)`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L439) **binary_expression** `fLength * GRAVITY`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L439) **binary_expression** `fVelocity * fVelocity`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L439) **init_declarator** `fTemp = (fLength * GRAVITY) / (fVelocity * fVelocity)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L441) **assignment_expression** `fTemp = 1.f`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L441) **binary_expression** `fTemp>1.f`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L441) **if_statement** `if ( fTemp>1.f )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L443) **assignment_expression** `fTemp = 0.5f * asinf(fTemp)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L443) **binary_expression** `0.5f * asinf(fTemp)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L443) **call_expression** `asinf(fTemp)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L444) **assignment_expression** `fTemp = (D3DX_PI*0.5f)-fTemp`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L444) **binary_expression** `(D3DX_PI*0.5f)-fTemp`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L444) **binary_expression** `D3DX_PI*0.5f`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L446) **binary_expression** `cosf(fTemp) * fVelocity`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L446) **call_expression** `cosf(fTemp)`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L446) **init_declarator** `fWidth = cosf(fTemp) * fVelocity`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L448) **assignment_expression** `vDir.y = sinf(fTemp) * fVelocity`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L448) **binary_expression** `sinf(fTemp) * fVelocity`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L448) **call_expression** `sinf(fTemp)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L450) **assignment_expression** `vDir.x = (fWidth/fLength)*vDir.x`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L450) **binary_expression** `(fWidth/fLength)*vDir.x`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L450) **binary_expression** `fWidth/fLength`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L451) **assignment_expression** `vDir.z = (fWidth/fLength)*vDir.z`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L451) **binary_expression** `(fWidth/fLength)*vDir.z`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L451) **binary_expression** `fWidth/fLength`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L453) **call_expression** `D3DXVec3Normalize ( &vDir, &vDir )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L455) **return_statement** `return vDir;`

### COMPUTE_DIR_H — [L458–466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L458-L466)

`D3DXVECTOR3 COMPUTE_DIR_H ( const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd, float fHeight )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L460) **binary_expression** `vEnd - vStart`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L460) **init_declarator** `vDir = vEnd - vStart`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L461) **call_expression** `D3DXVec3Normalize ( &vDir, &vDir )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L462) **assignment_expression** `vDir.y += fHeight`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L463) **call_expression** `D3DXVec3Normalize ( &vDir, &vDir )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L465) **return_statement** `return vDir;`

### COMPUTE_POWER — [L468–484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L468-L484)

`float COMPUTE_POWER ( const D3DXVECTOR3& vStart, const D3DXVECTOR3& vEnd, const D3DXVECTOR3& _vDir )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L474) **binary_expression** `(_vDir.x*_vDir.x) + (_vDir.z*_vDir.z)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L474) **binary_expression** `_vDir.x*_vDir.x`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L474) **binary_expression** `_vDir.z*_vDir.z`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L474) **call_expression** `sqrtf((_vDir.x*_vDir.x) + (_vDir.z*_vDir.z))`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L474) **init_declarator** `fLength2 = sqrtf((_vDir.x*_vDir.x) + (_vDir.z*_vDir.z))`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L475) **binary_expression** `_vDir.y/fLength2`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L475) **call_expression** `atanf ( _vDir.y/fLength2 )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L475) **init_declarator** `fAngel = atanf ( _vDir.y/fLength2 )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L477) **binary_expression** `vEnd - vStart`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L477) **init_declarator** `vDir = vEnd - vStart`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L478) **binary_expression** `(vDir.x*vDir.x) + (vDir.z*vDir.z)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L478) **binary_expression** `vDir.x*vDir.x`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L478) **binary_expression** `vDir.z*vDir.z`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L478) **call_expression** `sqrtf((vDir.x*vDir.x) + (vDir.z*vDir.z))`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L478) **init_declarator** `fLength = sqrtf((vDir.x*vDir.x) + (vDir.z*vDir.z))`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L479) **binary_expression** `(fLength * GRAVITY) / sinf ( 2*fAngel )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L479) **binary_expression** `2*fAngel`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L479) **binary_expression** `fLength * GRAVITY`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L479) **call_expression** `sinf ( 2*fAngel )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L479) **init_declarator** `fTemp = (fLength * GRAVITY) / sinf ( 2*fAngel )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L481) **assignment_expression** `fTemp = sqrtf( fTemp )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L481) **call_expression** `sqrtf( fTemp )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L483) **return_statement** `return fTemp;`

### CHECK_PASS — [L486–497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L486-L497)

`BOOL CHECK_PASS ( const D3DXVECTOR3& vInitDir, const D3DXVECTOR3& vPos, const D3DXVECTOR3& vTarget )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L488) **init_declarator** `bUse = FALSE`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L490) **binary_expression** `vTarget - vPos`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L490) **init_declarator** `vDir = vTarget - vPos`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L492) **call_expression** `D3DXVec3Dot ( &vInitDir, &vDir )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L492) **init_declarator** `fDot3 = D3DXVec3Dot ( &vInitDir, &vDir )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L494) **assignment_expression** `bUse = TRUE`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L494) **binary_expression** `fDot3 >= 0.f`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L494) **if_statement** `if ( fDot3 >= 0.f )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L496) **return_statement** `return bUse;`

## Global, member initializer and inline expression evidence
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L11) **binary_expression** `9.8f*10.f`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L11) **init_declarator** `CPhysicalData::GRAVITY = 9.8f*10.f`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L344) **binary_expression** `9.8f*10.f`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L344) **init_declarator** `GRAVITY = 9.8f*10.f`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L345) **init_declarator** `RISE_SOMEPOWER = 0.5f`

## Call-name cross-reference candidates
- [`CheckObjectMove`](../../../symbols/7a.md#sym-7a7d4037b3ca1f76b2a869d062b7ae80892a07f0): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L66), [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L318)
- [`ComPuteHighData`](../../../symbols/a3.md#sym-a37eedc9359b9346e614456eaf075b7e7f3ad626): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L48), [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L224), [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L282)
- [`ComPuteVelocity`](../../../symbols/2c.md#sym-2cec9f897102f9eb0962b8e24a4e84c460979c2a): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L84), [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L251)
- [`D3DXPlaneFromPointNormal`](../../../symbols/2b.md#sym-2bfafe8beaa1324c3ea2f4058130c772e23299fe): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L142)
- [`D3DXPlaneIntersectLine`](../../../symbols/2c.md#sym-2c3bdfdcdd812ee442f91a91fc92e6e3a6cf9040): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L169)
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L112), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L222)
- [`D3DXVec3Dot`](../../../symbols/2e.md#sym-2ecb41fb5aec4e1242d74ace28ff5f5efca6fe0b): [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L261), [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L492)
- [`D3DXVec3Normalize`](../../../symbols/5b.md#sym-5b88d5675080e19eff283f17bfcd066eda6e660c): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L85), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L255), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L266), [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L453), [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L461), [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L463)
- [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799): [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L284)
- [`IsReflect`](../../../symbols/ca.md#sym-ca2b5bdc68de646a703b9aa5c7550138d6071504): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L189)
- [`asinf`](../../../symbols/bb.md#sym-bb3ff8122fd51dddaa28271e1fbd60a91e50e02f): [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L443)
- [`atanf`](../../../symbols/35.md#sym-354f90cd3e799f8267240c07ce6057b80a6bd988): [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L475)
- [`cosf`](../../../symbols/a5.md#sym-a5206deb29edd1d059475b85fbbecaba559e94f8): [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L446)
- [`fabsf`](../../../symbols/02.md#sym-0279982cfc65cf4121b26844915475264fec4ee8): [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L349), [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L353)
- [`sinf`](../../../symbols/ae.md#sym-ae6d3be1637e6a453fc73f7f7743c351e309c58b): [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L448), [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L479)
- [`sqrtf`](../../../symbols/1e.md#sym-1e94f509d29a6859bb305fc501b80fc5b3df4b6c): [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L234), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L253), [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L437), [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L474), [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L478), [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L481)

## Lexical fallback (review macro or parser coverage)
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L128) `else`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L156) `else`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L192) `else`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L228) `else`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp#L240) `else {}`
