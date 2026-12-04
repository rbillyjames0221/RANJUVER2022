# RanSource/Lib_Engine/DxSound/MovableSound.cpp

Source: [RanSource/Lib_Engine/DxSound/MovableSound.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp)

- Encoding: `cp949`; lines: 165
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L2) `MovableSound.h` — relative-exact: [RanSource/Lib_Engine/DxSound/MovableSound.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L3) `SerialFile.h` — basename-candidate: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L4) `DxSoundMan.h` — relative-exact: [RanSource/Lib_Engine/DxSound/DxSoundMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/DxSoundMan.h)

## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L7-L8) **preproc_def** `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L10) **declaration** `WORD SMovSound::m_MovSoundVER = 100;`

## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L6) `#ifdef _DEBUG`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L7) `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L8) `#endif`

## Function list
- [L15–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L15-L22) `SMovSound::SMovSound()` → [`SMovSound`](../../../symbols/30.md#sym-309cce9b106fb708daa488b3b534f5474fcdb55b)
- [L24–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L24-L26) `SMovSound::~SMovSound()` → [`~SMovSound`](../../../symbols/34.md#sym-34074a499e79d8d8f38766d3ed2ec5a6e483553b)
- [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L28-L31) `SMovSound::SMovSound(const SMovSound& rValue) : SSound ( rValue )` → [`SMovSound`](../../../symbols/30.md#sym-309cce9b106fb708daa488b3b534f5474fcdb55b)
- [L33–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L33-L43) `SMovSound& SMovSound::operator= ( const SMovSound& rValue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L45–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L45-L66) `bool SMovSound::Play ()` → [`Play`](../../../symbols/5d.md#sym-5d12bd53552cafc41ca6146c04870df2e1574e13)
- [L68–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L68-L143) `void SMovSound::Update ( const D3DXVECTOR3& vGNowPos, const float& fGBeginTime, const float& fGAge, const float& fGLifeTime )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)
- [L145–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L145-L153) `BOOL SMovSound::SaveSet ( CSerialFile &SFile )` → [`SaveSet`](../../../symbols/35.md#sym-3528bfcbf2d65dbde02ec7851c75cbd9e85a17c2)
- [L155–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L155-L163) `BOOL SMovSound::LoadSet ( basestream &SFile, WORD MovSoundVer, WORD SoundVer )` → [`LoadSet`](../../../symbols/b5.md#sym-b50fc771b4dd6e92b7ba30b3cdba9776a78c7e01)

### SMovSound::SMovSound — [L15–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L15-L22)

`SMovSound::SMovSound()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L17) **assignment_expression** `m_MinRange = 0.0f`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L18) **assignment_expression** `m_MaxRange = 0.0f`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L19) **assignment_expression** `m_fGAgeBACK = 0.0f`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L20) **assignment_expression** `m_bFORCE_STOP = false`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L21) **assignment_expression** `m_bSTARTED = false`

### SMovSound::~SMovSound — [L24–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L24-L26)

`SMovSound::~SMovSound()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SMovSound::SMovSound — [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L28-L31)

`SMovSound::SMovSound(const SMovSound& rValue) : SSound ( rValue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L30) **assignment_expression** `*this = rValue`

### SMovSound::operator= — [L33–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L33-L43)

`SMovSound& SMovSound::operator= ( const SMovSound& rValue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L35) **binary_expression** `this != &rValue`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L35) **if_statement** `if ( this != &rValue )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L37) **assignment_expression** `m_MinRange = rValue.m_MinRange`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L38) **assignment_expression** `m_MaxRange = rValue.m_MaxRange`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L40) **call_expression** `SSound::operator = ( rValue )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L42) **return_statement** `return *this;`

### SMovSound::Play — [L45–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L45-L66)

`bool SMovSound::Play ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L47) **call_expression** `SSound::IsPlaying ()`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L47) **if_statement** `if ( SSound::IsPlaying () )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L47) **return_statement** `return true;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L49) **init_declarator** `bResult = true`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L50) **assignment_expression** `bResult = SSound::Play ()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L50) **call_expression** `SSound::Play ()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L51) **if_statement** `if ( !bResult )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L51) **return_statement** `return false;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L51) **unary_expression** `!bResult`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L53) **call_expression** `DxSoundMan::GetInstance()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L53) **call_expression** `DxSoundMan::GetInstance().IsStereo ()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L53) **if_statement** `if ( DxSoundMan::GetInstance().IsStereo () )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L58) **assignment_expression** `bResult = SSound::SetMinDistance ( m_MinRange, DS3D_DEFERRED )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L58) **call_expression** `SSound::SetMinDistance ( m_MinRange, DS3D_DEFERRED )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L59) **if_statement** `if ( !bResult )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L59) **return_statement** `return false;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L59) **unary_expression** `!bResult`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L61) **assignment_expression** `bResult = SSound::SetMaxDistance ( m_MaxRange, DS3D_DEFERRED )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L61) **call_expression** `SSound::SetMaxDistance ( m_MaxRange, DS3D_DEFERRED )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L62) **if_statement** `if ( !bResult )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L62) **return_statement** `return false;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L62) **unary_expression** `!bResult`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L65) **return_statement** `return true;`

