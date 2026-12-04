# RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp

Source: [RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp)

- Encoding: `cp949`; lines: 402
- Parsed function definitions: 22; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L2) `StaticSoundMan.h` — relative-exact: [RanSource/Lib_Engine/DxSound/StaticSoundMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L4) `SerialFile.h` — basename-candidate: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L5) `DxSoundMan.h` — relative-exact: [RanSource/Lib_Engine/DxSound/DxSoundMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/DxSoundMan.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L6) `EditMeshs.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/EditMeshs.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/EditMeshs.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L7) `../DxCommon/DxViewPort.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)

## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L10-L11) **preproc_def** `#define new DEBUG_NEW`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L13) **declaration** `WORD SVecSound::m_VecSoundVER = 102;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L14) **declaration** `WORD CStaticSoundMan::m_StaticSoundManVER = 100;`

## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L9) `#ifdef _DEBUG`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L10) `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L11) `#endif`

## Function list
- [L18–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L18-L26) `SVecSound::SVecSound() : m_pNext(NULL) , m_MinRange(0.0f) , m_MaxRange(0.0f) , m_CurrentTime(0.0f) , m_LoopTime(0.0f)` → [`SVecSound`](../../../symbols/9d.md#sym-9d56874f2cec6f2c3fc80c74fd20e7e04fb3dfd7)
- [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L28-L31) `SVecSound::~SVecSound()` → [`~SVecSound`](../../../symbols/e4.md#sym-e4424bb9e129b9ab50aaaf89c9b646a3349e2f42)
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L33-L36) `SVecSound::SVecSound(const SVecSound& rValue) : SSound ( rValue )` → [`SVecSound`](../../../symbols/9d.md#sym-9d56874f2cec6f2c3fc80c74fd20e7e04fb3dfd7)
- [L38–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L38-L59) `SVecSound& SVecSound::operator= ( const SVecSound& rValue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L61–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L61-L90) `bool SVecSound::Play ()` → [`Play`](../../../symbols/5d.md#sym-5d12bd53552cafc41ca6146c04870df2e1574e13)
- [L92–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L92-L104) `BOOL SVecSound::SaveSet ( CSerialFile &SFile )` → [`SaveSet`](../../../symbols/35.md#sym-3528bfcbf2d65dbde02ec7851c75cbd9e85a17c2)
- [L106–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L106-L130) `BOOL SVecSound::LoadSet ( CSerialFile &SFile, WORD VecSoundVer, WORD SoundVer )` → [`LoadSet`](../../../symbols/b5.md#sym-b50fc771b4dd6e92b7ba30b3cdba9776a78c7e01)
- [L132–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L132-L136) `BOOL SVecSound::IsDetectDivision ( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )` → [`IsDetectDivision`](../../../symbols/2d.md#sym-2d006c0c2da7b27b8fd5feb142463cbc1b79c503)
- [L138–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L138-L141) `OBJAABB*SVecSound::GetNext ()` → [`GetNext`](../../../symbols/29.md#sym-2978b3aecbb61edf38df141820e36ba96a5c8b88)
- [L150–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L150-L160) `CStaticSoundMan::CStaticSoundMan () : m_VecSoundCount(0) , m_pVecSoundHead(NULL) , m_bRenderRange(FALSE) , m_bEnableSound(TRUE) , m_pVecSoundTree(NULL) , m_bDSPName(FALSE) , m_VecSoundNewCount(0) , m_VecSoundOldCount(0)` → [`CStaticSoundMan`](../../../symbols/b5.md#sym-b5d5aa40bcf045bcfb6fa0e22306799aa98c88b8)
- [L162–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L162-L165) `CStaticSoundMan::~CStaticSoundMan()` → [`~CStaticSoundMan`](../../../symbols/4f.md#sym-4f2d30a9c97314f320516d3499dac37dbc94a221)
- [L167–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L167-L175) `BOOL CStaticSoundMan::AddVecSound ( SVecSound *pVecSound )` → [`AddVecSound`](../../../symbols/ce.md#sym-ce3a977cde3cfa483fac3785e473a08e81448ef0)
- [L177–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L177-L222) `BOOL CStaticSoundMan::DelVecSound ( char *szSoundName )` → [`DelVecSound`](../../../symbols/cc.md#sym-cc3f744c29bc264e0a713540a0235e507cff33e8)
- [L224–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L224-L231) `void CStaticSoundMan::EnableSound ( BOOL bEnableSound )` → [`EnableSound`](../../../symbols/96.md#sym-96e17c52b50bf85e5ac09d951f88a85354d7dcf0)
- [L233–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L233-L245) `SVecSound* CStaticSoundMan::GetVecSound ( const char* szSoundName )` → [`GetVecSound`](../../../symbols/95.md#sym-952a1e0fade1ae40856b9e9b5511b23c7949b602)
- [L247–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L247-L283) `void CStaticSoundMan::Clone_MouseShift( LPD3DXMATRIX& pMatrix )` → [`Clone_MouseShift`](../../../symbols/49.md#sym-4947378ca2fd7b9dbd7e454b60c1717cbc09c2d2)
- [L285–296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L285-L296) `void CStaticSoundMan::SetObjRotate90()` → [`SetObjRotate90`](../../../symbols/ff.md#sym-ff4f134bd55d101cdbeddc91d7936ebc6fef0cfc)
- [L298–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L298-L331) `void CStaticSoundMan::Render ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L333–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L333-L337) `HRESULT CStaticSoundMan::OneTimeSceneInit()` → [`OneTimeSceneInit`](../../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb)
- [L339–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L339-L359) `HRESULT CStaticSoundMan::FinalCleanup()` → [`FinalCleanup`](../../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003)
- [L361–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L361-L383) `BOOL CStaticSoundMan::Import ( CStaticSoundMan::LPCSTATICSOUNDMAN& rpStaticSoundMan )` → [`Import`](../../../symbols/d6.md#sym-d6fbc9d2bdd580e18ed0bc5805dc26db323d6f5f)
- [L385–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L385-L400) `BOOL CStaticSoundMan::SaveSet ( CSerialFile &SFile )` → [`SaveSet`](../../../symbols/35.md#sym-3528bfcbf2d65dbde02ec7851c75cbd9e85a17c2)

### SVecSound::SVecSound — [L18–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L18-L26)

`SVecSound::SVecSound() : m_pNext(NULL) , m_MinRange(0.0f) , m_MaxRange(0.0f) , m_CurrentTime(0.0f) , m_LoopTime(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L25) **call_expression** `SecureZeroMemory( m_szSoundName, sizeof( m_szSoundName ) )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L25) **sizeof_expression** `sizeof( m_szSoundName )`

### SVecSound::~SVecSound — [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L28-L31)

`SVecSound::~SVecSound()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L30) **assignment_expression** `m_pNext = NULL`

### SVecSound::SVecSound — [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L33-L36)

`SVecSound::SVecSound(const SVecSound& rValue) : SSound ( rValue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L35) **assignment_expression** `*this = rValue`

### SVecSound::operator= — [L38–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L38-L59)

`SVecSound& SVecSound::operator= ( const SVecSound& rValue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L40) **binary_expression** `this != &rValue`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L40) **if_statement** `if ( this != &rValue )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L42) **assignment_expression** `m_FramePos = 0`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L43) **call_expression** `StringCchCopy( m_szSoundName, 256, rValue.m_szSoundName )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L45) **assignment_expression** `m_matWorld = rValue.m_matWorld`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L46) **assignment_expression** `m_MinRange = rValue.m_MinRange`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L47) **assignment_expression** `m_MaxRange = rValue.m_MaxRange`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L48) **assignment_expression** `m_LoopTime = rValue.m_LoopTime`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L50) **assignment_expression** `m_CurrentTime = rValue.m_LoopTime`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L51) **assignment_expression** `m_FadeOutRange = rValue.m_FadeOutRange`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L53) **assignment_expression** `m_pNext = rValue.m_pNext`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L55) **call_expression** `SSound::operator = ( rValue )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L58) **return_statement** `return *this;`

### SVecSound::Play — [L61–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L61-L90)

`bool SVecSound::Play ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L63) **call_expression** `SSound::IsPlaying ()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L63) **if_statement** `if ( SSound::IsPlaying () )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L63) **return_statement** `return true;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L65) **init_declarator** `bResult = true`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L66) **assignment_expression** `bResult = SSound::Play ()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L66) **call_expression** `SSound::Play ()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L67) **if_statement** `if ( !bResult )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L67) **return_statement** `return false;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L67) **unary_expression** `!bResult`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L69) **init_declarator** `vPos( m_matWorld._41, m_matWorld._42, m_matWorld._43 )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L71) **call_expression** `DxSoundMan::GetInstance()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L71) **call_expression** `DxSoundMan::GetInstance().IsStereo ()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L71) **if_statement** `if ( DxSoundMan::GetInstance().IsStereo () )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L73) **call_expression** `DxSoundMan::GetInstance()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L73) **call_expression** `DxSoundMan::GetInstance().CALC_PAN ( vPos )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L73) **init_declarator** `& lPan = DxSoundMan::GetInstance().CALC_PAN ( vPos )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L74) **assignment_expression** `bResult = SSound::SetPan ( lPan )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L74) **call_expression** `SSound::SetPan ( lPan )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L75) **if_statement** `if ( !bResult )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L75) **return_statement** `return false;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L75) **unary_expression** `!bResult`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L79) **assignment_expression** `bResult = SSound::SetMinDistance ( m_MinRange, DS3D_DEFERRED )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L79) **call_expression** `SSound::SetMinDistance ( m_MinRange, DS3D_DEFERRED )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L80) **if_statement** `if ( !bResult )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L80) **return_statement** `return false;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L80) **unary_expression** `!bResult`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L82) **assignment_expression** `bResult = SSound::SetMaxDistance ( m_MaxRange, DS3D_DEFERRED )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L82) **call_expression** `SSound::SetMaxDistance ( m_MaxRange, DS3D_DEFERRED )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L83) **if_statement** `if ( !bResult )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L83) **return_statement** `return false;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L83) **unary_expression** `!bResult`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L85) **assignment_expression** `bResult = SSound::SetPosition ( vPos, DS3D_DEFERRED )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L85) **call_expression** `SSound::SetPosition ( vPos, DS3D_DEFERRED )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L86) **if_statement** `if ( !bResult )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L86) **return_statement** `return false;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L86) **unary_expression** `!bResult`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L89) **return_statement** `return true;`

### SVecSound::SaveSet — [L92–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L92-L104)

`BOOL SVecSound::SaveSet ( CSerialFile &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L94) **init_declarator** `vPos( m_matWorld._41, m_matWorld._42, m_matWorld._43 )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L95) **binary_expression** `sizeof ( char ) * 256`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L95) **call_expression** `SFile.WriteBuffer ( m_szSoundName, sizeof ( char ) * 256 )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L95) **sizeof_expression** `sizeof ( char )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L96) **call_expression** `SFile.WriteBuffer ( &vPos, sizeof ( D3DXVECTOR3 ) )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L96) **sizeof_expression** `sizeof ( D3DXVECTOR3 )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L97) **binary_expression** `SFile << m_MinRange`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L98) **binary_expression** `SFile << m_MaxRange`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L99) **binary_expression** `SFile << m_LoopTime`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L101) **call_expression** `SSound::SaveSet ( SFile )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L103) **return_statement** `return TRUE;`