### SMovSound::Update — [L68–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L68-L143)

`void SMovSound::Update ( const D3DXVECTOR3& vGNowPos, const float& fGBeginTime, const float& fGAge, const float& fGLifeTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L71) **call_expression** `IsLoad ()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L71) **if_statement** `if ( IsLoad () )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L73) **binary_expression** `fGAge<m_fGAgeBACK`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L73) **init_declarator** `bRESTART = (fGAge<m_fGAgeBACK)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L74) **assignment_expression** `m_fGAgeBACK = fGAge`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L76) **if_statement** `if ( bRESTART )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L78) **assignment_expression** `m_bFORCE_STOP = false`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L79) **assignment_expression** `m_bSTARTED = false`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L84) **call_expression** `DxSoundMan::GetInstance()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L84) **call_expression** `DxSoundMan::GetInstance().IsSfxMute ()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L84) **if_statement** `if ( DxSoundMan::GetInstance().IsSfxMute () )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L86) **call_expression** `Stop ()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L87) **assignment_expression** `m_bFORCE_STOP = true`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L88) **return_statement** `return ;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L95) **call_expression** `DxSoundMan::GetInstance()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L95) **call_expression** `DxSoundMan::GetInstance().GetListernerPos ( &vListenerPos )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L96) **binary_expression** `vGNowPos - vListenerPos`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L96) **init_declarator** `vDist = vGNowPos - vListenerPos`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L97) **call_expression** `D3DXVec3LengthSq ( &vDist )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L97) **init_declarator** `fDistSq = D3DXVec3LengthSq ( &vDist )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L98) **binary_expression** `DxSoundMan::GetInstance().GET_MAX_DIST_SQ () < fDistSq`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L98) **call_expression** `DxSoundMan::GetInstance()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L98) **call_expression** `DxSoundMan::GetInstance().GET_MAX_DIST_SQ ()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L98) **if_statement** `if ( DxSoundMan::GetInstance().GET_MAX_DIST_SQ () < fDistSq )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L100) **call_expression** `Stop ()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L101) **assignment_expression** `m_bFORCE_STOP = true`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L102) **return_statement** `return ;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L106) **binary_expression** `m_bSTARTED&&!IsPlaying ()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L106) **call_expression** `IsPlaying ()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L106) **init_declarator** `bSOUND_STOPED = m_bSTARTED&&!IsPlaying ()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L106) **unary_expression** `!IsPlaying ()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L107) **binary_expression** `fGAge>=(fGBeginTime+fGLifeTime)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L107) **binary_expression** `fGBeginTime+fGLifeTime`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L107) **init_declarator** `bEFFECT_STOPED = fGAge>=(fGBeginTime+fGLifeTime)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L108) **binary_expression** `bEFFECT_STOPED \|\| bSOUND_STOPED`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L108) **if_statement** `if ( bEFFECT_STOPED \|\| bSOUND_STOPED )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L110) **call_expression** `Stop ()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L111) **assignment_expression** `m_bFORCE_STOP = true`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L113) **return_statement** `return ;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L117) **binary_expression** `fGBeginTime <= fGAge`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L117) **binary_expression** `fGBeginTime <= fGAge && !m_bFORCE_STOP`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L117) **if_statement** `if ( fGBeginTime <= fGAge && !m_bFORCE_STOP )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L117) **unary_expression** `!m_bFORCE_STOP`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L119) **call_expression** `Play ()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L120) **call_expression** `DxSoundMan::GetInstance()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L120) **call_expression** `DxSoundMan::GetInstance().IsStereo ()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L120) **if_statement** `if ( DxSoundMan::GetInstance().IsStereo () )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L122) **call_expression** `DxSoundMan::GetInstance()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L122) **call_expression** `DxSoundMan::GetInstance().CALC_PAN ( vGNowPos )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L122) **init_declarator** `lPan = DxSoundMan::GetInstance().CALC_PAN ( vGNowPos )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L123) **call_expression** `SetPan ( lPan )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L125) **call_expression** `DxSoundMan::GetInstance()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L125) **call_expression** `DxSoundMan::GetInstance().CALC_FADE ( vGNowPos, m_MinRange )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L125) **init_declarator** `fFadeRatio = DxSoundMan::GetInstance().CALC_FADE ( vGNowPos, m_MinRange )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L127) **init_declarator** `lMaxVolume = -DSBVOLUME_MIN`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L127) **unary_expression** `-DSBVOLUME_MIN`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L128) **binary_expression** `DxSoundMan::GetInstance().GetSfxVolume() + lMaxVolume`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L128) **call_expression** `DxSoundMan::GetInstance()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L128) **call_expression** `DxSoundMan::GetInstance().GetSfxVolume()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L128) **call_expression** `float(DxSoundMan::GetInstance().GetSfxVolume() + lMaxVolume)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L128) **init_declarator** `fPostiveVolume = float(DxSoundMan::GetInstance().GetSfxVolume() + lMaxVolume)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L129) **binary_expression** `fFadeRatio * fPostiveVolume`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L129) **init_declarator** `fFadeVolume = fFadeRatio * fPostiveVolume`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L130) **binary_expression** `long( fFadeVolume ) - lMaxVolume`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L130) **call_expression** `long( fFadeVolume )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L130) **init_declarator** `lVolume = long( fFadeVolume ) - lMaxVolume`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L132) **call_expression** `SetVolume ( lVolume )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L136) **call_expression** `SetPosition ( vGNowPos, DS3D_DEFERRED )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L137) **call_expression** `DxSoundMan::GetInstance()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L137) **call_expression** `DxSoundMan::GetInstance().GetSfxVolume ()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L137) **call_expression** `SetVolume ( DxSoundMan::GetInstance().GetSfxVolume () )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L140) **assignment_expression** `m_bSTARTED = true`