### SVecSound::LoadSet — [L106–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L106-L130)

`BOOL SVecSound::LoadSet ( CSerialFile &SFile, WORD VecSoundVer, WORD SoundVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L109) **binary_expression** `sizeof ( char ) * 256`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L109) **call_expression** `SFile.ReadBuffer ( m_szSoundName, sizeof ( char ) * 256 )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L109) **sizeof_expression** `sizeof ( char )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L110) **call_expression** `SFile.ReadBuffer ( &vPos, sizeof ( D3DXVECTOR3 ) )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L110) **sizeof_expression** `sizeof ( D3DXVECTOR3 )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L111) **binary_expression** `SFile >> m_MinRange`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L112) **binary_expression** `SFile >> m_MaxRange`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L113) **binary_expression** `SFile >> m_LoopTime`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L115) **assignment_expression** `m_CurrentTime = m_LoopTime`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L117) **binary_expression** `VecSoundVer == 101`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L117) **if_statement** `if ( VecSoundVer == 101 )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L120) **call_expression** `SFile.ReadBuffer ( &lVolume, sizeof ( long ) )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L120) **sizeof_expression** `sizeof ( long )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L123) **call_expression** `SSound::LoadSet ( SFile, SoundVer )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L125) **assignment_expression** `m_matWorld._41 = vPos.x`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L126) **assignment_expression** `m_matWorld._42 = vPos.y`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L127) **assignment_expression** `m_matWorld._43 = vPos.z`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L129) **return_statement** `return TRUE;`

### SVecSound::IsDetectDivision — [L132–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L132-L136)

`BOOL SVecSound::IsDetectDivision ( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L134) **init_declarator** `vPos( m_matWorld._41, m_matWorld._42, m_matWorld._43 )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L135) **call_expression** `COLLISION::IsWithInPoint ( vDivMax, vDivMin, vPos )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L135) **return_statement** `return COLLISION::IsWithInPoint ( vDivMax, vDivMin, vPos );`

### SVecSound::GetNext — [L138–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L138-L141)

`OBJAABB*SVecSound::GetNext ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L140) **return_statement** `return m_pNext;`

### CStaticSoundMan::CStaticSoundMan — [L150–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L150-L160)

`CStaticSoundMan::CStaticSoundMan () : m_VecSoundCount(0) , m_pVecSoundHead(NULL) , m_bRenderRange(FALSE) , m_bEnableSound(TRUE) , m_pVecSoundTree(NULL) , m_bDSPName(FALSE) , m_VecSoundNewCount(0) , m_VecSoundOldCount(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CStaticSoundMan::~CStaticSoundMan — [L162–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L162-L165)

`CStaticSoundMan::~CStaticSoundMan()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L164) **call_expression** `FinalCleanup()`

### CStaticSoundMan::AddVecSound — [L167–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L167-L175)

`BOOL CStaticSoundMan::AddVecSound ( SVecSound *pVecSound )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L169) **assignment_expression** `pVecSound->m_pNext = m_pVecSoundHead`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L170) **assignment_expression** `m_pVecSoundHead = pVecSound`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L172) **update_expression** `m_VecSoundCount++`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L174) **return_statement** `return TRUE;`

### CStaticSoundMan::DelVecSound — [L177–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L177-L222)

`BOOL CStaticSoundMan::DelVecSound ( char *szSoundName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L179) **if_statement** `if ( !m_pVecSoundHead )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L179) **unary_expression** `!m_pVecSoundHead`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L181) **return_statement** `return FALSE;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L184) **init_declarator** `pBack = NULL`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L184) **init_declarator** `pCur = m_pVecSoundHead`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L185) **call_expression** `strcmp(pCur->m_szSoundName,szSoundName)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L185) **if_statement** `if ( !strcmp(pCur->m_szSoundName,szSoundName) )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L185) **unary_expression** `!strcmp(pCur->m_szSoundName,szSoundName)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L187) **assignment_expression** `m_pVecSoundHead = m_pVecSoundHead->m_pNext`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L188) **assignment_expression** `pCur->m_pNext = NULL`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L189) **call_expression** `SAFE_DELETE(pCur)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L190) **update_expression** `m_VecSoundCount--`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L192) **assignment_expression** `m_VecSoundNewCount = 0`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L193) **assignment_expression** `m_VecSoundOldCount = 0`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L194) **call_expression** `COLLISION::MakeAABBTree ( GetOBJAABBNode(), GetVecSoundHead() )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L194) **call_expression** `GetOBJAABBNode()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L194) **call_expression** `GetVecSoundHead()`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L196) **return_statement** `return TRUE;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L199) **assignment_expression** `pBack = m_pVecSoundHead`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L200) **assignment_expression** `pCur = m_pVecSoundHead->m_pNext`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L201) **while_statement** `while ( pCur )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L203) **call_expression** `strcmp(pCur->m_szSoundName,szSoundName)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L203) **if_statement** `if ( !strcmp(pCur->m_szSoundName,szSoundName) )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L203) **unary_expression** `!strcmp(pCur->m_szSoundName,szSoundName)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L205) **assignment_expression** `pBack->m_pNext = pCur->m_pNext`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L206) **assignment_expression** `pCur->m_pNext = NULL`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L207) **call_expression** `SAFE_DELETE(pCur)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L208) **update_expression** `m_VecSoundCount--`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L210) **assignment_expression** `m_VecSoundNewCount = 0`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L211) **assignment_expression** `m_VecSoundOldCount = 0`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L212) **call_expression** `COLLISION::MakeAABBTree ( GetOBJAABBNode(), GetVecSoundHead() )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L212) **call_expression** `GetOBJAABBNode()`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L212) **call_expression** `GetVecSoundHead()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L214) **return_statement** `return TRUE;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L217) **assignment_expression** `pBack = pCur`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L218) **assignment_expression** `pCur = pCur->m_pNext`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L221) **return_statement** `return FALSE;`

### CStaticSoundMan::EnableSound — [L224–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L224-L231)