### SMovSound::SaveSet — [L145–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L145-L153)

`BOOL SMovSound::SaveSet ( CSerialFile &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L147) **binary_expression** `SFile << m_MinRange`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L148) **binary_expression** `SFile << m_MaxRange`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L150) **call_expression** `SSound::SaveSet ( SFile )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L152) **return_statement** `return TRUE;`

### SMovSound::LoadSet — [L155–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L155-L163)

`BOOL SMovSound::LoadSet ( basestream &SFile, WORD MovSoundVer, WORD SoundVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L157) **binary_expression** `SFile >> m_MinRange`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L158) **binary_expression** `SFile >> m_MaxRange`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L160) **call_expression** `SSound::LoadSet ( SFile, SoundVer )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L162) **return_statement** `return TRUE;`

## Global, member initializer and inline expression evidence
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L10) **init_declarator** `SMovSound::m_MovSoundVER = 100`

## Call-name cross-reference candidates
- [`CALC_FADE`](../../../symbols/19.md#sym-19e0070e40da17fe9c1284011a5726e33e9c1dfd): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L125)
- [`CALC_PAN`](../../../symbols/96.md#sym-96dc2c5a32c33f4b92b4f38472384d604e579b95): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L122)
- [`D3DXVec3LengthSq`](../../../symbols/42.md#sym-4260d59ad0e778b38295382480ffdb703a346519): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L97)
- [`GET_MAX_DIST_SQ`](../../../symbols/9c.md#sym-9ccf13d8b36204a4889a25a8f5bee9e23c658392): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L98)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L53), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L84), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L95), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L98), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L120), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L122), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L125), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L128), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L137)
- [`GetListernerPos`](../../../symbols/1f.md#sym-1f7b2b950d749434d610dc1a19d00913d3deb09d): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L95)
- [`GetSfxVolume`](../../../symbols/40.md#sym-400bf5945d78d8718f1365ba747ea03c11541d82): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L128), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L137)
- [`IsLoad`](../../../symbols/fc.md#sym-fcc8d9188306ed76160d431804f91e111c592ffa): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L71)
- [`IsPlaying`](../../../symbols/a0.md#sym-a084fc2d90f8198fd5ad8f74709b9cb184118c82): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L47), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L106)
- [`IsSfxMute`](../../../symbols/16.md#sym-16b3aa8837cb4e61d5593e1ef10476cbbe20c6a2): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L84)
- [`IsStereo`](../../../symbols/63.md#sym-638e84ca301e415fc48b43d30ee33ba60d2e3dea): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L53), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L120)
- [`LoadSet`](../../../symbols/b5.md#sym-b50fc771b4dd6e92b7ba30b3cdba9776a78c7e01): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L160)
- [`Play`](../../../symbols/5d.md#sym-5d12bd53552cafc41ca6146c04870df2e1574e13): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L50), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L119)
- [`SaveSet`](../../../symbols/35.md#sym-3528bfcbf2d65dbde02ec7851c75cbd9e85a17c2): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L150)
- [`SetMaxDistance`](../../../symbols/d0.md#sym-d035e7eb50467b104efcd645a33acf08d35c1b7c): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L61)
- [`SetMinDistance`](../../../symbols/ed.md#sym-ed5bf3add453db42e7260d3b3a873b19c2b874b7): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L58)
- [`SetPan`](../../../symbols/62.md#sym-622b54002b0d8b6bc6de3f5700938c0a9d883481): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L123)
- [`SetPosition`](../../../symbols/b4.md#sym-b4d50563d15bbabecc5a80b480ee8fd0952e3f83): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L136)
- [`SetVolume`](../../../symbols/90.md#sym-90c5a96cc56b9d2dd874df06ef92ee4a470817aa): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L132), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L137)
- [`Stop`](../../../symbols/9e.md#sym-9e253470c876ee6d5c720eb777aeb82d4c26e28f): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L86), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L100), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L110)
- [`float`](../../../symbols/68.md#sym-685e80366130387cb75c055248326976d16fdf8d): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L128)
- [`long`](../../../symbols/bd.md#sym-bd3027fa569ea15ca76d84db21c67e2d514c1a5a): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L130)
- [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L40)

## Lexical fallback (review macro or parser coverage)
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L56) `else`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp#L134) `else`