`void CStaticSoundMan::EnableSound ( BOOL bEnableSound )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L226) **assignment_expression** `m_bEnableSound = bEnableSound`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L227) **if_statement** `if ( m_bEnableSound )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L229) **call_expression** `COLLISION::MakeAABBTree ( GetOBJAABBNode(), GetVecSoundHead() )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L229) **call_expression** `GetOBJAABBNode()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L229) **call_expression** `GetVecSoundHead()`

### CStaticSoundMan::GetVecSound — [L233–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L233-L245)

`SVecSound* CStaticSoundMan::GetVecSound ( const char* szSoundName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L235) **init_declarator** `* pVecSound = m_pVecSoundHead`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L236) **while_statement** `while ( pVecSound )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L238) **call_expression** `strcmp(pVecSound->m_szSoundName, szSoundName)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L238) **if_statement** `if ( !strcmp(pVecSound->m_szSoundName, szSoundName) )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L238) **unary_expression** `!strcmp(pVecSound->m_szSoundName, szSoundName)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L239) **return_statement** `return pVecSound;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L241) **assignment_expression** `pVecSound = pVecSound->m_pNext`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L244) **return_statement** `return NULL;`

### CStaticSoundMan::Clone_MouseShift — [L247–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L247-L283)

`void CStaticSoundMan::Clone_MouseShift( LPD3DXMATRIX& pMatrix )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L249) **init_declarator** `* pVecSound = m_pVecSoundHead`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L250) **while_statement** `while( pVecSound )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L252) **binary_expression** `(DWORD)&pVecSound->m_matWorld`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L252) **init_declarator** `dwBuffer = (DWORD)&pVecSound->m_matWorld`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L253) **binary_expression** `dwBuffer == (DWORD)pMatrix`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L253) **cast_expression** `(DWORD)pMatrix`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L253) **if_statement** `if( dwBuffer == (DWORD)pMatrix )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L279) **return_statement** `return;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L281) **assignment_expression** `pVecSound = pVecSound->m_pNext`

### CStaticSoundMan::SetObjRotate90 — [L285–296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L285-L296)

`void CStaticSoundMan::SetObjRotate90()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L288) **binary_expression** `D3DX_PI*0.5f`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L288) **call_expression** `D3DXMatrixRotationY( &matRotate, D3DX_PI*0.5f )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L290) **init_declarator** `* pCur = m_pVecSoundHead`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L291) **while_statement** `while( pCur )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L293) **call_expression** `D3DXMatrixMultiply( &pCur->m_matWorld, &pCur->m_matWorld, &matRotate )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L294) **assignment_expression** `pCur = pCur->m_pNext`

### CStaticSoundMan::Render — [L298–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L298-L331)

`void CStaticSoundMan::Render ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L300) **if_statement** `if ( m_bRenderRange )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L302) **init_declarator** `* pVecSound = m_pVecSoundHead`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L303) **while_statement** `while ( pVecSound )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L305) **if_statement** `if( m_bDSPName )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L308) **init_declarator** `vSrc( pVecSound->m_matWorld._41, pVecSound->m_matWorld._42, pVecSound->m_matWorld._43 )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L311) **call_expression** `D3DXMatrixIdentity( &matIdentity )`
- [L312–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L312-L317) **call_expression** `D3DXVec3Project(&vOut, &vSrc, &DxViewPort::GetInstance().GetViewPort(), &DxViewPort::GetInstance().GetMatProj(), &DxViewPort::GetInstance().GetMatView(), &matIdentity)`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L314) **call_expression** `DxViewPort::GetInstance()`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L314) **call_expression** `DxViewPort::GetInstance().GetViewPort()`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L315) **call_expression** `DxViewPort::GetInstance()`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L315) **call_expression** `DxViewPort::GetInstance().GetMatProj()`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L316) **call_expression** `DxViewPort::GetInstance()`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L316) **call_expression** `DxViewPort::GetInstance().GetMatView()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L319) **call_expression** `CDebugSet::ToPos( vOut.x, vOut.y, "<string>", pVecSound->m_szSoundName )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L323) **call_expression** `pVecSound->GetAABBSize ( vMax, vMin )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L325) **init_declarator** `vPos( pVecSound->m_matWorld._41, pVecSound->m_matWorld._42, pVecSound->m_matWorld._43 )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L326) **call_expression** `EDITMESHS::RENDERSPHERE ( pd3dDevice, vPos, pVecSound->m_MaxRange, NULL, 0xffffff11 )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L327) **call_expression** `EDITMESHS::RENDERSPHERE ( pd3dDevice, vPos, pVecSound->m_MinRange, NULL, 0xffff1111 )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L328) **assignment_expression** `pVecSound = pVecSound->m_pNext`

### CStaticSoundMan::OneTimeSceneInit — [L333–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L333-L337)

`HRESULT CStaticSoundMan::OneTimeSceneInit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L335) **assignment_expression** `m_bEnableSound = TRUE`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L336) **return_statement** `return S_OK;`

### CStaticSoundMan::FinalCleanup — [L339–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L339-L359)

`HRESULT CStaticSoundMan::FinalCleanup()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L341) **init_declarator** `pCur = m_pVecSoundHead`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L343) **binary_expression** `pCur != NULL`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L343) **while_statement** `while ( pCur != NULL )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L345) **assignment_expression** `m_pVecSoundHead = m_pVecSoundHead->m_pNext`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L346) **delete_expression** `delete pCur`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L347) **assignment_expression** `pCur = m_pVecSoundHead`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L350) **assignment_expression** `m_pVecSoundHead = NULL`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L351) **call_expression** `SAFE_DELETE(m_pVecSoundTree)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L353) **assignment_expression** `m_VecSoundNewCount = 0`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L354) **assignment_expression** `m_VecSoundOldCount = 0`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L356) **assignment_expression** `m_VecSoundCount = 0`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L358) **return_statement** `return S_OK;`

### CStaticSoundMan::Import — [L361–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L361-L383)

`BOOL CStaticSoundMan::Import ( CStaticSoundMan::LPCSTATICSOUNDMAN& rpStaticSoundMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L363) **init_declarator** `pCur = m_pVecSoundHead`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L364) **init_declarator** `pNew = NULL`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L366) **binary_expression** `pCur != NULL`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L366) **while_statement** `while ( pCur != NULL )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L368) **assignment_expression** `pNew = new SVecSound`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L368) **new_expression** `new SVecSound`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L370) **assignment_expression** `*pNew = *pCur`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L371) **assignment_expression** `pNew->m_pNext = NULL`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L373) **call_expression** `rpStaticSoundMan->AddVecSound ( pNew )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L375) **assignment_expression** `pCur = pCur->m_pNext`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L379) **call_expression** `rpStaticSoundMan->GetOBJAABBNode()`
- [L379–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L379-L380) **call_expression** `COLLISION::MakeAABBTree ( rpStaticSoundMan->GetOBJAABBNode(), rpStaticSoundMan->GetVecSoundHead() )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L380) **call_expression** `rpStaticSoundMan->GetVecSoundHead()`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L382) **return_statement** `return TRUE;`

### CStaticSoundMan::SaveSet — [L385–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L385-L400)

`BOOL CStaticSoundMan::SaveSet ( CSerialFile &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L387) **binary_expression** `SFile << m_StaticSoundManVER`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L388) **binary_expression** `SFile << SVecSound::m_VecSoundVER`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L389) **binary_expression** `SFile << SSound::m_SoundVER`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L391) **binary_expression** `SFile << m_VecSoundCount`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L393) **init_declarator** `*pCur = m_pVecSoundHead`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L394) **assignment_expression** `pCur = pCur->m_pNext`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L394) **binary_expression** `i < (int)m_VecSoundCount`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L394) **cast_expression** `(int)m_VecSoundCount`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L394) **for_statement** `for ( int i = 0; i < (int)m_VecSoundCount; i++, pCur = pCur->m_pNext )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L394) **init_declarator** `i = 0`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L394) **update_expression** `i++`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L396) **call_expression** `pCur->SaveSet ( SFile )`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L399) **return_statement** `return TRUE;`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L13) **init_declarator** `SVecSound::m_VecSoundVER = 102`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L14) **init_declarator** `CStaticSoundMan::m_StaticSoundManVER = 100`

## Call-name cross-reference candidates
- [`AddVecSound`](../../../symbols/ce.md#sym-ce3a977cde3cfa483fac3785e473a08e81448ef0): [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L373)
- [`CALC_PAN`](../../../symbols/96.md#sym-96dc2c5a32c33f4b92b4f38472384d604e579b95): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L73)
- [`D3DXMatrixIdentity`](../../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L311)
- [`D3DXMatrixMultiply`](../../../symbols/24.md#sym-249bdaa27ba4d76a1094804d2dd509339bb0fc29): [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L293)
- [`D3DXMatrixRotationY`](../../../symbols/85.md#sym-85ea85ca4ea35a7c6a8c94fbce8c0c527cace533): [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L288)
- [`D3DXVec3Project`](../../../symbols/f0.md#sym-f0d0940e5667e6b024a9c536764ab304b3245485): [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L312)
- [`FinalCleanup`](../../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L164)
- [`GetAABBSize`](../../../symbols/89.md#sym-8957c64d8b540f246f788b13ea31481167306ef6): [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L323)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L71), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L73), [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L314), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L315), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L316)
- [`GetMatProj`](../../../symbols/3b.md#sym-3b333cd31d405b5747fa6172df02bdb0e0fa1d00): [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L315)
- [`GetMatView`](../../../symbols/ce.md#sym-ced99aa07d427eafc93574e0342f035e0eee0a4d): [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L316)
- [`GetOBJAABBNode`](../../../symbols/c2.md#sym-c2a0f9b96b97982435d051852d7d5f62973d239a): [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L194), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L212), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L229), [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L379)
- [`GetVecSoundHead`](../../../symbols/8d.md#sym-8df7b90fc3bb8ca61eec14fff9e1044204dca3d1): [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L194), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L212), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L229), [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L380)
- [`GetViewPort`](../../../symbols/2b.md#sym-2bfc695659e6cf436e3441a03f88864d7229afe5): [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L314)
- [`IsPlaying`](../../../symbols/a0.md#sym-a084fc2d90f8198fd5ad8f74709b9cb184118c82): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L63)
- [`IsStereo`](../../../symbols/63.md#sym-638e84ca301e415fc48b43d30ee33ba60d2e3dea): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L71)
- [`IsWithInPoint`](../../../symbols/64.md#sym-6495633a2e0868b760cdc675032dbcde11dd88c1): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L135)
- [`LoadSet`](../../../symbols/b5.md#sym-b50fc771b4dd6e92b7ba30b3cdba9776a78c7e01): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L123)
- [`MakeAABBTree`](../../../symbols/52.md#sym-52ccaae0f72313ace2d2ddd77860f19fa4a2d91d): [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L194), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L212), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L229), [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L379)
- [`Play`](../../../symbols/5d.md#sym-5d12bd53552cafc41ca6146c04870df2e1574e13): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L66)
- [`RENDERSPHERE`](../../../symbols/94.md#sym-94634f29db03175bd278d05eb804684a1708f5c8): [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L326), [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L327)
- [`ReadBuffer`](../../../symbols/f1.md#sym-f1e077638634abc3662a6f0c89d3f406f31baa23): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L109), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L110), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L120)
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L189), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L207), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L351)
- [`SaveSet`](../../../symbols/35.md#sym-3528bfcbf2d65dbde02ec7851c75cbd9e85a17c2): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L101), [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L396)
- [`SecureZeroMemory`](../../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L25)
- [`SetMaxDistance`](../../../symbols/d0.md#sym-d035e7eb50467b104efcd645a33acf08d35c1b7c): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L82)
- [`SetMinDistance`](../../../symbols/ed.md#sym-ed5bf3add453db42e7260d3b3a873b19c2b874b7): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L79)
- [`SetPan`](../../../symbols/62.md#sym-622b54002b0d8b6bc6de3f5700938c0a9d883481): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L74)
- [`SetPosition`](../../../symbols/b4.md#sym-b4d50563d15bbabecc5a80b480ee8fd0952e3f83): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L85)
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L43)
- [`ToPos`](../../../symbols/df.md#sym-df96a97485d4e9ba3dfe3b045b466a1fe1c40513): [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L319)
- [`WriteBuffer`](../../../symbols/09.md#sym-09c7377b67eee34defdc1dd0804c879b090650d2): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L95), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L96)
- [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L55)
- [`strcmp`](../../../symbols/32.md#sym-3289abc05c29277963cd4055ebe06c540bfdc397): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L185), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L203), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L238)

## Lexical fallback (review macro or parser coverage)
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L77) `else`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L138) `OBJAABB*SVecSound::GetNext ()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L167) `BOOL CStaticSoundMan::AddVecSound ( SVecSound *pVecSound )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L177) `BOOL CStaticSoundMan::DelVecSound ( char *szSoundName )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp#L233) `SVecSound* CStaticSoundMan::GetVecSound ( const char* szSoundName )`
