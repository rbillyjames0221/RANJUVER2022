# RanSource/Lib_Network/s_CDbActionGame.cpp

Source: [RanSource/Lib_Network/s_CDbActionGame.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp)

- Encoding: `cp949`; lines: 588
- Parsed function definitions: 28; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L2) `s_CDbAction.h` — relative-exact: [RanSource/Lib_Network/s_CDbAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L4) `s_CSessionServer.h` — relative-exact: [RanSource/Lib_Network/s_CSessionServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L5) `s_CFieldServer.h` — relative-exact: [RanSource/Lib_Network/s_CFieldServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServer.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L6) `s_CAgentServer.h` — relative-exact: [RanSource/Lib_Network/s_CAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServer.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L7) `../Lib_Client/G-Logic/GLCharData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L9) `../Lib_Client/G-Logic/GLogicEx.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLogicEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h)

## Types, fields, declarations, enumerators and macros
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L12-L13) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L11) `#ifdef _DEBUG`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L12) `#define new DEBUG_NEW`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L13) `#endif`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L370) `#if defined(KRT_PARAM)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L408) `#else`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L443) `#endif`

## Function list
- [L21–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L21-L49) `CCreateNewCharacter::CCreateNewCharacter( int nIndex, // 캐릭터 인덱스 DWORD dwUserNum, // 사용자번호 DWORD dwSvrGrp, // 서버그룹번호 CString strChaName, // 캐릭터이름 WORD wSchool, // 캐릭터학교 WORD wHair, // 캐릭터 머리모양 WORD wFace, // 캐릭터 얼굴모양 WORD wHairColor, WORD wSex, float fScaleRange, DWORD dwClient, const char* szUserIP, USHORT uPort )` → [`CCreateNewCharacter`](../../symbols/af.md#sym-afd6e80fe4be2758c835899585b14490f3bca547)
- [L51–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L51-L71) `int CCreateNewCharacter::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L75–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L75-L83) `CDelCharacter::CDelCharacter(int nUserNum, int nChaNum, const char* szPass2, DWORD dwClient, const char* szUserIP, USHORT uPort)` → [`CDelCharacter`](../../symbols/0c.md#sym-0c0d8d124705199cea578e0f6e11d6268d51849a)
- [L85–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L85-L93) `int CDelCharacter::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L98–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L98-L106) `CDaumDelCharacter::CDaumDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)` → [`CDaumDelCharacter`](../../symbols/3a.md#sym-3a39ed908589b74932df360b8072271a457b26af)
- [L108–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L108-L116) `int CDaumDelCharacter::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L121–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L121-L134) `CGspDelCharacter::CGspDelCharacter( int nUserNum, int nChaNum, DWORD dwClient, const TCHAR* szUserIP, USHORT uPort )` → [`CGspDelCharacter`](../../symbols/f5.md#sym-f5351dd1bb6640a03f6ba08acc77e895caaac85f)
- [L136–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L136-L153) `int CGspDelCharacter::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L158–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L158-L166) `CTerraDelCharacter::CTerraDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)` → [`CTerraDelCharacter`](../../symbols/19.md#sym-19c084d6fb771a04018ef9cc844c18385417dc57)
- [L168–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L168-L176) `int CTerraDelCharacter::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L181–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L181-L189) `CExciteDelCharacter::CExciteDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)` → [`CExciteDelCharacter`](../../symbols/3e.md#sym-3e4c7f91dd86b96f84677095469693384e7f21d9)
- [L191–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L191-L199) `int CExciteDelCharacter::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L204–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L204-L212) `CJapanDelCharacter::CJapanDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)` → [`CJapanDelCharacter`](../../symbols/6d.md#sym-6dae25985ec3e4c159c93cc23d6298dfa3f35553)
- [L214–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L214-L222) `int CJapanDelCharacter::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L225–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L225-L233) `CGsDelCharacter::CGsDelCharacter(int nUserNum, int nChaNum, const char* szPass2, DWORD dwClient, const char* szUserIP, USHORT uPort)` → [`CGsDelCharacter`](../../symbols/5e.md#sym-5ea11113d08a45d0d103f3ad3b7be4badd1c8a9c)
- [L235–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L235-L243) `int CGsDelCharacter::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L247–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L247-L255) `CGetChaBAInfo::CGetChaBAInfo(int nUserNum, int nSvrGrp, DWORD dwClient, const char* szUserIP, USHORT uPort)` → [`CGetChaBAInfo`](../../symbols/c3.md#sym-c3a970f6db1eddc11748f8a57804699258bc95a2)
- [L257–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L257-L268) `int CGetChaBAInfo::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L270–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L270-L277) `CGetChaBInfo::CGetChaBInfo(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)` → [`CGetChaBInfo`](../../symbols/23.md#sym-2350505e498b27e9ed3b07291c1685638a841f6d)
- [L279–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L279-L300) `int CGetChaBInfo::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L332–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L332-L349) `void CGetChaInfoAndJoin::Init( DWORD dwClientID, DWORD dwUserID, DWORD dwUserLvl, __time64_t tPREMIUM, __time64_t tCHATBLOCK, DWORD dwServerID, DWORD dwCharID )` → [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L351–468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L351-L468) `int CGetChaInfoAndJoin::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L471–495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L471-L495) `void CGetChaInfoAndJoinField::Init( DWORD dwClientID, DWORD dwUserID, const char* szUID, DWORD dwUserLvl, __time64_t tPREMIUM, __time64_t tCHATBLOCK, DWORD dwServerID, DWORD dwCharID, GLMSG::SNETJOIN2FIELDSERVER::SINFO sINFO )` → [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L508–564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L508-L564) `int CGetChaInfoAndJoinField::Execute ( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L568–571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L568-L571) `CSetCharacterOnline::CSetCharacterOnline(int nChaNum)` → [`CSetCharacterOnline`](../../symbols/35.md#sym-356a0087f89c97c6439ea14d29b55219d10d88f6)
- [L573–576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L573-L576) `int CSetCharacterOnline::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L580–583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L580-L583) `CSetCharacterOffline::CSetCharacterOffline(int nChaNum)` → [`CSetCharacterOffline`](../../symbols/e9.md#sym-e96bcbfb682ab462fbb6a6eccbfbf8fe16452745)
- [L585–588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L585-L588) `int CSetCharacterOffline::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)

### CCreateNewCharacter::CCreateNewCharacter — [L21–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L21-L49)

`CCreateNewCharacter::CCreateNewCharacter( int nIndex, // 캐릭터 인덱스 DWORD dwUserNum, // 사용자번호 DWORD dwSvrGrp, // 서버그룹번호 CString strChaName, // 캐릭터이름 WORD wSchool, // 캐릭터학교 WORD wHair, // 캐릭터 머리모양 WORD wFace, // 캐릭터 얼굴모양 WORD wHairColor, WORD wSex, float fScaleRange, DWORD dwClient, const char* szUserIP, USHORT uPort )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L36) **assignment_expression** `m_nIndex = nIndex`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L37) **assignment_expression** `m_dwUserNum = dwUserNum`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L38) **assignment_expression** `m_dwSvrGrp = dwSvrGrp`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L39) **assignment_expression** `m_strChaName = strChaName`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L40) **assignment_expression** `m_wSchool = wSchool`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L41) **assignment_expression** `m_wHair = wHair`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L42) **assignment_expression** `m_wFace = wFace`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L43) **assignment_expression** `m_wHairColor = wHairColor`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L44) **assignment_expression** `m_wSex = wSex`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L45) **assignment_expression** `m_fScaleRange = fScaleRange`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L46) **assignment_expression** `m_dwClient = dwClient`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L47) **assignment_expression** `m_strUserIP = szUserIP`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L48) **assignment_expression** `m_uPort = uPort`

### CCreateNewCharacter::Execute — [L51–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L51-L71)

`int CCreateNewCharacter::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L53) **init_declarator** `nChaNum = 0`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L55) **cast_expression** `(EMCHARINDEX) m_nIndex`
- [L55–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L55-L64) **call_expression** `NewCharLogic.INIT_NEW_CHAR((EMCHARINDEX) m_nIndex, m_dwUserNum, m_dwSvrGrp, m_strChaName, m_wSchool, m_wHair, m_wFace, m_wHairColor, m_wSex, m_fScaleRange )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L66) **assignment_expression** `nChaNum = COdbcManager::GetInstance()->CreateNewCharacter(&NewCharLogic)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L66) **call_expression** `COdbcManager::GetInstance()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L66) **call_expression** `COdbcManager::GetInstance()->CreateNewCharacter(&NewCharLogic)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L68) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L68) **init_declarator** `* pAgentServer = reinterpret_cast<CAgentServer*> (pServer)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L69) **call_expression** `m_strUserIP.GetString()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L69) **call_expression** `pAgentServer->MsgCreateCharacterBack(nChaNum, m_dwClient, m_dwUserNum, m_strUserIP.GetString(), m_uPort)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L70) **return_statement** `return DB_OK;`

### CDelCharacter::CDelCharacter — [L75–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L75-L83)

`CDelCharacter::CDelCharacter(int nUserNum, int nChaNum, const char* szPass2, DWORD dwClient, const char* szUserIP, USHORT uPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L77) **assignment_expression** `m_nUserNum = nUserNum`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L78) **assignment_expression** `m_nChaNum = nChaNum`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L79) **assignment_expression** `m_strPass2 = szPass2`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L80) **assignment_expression** `m_dwClient = dwClient`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L81) **assignment_expression** `m_strUserIP= szUserIP`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L82) **assignment_expression** `m_uPort = uPort`

### CDelCharacter::Execute — [L85–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L85-L93)

`int CDelCharacter::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L87) **binary_expression** `pServer == NULL`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L87) **if_statement** `if (pServer == NULL)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L87) **return_statement** `return NET_ERROR;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L89) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L89) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L90) **call_expression** `COdbcManager::GetInstance()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L90) **call_expression** `COdbcManager::GetInstance()->DelCharacter(m_nUserNum, m_nChaNum, m_strPass2.GetString())`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L90) **call_expression** `m_strPass2.GetString()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L90) **init_declarator** `nResult = COdbcManager::GetInstance()->DelCharacter(m_nUserNum, m_nChaNum, m_strPass2.GetString())`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L91) **call_expression** `m_strUserIP.GetString()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L91) **call_expression** `pTemp->MsgSndChaDelInfoBack(m_nChaNum, m_nUserNum, nResult, m_dwClient, m_strUserIP.GetString(), m_uPort)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L92) **return_statement** `return NET_OK;`

### CDaumDelCharacter::CDaumDelCharacter — [L98–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L98-L106)

`CDaumDelCharacter::CDaumDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L100) **assignment_expression** `m_nUserNum = nUserNum`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L101) **assignment_expression** `m_nChaNum = nChaNum`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L103) **assignment_expression** `m_dwClient = dwClient`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L104) **assignment_expression** `m_strUserIP = szUserIP`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L105) **assignment_expression** `m_uPort = uPort`

### CDaumDelCharacter::Execute — [L108–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L108-L116)

`int CDaumDelCharacter::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L110) **binary_expression** `pServer == NULL`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L110) **if_statement** `if (pServer == NULL)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L110) **return_statement** `return NET_ERROR;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L112) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L112) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L113) **call_expression** `COdbcManager::GetInstance()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L113) **call_expression** `COdbcManager::GetInstance()->DaumDelCharacter(m_nUserNum, m_nChaNum)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L113) **init_declarator** `nResult = COdbcManager::GetInstance()->DaumDelCharacter(m_nUserNum, m_nChaNum)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L114) **call_expression** `m_strUserIP.GetString()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L114) **call_expression** `pTemp->DaumMsgSndChaDelInfoBack(m_nChaNum, m_nUserNum, nResult, m_dwClient, m_strUserIP.GetString(), m_uPort)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L115) **return_statement** `return NET_OK;`

### CGspDelCharacter::CGspDelCharacter — [L121–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L121-L134)

`CGspDelCharacter::CGspDelCharacter( int nUserNum, int nChaNum, DWORD dwClient, const TCHAR* szUserIP, USHORT uPort )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L128) **assignment_expression** `m_nUserNum = nUserNum`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L129) **assignment_expression** `m_nChaNum = nChaNum`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L131) **assignment_expression** `m_dwClient = dwClient`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L132) **assignment_expression** `m_strUserIP = szUserIP`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L133) **assignment_expression** `m_uPort = uPort`

### CGspDelCharacter::Execute — [L136–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L136-L153)

`int CGspDelCharacter::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L138) **binary_expression** `pServer == NULL`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L138) **if_statement** `if (pServer == NULL)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L138) **return_statement** `return NET_ERROR;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L140) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L140) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L141) **call_expression** `COdbcManager::GetInstance()`
- [L141–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L141-L143) **call_expression** `COdbcManager::GetInstance()->GspDelCharacter( m_nUserNum, m_nChaNum )`
- [L141–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L141-L143) **init_declarator** `nResult = COdbcManager::GetInstance()->GspDelCharacter( m_nUserNum, m_nChaNum )`
- [L144–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L144-L150) **call_expression** `pTemp->GspMsgSndChaDelInfoBack( m_nChaNum, m_nUserNum, nResult, m_dwClient, m_strUserIP.GetString(), m_uPort )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L149) **call_expression** `m_strUserIP.GetString()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L152) **return_statement** `return NET_OK;`

### CTerraDelCharacter::CTerraDelCharacter — [L158–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L158-L166)

`CTerraDelCharacter::CTerraDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L160) **assignment_expression** `m_nUserNum = nUserNum`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L161) **assignment_expression** `m_nChaNum = nChaNum`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L163) **assignment_expression** `m_dwClient = dwClient`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L164) **assignment_expression** `m_strUserIP = szUserIP`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L165) **assignment_expression** `m_uPort = uPort`

### CTerraDelCharacter::Execute — [L168–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L168-L176)

`int CTerraDelCharacter::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L170) **binary_expression** `pServer == NULL`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L170) **if_statement** `if (pServer == NULL)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L170) **return_statement** `return NET_ERROR;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L172) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L172) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L173) **call_expression** `COdbcManager::GetInstance()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L173) **call_expression** `COdbcManager::GetInstance()->TerraDelCharacter(m_nUserNum, m_nChaNum)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L173) **init_declarator** `nResult = COdbcManager::GetInstance()->TerraDelCharacter(m_nUserNum, m_nChaNum)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L174) **call_expression** `m_strUserIP.GetString()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L174) **call_expression** `pTemp->TerraMsgSndChaDelInfoBack(m_nChaNum, m_nUserNum, nResult, m_dwClient, m_strUserIP.GetString(), m_uPort)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L175) **return_statement** `return NET_OK;`

### CExciteDelCharacter::CExciteDelCharacter — [L181–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L181-L189)

`CExciteDelCharacter::CExciteDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L183) **assignment_expression** `m_nUserNum = nUserNum`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L184) **assignment_expression** `m_nChaNum = nChaNum`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L186) **assignment_expression** `m_dwClient = dwClient`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L187) **assignment_expression** `m_strUserIP = szUserIP`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L188) **assignment_expression** `m_uPort = uPort`

### CExciteDelCharacter::Execute — [L191–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L191-L199)

`int CExciteDelCharacter::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L193) **binary_expression** `pServer == NULL`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L193) **if_statement** `if (pServer == NULL)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L193) **return_statement** `return NET_ERROR;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L195) **call_expression** `COdbcManager::GetInstance()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L195) **call_expression** `COdbcManager::GetInstance()->ExciteDelCharacter(m_nUserNum, m_nChaNum)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L195) **init_declarator** `nResult = COdbcManager::GetInstance()->ExciteDelCharacter(m_nUserNum, m_nChaNum)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L196) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L196) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L197) **call_expression** `m_strUserIP.GetString()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L197) **call_expression** `pTemp->ExciteMsgSndChaDelInfoBack(m_nChaNum, m_nUserNum, nResult, m_dwClient, m_strUserIP.GetString(), m_uPort)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L198) **return_statement** `return NET_OK;`

### CJapanDelCharacter::CJapanDelCharacter — [L204–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L204-L212)

`CJapanDelCharacter::CJapanDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L206) **assignment_expression** `m_nUserNum = nUserNum`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L207) **assignment_expression** `m_nChaNum = nChaNum`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L209) **assignment_expression** `m_dwClient = dwClient`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L210) **assignment_expression** `m_strUserIP = szUserIP`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L211) **assignment_expression** `m_uPort = uPort`

### CJapanDelCharacter::Execute — [L214–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L214-L222)

`int CJapanDelCharacter::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L216) **binary_expression** `pServer == NULL`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L216) **if_statement** `if (pServer == NULL)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L216) **return_statement** `return NET_ERROR;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L218) **call_expression** `COdbcManager::GetInstance()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L218) **call_expression** `COdbcManager::GetInstance()->JapanDelCharacter(m_nUserNum, m_nChaNum)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L218) **init_declarator** `nResult = COdbcManager::GetInstance()->JapanDelCharacter(m_nUserNum, m_nChaNum)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L219) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L219) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L220) **call_expression** `m_strUserIP.GetString()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L220) **call_expression** `pTemp->JapanMsgSndChaDelInfoBack(m_nChaNum, m_nUserNum, nResult, m_dwClient, m_strUserIP.GetString(), m_uPort)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L221) **return_statement** `return NET_OK;`

### CGsDelCharacter::CGsDelCharacter — [L225–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L225-L233)

`CGsDelCharacter::CGsDelCharacter(int nUserNum, int nChaNum, const char* szPass2, DWORD dwClient, const char* szUserIP, USHORT uPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L227) **assignment_expression** `m_nUserNum = nUserNum`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L228) **assignment_expression** `m_nChaNum = nChaNum`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L229) **assignment_expression** `m_strPass2 = szPass2`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L230) **assignment_expression** `m_dwClient = dwClient`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L231) **assignment_expression** `m_strUserIP= szUserIP`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L232) **assignment_expression** `m_uPort = uPort`

### CGsDelCharacter::Execute — [L235–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L235-L243)

`int CGsDelCharacter::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L237) **binary_expression** `pServer == NULL`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L237) **if_statement** `if (pServer == NULL)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L237) **return_statement** `return NET_ERROR;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L239) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L239) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L240) **call_expression** `COdbcManager::GetInstance()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L240) **call_expression** `COdbcManager::GetInstance()->GsDelCharacter(m_nUserNum, m_nChaNum )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L240) **init_declarator** `nResult = COdbcManager::GetInstance()->GsDelCharacter(m_nUserNum, m_nChaNum )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L241) **call_expression** `m_strUserIP.GetString()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L241) **call_expression** `pTemp->GsMsgSndChaDelInfoBack(m_nChaNum, m_nUserNum, nResult, m_dwClient, m_strUserIP.GetString(), m_uPort)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L242) **return_statement** `return NET_OK;`

### CGetChaBAInfo::CGetChaBAInfo — [L247–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L247-L255)

`CGetChaBAInfo::CGetChaBAInfo(int nUserNum, int nSvrGrp, DWORD dwClient, const char* szUserIP, USHORT uPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L249) **assignment_expression** `m_nUserNum = nUserNum`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L250) **assignment_expression** `m_nSvrGrp = nSvrGrp`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L252) **assignment_expression** `m_dwClient = dwClient`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L253) **assignment_expression** `m_strUserIP = szUserIP`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L254) **assignment_expression** `m_uPort = uPort`

### CGetChaBAInfo::Execute — [L257–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L257-L268)

`int CGetChaBAInfo::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L259) **binary_expression** `pServer == NULL`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L259) **if_statement** `if (pServer == NULL)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L259) **return_statement** `return NET_ERROR;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L261) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L261) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L262) **assignment_expression** `m_msg.nmg.nType = NET_MSG_CHA_BAINFO`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L263) **call_expression** `COdbcManager::GetInstance()`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L263) **call_expression** `COdbcManager::GetInstance()->GetChaBAInfo(m_nUserNum, m_nSvrGrp, &m_msg)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L265) **call_expression** `m_strUserIP.GetString()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L265) **call_expression** `pTemp->MsgSndChaBasicBAInfoBack(&m_msg, m_dwClient, m_strUserIP.GetString(), m_uPort)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L267) **return_statement** `return NET_OK;`

### CGetChaBInfo::CGetChaBInfo — [L270–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L270-L277)

`CGetChaBInfo::CGetChaBInfo(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L272) **assignment_expression** `m_nUserNum = nUserNum`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L273) **assignment_expression** `m_nChaNum = nChaNum`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L274) **assignment_expression** `m_dwClient = dwClient`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L275) **assignment_expression** `m_strUserIP = szUserIP`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L276) **assignment_expression** `m_uPort = uPort`

### CGetChaBInfo::Execute — [L279–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L279-L300)

`int CGetChaBInfo::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L281) **binary_expression** `pServer == NULL`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L281) **if_statement** `if (pServer == NULL)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L281) **return_statement** `return NET_ERROR;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L283) **binary_expression** `m_nChaNum > 0`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L283) **binary_expression** `m_nUserNum > 0`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L283) **binary_expression** `m_nUserNum > 0 && m_nChaNum > 0`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L283) **if_statement** `if (m_nUserNum > 0 && m_nChaNum > 0)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L285) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L285) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L286) **binary_expression** `COdbcManager::GetInstance()->GetChaBInfo(m_nUserNum, m_nChaNum, &m_msg.Data) == DB_ERROR`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L286) **call_expression** `COdbcManager::GetInstance()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L286) **call_expression** `COdbcManager::GetInstance()->GetChaBInfo(m_nUserNum, m_nChaNum, &m_msg.Data)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L286) **if_statement** `if (COdbcManager::GetInstance()->GetChaBInfo(m_nUserNum, m_nChaNum, &m_msg.Data) == DB_ERROR)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L288) **return_statement** `return NET_ERROR;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L292) **call_expression** `m_strUserIP.GetString()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L292) **call_expression** `pTemp->MsgSndChaBasicInfoBack(&m_msg, m_dwClient, m_strUserIP.GetString(), m_uPort)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L293) **return_statement** `return NET_OK;`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L298) **return_statement** `return NET_ERROR;`

### CGetChaInfoAndJoin::Init — [L332–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L332-L349)

`void CGetChaInfoAndJoin::Init( DWORD dwClientID, DWORD dwUserID, DWORD dwUserLvl, __time64_t tPREMIUM, __time64_t tCHATBLOCK, DWORD dwServerID, DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L341) **assignment_expression** `m_dwClientID = dwClientID`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L343) **assignment_expression** `m_cCharAgData.m_dwUserID = dwUserID`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L344) **assignment_expression** `m_cCharAgData.m_dwUserLvl = dwUserLvl`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L345) **assignment_expression** `m_cCharAgData.m_dwServerID = dwServerID`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L346) **assignment_expression** `m_cCharAgData.m_dwCharID = dwCharID`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L347) **assignment_expression** `m_tPremiumDate = tPREMIUM`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L348) **assignment_expression** `m_tChatBlock = tCHATBLOCK`

### CGetChaInfoAndJoin::Execute — [L351–468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L351-L468)

`int CGetChaInfoAndJoin::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L353) **init_declarator** `nRetCode(0)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L356) **call_expression** `COdbcManager::GetInstance()`
- [L356–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L356-L359) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->GetCharacterInfo( m_cCharAgData.m_dwUserID, m_cCharAgData.m_dwCharID, &m_cCharAgData )`
- [L356–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L356-L359) **call_expression** `COdbcManager::GetInstance()->GetCharacterInfo( m_cCharAgData.m_dwUserID, m_cCharAgData.m_dwCharID, &m_cCharAgData )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L360) **binary_expression** `nRetCode == DB_ERROR`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L360) **if_statement** `if ( nRetCode == DB_ERROR )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L362) **call_expression** `CConsoleMessage::GetInstance()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L362) **call_expression** `CConsoleMessage::GetInstance()->Write ( _T("<string>") )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L362) **call_expression** `_T("<string>")`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L363) **return_statement** `return NET_OK;`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L366) **assignment_expression** `m_cCharAgData.m_tPREMIUM = m_tPremiumDate`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L367) **assignment_expression** `m_cCharAgData.m_tCHATBLOCK = m_tChatBlock`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L372) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->GetChaFriendSMS( m_cCharAgData.m_dwCharID, vecFriendSMS )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L372) **call_expression** `COdbcManager::GetInstance()`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L372) **call_expression** `COdbcManager::GetInstance()->GetChaFriendSMS( m_cCharAgData.m_dwCharID, vecFriendSMS )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L373) **binary_expression** `nRetCode == DB_ERROR`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L373) **if_statement** `if ( nRetCode == DB_ERROR )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L375) **call_expression** `CConsoleMessage::GetInstance()`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L375) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L375) **call_expression** `_T("<string>")`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L376) **return_statement** `return NET_OK;`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L379) **binary_expression** `i<vecFriendSMS.size()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L379) **call_expression** `vecFriendSMS.size()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L379) **for_statement** `for ( size_t i=0; i<vecFriendSMS.size(); ++i )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L379) **init_declarator** `i=0`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L379) **update_expression** `++i`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L381) **init_declarator** `&sFR = vecFriendSMS[i]`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L384) **assignment_expression** `sFRIEND.nCharID = sFR.nChaS`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L385) **assignment_expression** `sFRIEND.nCharFlag = sFR.nChaFlag`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L386) **binary_expression** `CHR_ID_LENGTH+1`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L386) **call_expression** `StringCchCopy( sFRIEND.szCharName, CHR_ID_LENGTH+1, sFR.szCharName )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L387) **call_expression** `StringCchCopy( sFRIEND.szPhoneNumber, SMS_RECEIVER, sFR.szPhoneNumber )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L389) **call_expression** `m_cCharAgData.m_mapFriend.insert( std::make_pair( sFRIEND.szCharName, sFRIEND ) )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L389) **call_expression** `std::make_pair( sFRIEND.szCharName, sFRIEND )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L410) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->GetChaFriend( m_cCharAgData.m_dwCharID, vecFriend )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L410) **call_expression** `COdbcManager::GetInstance()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L410) **call_expression** `COdbcManager::GetInstance()->GetChaFriend( m_cCharAgData.m_dwCharID, vecFriend )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L411) **binary_expression** `nRetCode == DB_ERROR`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L411) **if_statement** `if ( nRetCode == DB_ERROR )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L413) **call_expression** `CConsoleMessage::GetInstance()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L413) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L413) **call_expression** `_T("<string>")`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L414) **return_statement** `return NET_OK;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L417) **binary_expression** `i<vecFriend.size()`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L417) **call_expression** `vecFriend.size()`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L417) **for_statement** `for ( size_t i=0; i<vecFriend.size(); ++i )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L417) **init_declarator** `i=0`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L417) **update_expression** `++i`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L419) **init_declarator** `&sFR = vecFriend[i]`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L422) **assignment_expression** `sFRIEND.nCharID = sFR.nChaS`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L423) **assignment_expression** `sFRIEND.nCharFlag = sFR.nChaFlag`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L424) **binary_expression** `CHR_ID_LENGTH+1`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L424) **call_expression** `StringCchCopy( sFRIEND.szCharName, CHR_ID_LENGTH+1, sFR.szCharName )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L426) **call_expression** `m_cCharAgData.m_mapFriend.insert( std::make_pair( sFRIEND.szCharName, sFRIEND ) )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L426) **call_expression** `std::make_pair( sFRIEND.szCharName, sFRIEND )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L445) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->LogUserAttend( m_cCharAgData.m_dwUserID, m_cCharAgData.m_vecAttend )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L445) **call_expression** `COdbcManager::GetInstance()`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L445) **call_expression** `COdbcManager::GetInstance()->LogUserAttend( m_cCharAgData.m_dwUserID, m_cCharAgData.m_vecAttend )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L446) **binary_expression** `nRetCode == DB_ERROR`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L446) **if_statement** `if ( nRetCode == DB_ERROR )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L448) **call_expression** `CConsoleMessage::GetInstance()`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L448) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L448) **call_expression** `_T("<string>")`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L449) **return_statement** `return NET_OK;`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L455) **assignment_expression** `NetMsg.m_dwClientID = m_dwClientID`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L456) **assignment_expression** `NetMsg.m_pCharAgData = new GLCHARAG_DATA`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L456) **new_expression** `new GLCHARAG_DATA`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L457) **assignment_expression** `*NetMsg.m_pCharAgData = m_cCharAgData`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L460) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L460) **init_declarator** `* pAgentServer = reinterpret_cast<CAgentServer*> (pServer)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L462) **call_expression** `pAgentServer->InsertMsg( m_dwClientID, (char*) &NetMsg )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L462) **cast_expression** `(char*) &NetMsg`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L467) **return_statement** `return NET_OK;`

### CGetChaInfoAndJoinField::Init — [L471–495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L471-L495)

`void CGetChaInfoAndJoinField::Init( DWORD dwClientID, DWORD dwUserID, const char* szUID, DWORD dwUserLvl, __time64_t tPREMIUM, __time64_t tCHATBLOCK, DWORD dwServerID, DWORD dwCharID, GLMSG::SNETJOIN2FIELDSERVER::SINFO sINFO )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L482) **assignment_expression** `m_dwClientID = dwClientID`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L484) **call_expression** `m_cCharData.SetUserID( dwUserID )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L485) **binary_expression** `USR_ID_LENGTH+1`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L485) **call_expression** `StringCchCopy(m_cCharData.m_szUID, USR_ID_LENGTH+1, szUID)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L488) **assignment_expression** `m_cCharData.m_dwUserLvl = dwUserLvl`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L489) **assignment_expression** `m_cCharData.m_dwServerID = dwServerID`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L490) **assignment_expression** `m_cCharData.m_dwCharID = dwCharID`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L491) **assignment_expression** `m_tPremiumDate = tPREMIUM`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L492) **assignment_expression** `m_tChatBlock = tCHATBLOCK`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L494) **assignment_expression** `m_sINFO = sINFO`

### CGetChaInfoAndJoinField::Execute — [L508–564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L508-L564)

`int CGetChaInfoAndJoinField::Execute ( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L511) **call_expression** `COdbcManager::GetInstance()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L511) **call_expression** `m_cCharData.GetUserID()`
- [L511–513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L511-L513) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->GetCharacterInfo(m_cCharData.GetUserID(), (int) m_cCharData.m_dwCharID, &m_cCharData)`
- [L511–513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L511-L513) **call_expression** `COdbcManager::GetInstance()->GetCharacterInfo(m_cCharData.GetUserID(), (int) m_cCharData.m_dwCharID, &m_cCharData)`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L512) **cast_expression** `(int) m_cCharData.m_dwCharID`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L514) **binary_expression** `nRetCode == DB_ERROR`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L514) **if_statement** `if (nRetCode == DB_ERROR)`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L516) **call_expression** `CConsoleMessage::GetInstance()`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L516) **call_expression** `CConsoleMessage::GetInstance()->WriteDatabase( _T("<string>") )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L516) **call_expression** `_T("<string>")`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L517) **return_statement** `return NET_OK;`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L520) **assignment_expression** `m_cCharData.m_tPREMIUM = m_tPremiumDate`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L521) **assignment_expression** `m_cCharData.m_tCHATBLOCK = m_tChatBlock`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L523) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->ReadUserInven( &m_cCharData )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L523) **call_expression** `COdbcManager::GetInstance()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L523) **call_expression** `COdbcManager::GetInstance()->ReadUserInven( &m_cCharData )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L524) **binary_expression** `nRetCode == DB_ERROR`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L524) **if_statement** `if (nRetCode == DB_ERROR)`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L526) **call_expression** `CConsoleMessage::GetInstance()`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L526) **call_expression** `CConsoleMessage::GetInstance()->WriteDatabase( _T("<string>") )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L526) **call_expression** `_T("<string>")`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L527) **return_statement** `return NET_OK;`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L542) **assignment_expression** `NetMsg.m_dwClientID = m_dwClientID`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L543) **assignment_expression** `NetMsg.m_pCharData = new SCHARDATA2`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L543) **new_expression** `new SCHARDATA2`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L544) **call_expression** `NetMsg.m_pCharData->Assign ( m_cCharData )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L545) **assignment_expression** `NetMsg.m_sINFO = m_sINFO`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L559) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L559) **init_declarator** `* pFieldServer = reinterpret_cast<CFieldServer*> (pServer)`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L561) **call_expression** `pFieldServer->InsertMsg ( m_dwClientID, (char*) &NetMsg )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L561) **cast_expression** `(char*) &NetMsg`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L563) **return_statement** `return NET_OK;`

### CSetCharacterOnline::CSetCharacterOnline — [L568–571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L568-L571)

`CSetCharacterOnline::CSetCharacterOnline(int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L570) **assignment_expression** `m_nChaNum = nChaNum`

### CSetCharacterOnline::Execute — [L573–576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L573-L576)

`int CSetCharacterOnline::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L575) **call_expression** `COdbcManager::GetInstance()`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L575) **call_expression** `COdbcManager::GetInstance()->SetCharacterOnline(m_nChaNum)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L575) **return_statement** `return COdbcManager::GetInstance()->SetCharacterOnline(m_nChaNum);`

### CSetCharacterOffline::CSetCharacterOffline — [L580–583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L580-L583)

`CSetCharacterOffline::CSetCharacterOffline(int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L582) **assignment_expression** `m_nChaNum = nChaNum`

### CSetCharacterOffline::Execute — [L585–588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L585-L588)

`int CSetCharacterOffline::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L587) **call_expression** `COdbcManager::GetInstance()`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L587) **call_expression** `COdbcManager::GetInstance()->SetCharacterOffline(m_nChaNum)`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L587) **return_statement** `return COdbcManager::GetInstance()->SetCharacterOffline(m_nChaNum);`

## Call-name cross-reference candidates
- [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa): [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L544)
- [`CreateNewCharacter`](../../symbols/38.md#sym-3888af64222d4d724d2ba761cee23f53d197a862): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L66)
- [`DaumDelCharacter`](../../symbols/36.md#sym-363b1667816c97b230f1c2678c8c82931c36ac5b): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L113)
- [`DaumMsgSndChaDelInfoBack`](../../symbols/17.md#sym-17a159931ed2fe85702558ae5fb50902ef3ed660): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L114)
- [`DelCharacter`](../../symbols/8a.md#sym-8a8d3cd479c91ea7798cbd0b77ffefe756920e8d): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L90)
- [`ExciteDelCharacter`](../../symbols/54.md#sym-54183deb19514743967502032a5a1d47d28cc7bf): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L195)
- [`ExciteMsgSndChaDelInfoBack`](../../symbols/90.md#sym-90c94da40c9daef18269505fd21141e12bcaed11): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L197)
- [`GetChaBAInfo`](../../symbols/87.md#sym-87aefe94151d1368a6af27eb4bb7516d4c2e52b0): [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L263)
- [`GetChaBInfo`](../../symbols/f1.md#sym-f1ed25d1799209b8592f3e63c81f96a7b0a77dd9): [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L286)
- [`GetChaFriend`](../../symbols/b7.md#sym-b7491c8a5864c155b4bfc430907a57d3ab717e4b): [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L410)
- [`GetChaFriendSMS`](../../symbols/b4.md#sym-b475d214f23bcfbc4b5c3aab0b25b94a533a2399): [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L372)
- [`GetCharacterInfo`](../../symbols/ce.md#sym-cee940ddbd7643a4bd04d702a429b9a031fb61b8): [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L356), [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L511)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L66), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L90), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L113), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L141), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L173), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L195), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L218), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L240), [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L263), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L286), [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L356), [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L362), [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L372), [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L375), [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L410), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L413), [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L445), [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L448), [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L511), [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L516), [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L523), [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L526), [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L575), [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L587)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L69), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L90), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L91), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L114), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L149), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L174), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L197), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L220), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L241), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L265), [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L292)
- [`GetUserID`](../../symbols/2f.md#sym-2fbc44262dcb31ee38ec147b4132b8977fb71c7b): [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L511)
- [`GsDelCharacter`](../../symbols/ba.md#sym-bafaa5c9e44c7385879967cc49382fac9693f949): [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L240)
- [`GsMsgSndChaDelInfoBack`](../../symbols/f6.md#sym-f6306123c19fd13b9326a225e166b3259375fa46): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L241)
- [`GspDelCharacter`](../../symbols/d5.md#sym-d5697d3fd9fd9ab8ff1a8443f675973ab50ad9df): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L141)
- [`GspMsgSndChaDelInfoBack`](../../symbols/6d.md#sym-6d6d5f22d4cf0210e4c2e6590966d9fcc351c759): [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L144)
- [`INIT_NEW_CHAR`](../../symbols/16.md#sym-1698e6888fa5028075ae6cc9ac34471f35a1bd97): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L55)
- [`InsertMsg`](../../symbols/c8.md#sym-c818362871dd8f6f21a94cbfce52bbb9f9abafa8): [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L462), [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L561)
- [`JapanDelCharacter`](../../symbols/9b.md#sym-9b5b508b8adbf4bf83dfdb97f7fabe495141319a): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L218)
- [`JapanMsgSndChaDelInfoBack`](../../symbols/01.md#sym-01b57d65edec49e3743303e357dbad4da7075c20): [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L220)
- [`LogUserAttend`](../../symbols/c4.md#sym-c45a42e50b7eb793e91b0e79381927a480d77869): [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L445)
- [`MsgCreateCharacterBack`](../../symbols/88.md#sym-8875186fa605cf298fce0af7525543be8e29c10f): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L69)
- [`MsgSndChaBasicBAInfoBack`](../../symbols/d7.md#sym-d719286b1d15c258b719a52014de3a74540ee4e6): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L265)
- [`MsgSndChaBasicInfoBack`](../../symbols/d0.md#sym-d057f69f819ee2c74aa1906e6b893c67063df545): [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L292)
- [`MsgSndChaDelInfoBack`](../../symbols/84.md#sym-84b8af6bc325532e659c455e8aada733b6185c1a): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L91)
- [`ReadUserInven`](../../symbols/9a.md#sym-9a5706683533f79d1beee0a42ceece05adb49527): [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L523)
- [`SetCharacterOffline`](../../symbols/00.md#sym-0061949dab6906bada4c6ad9646d2fb4ec552db7): [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L587)
- [`SetCharacterOnline`](../../symbols/03.md#sym-03028187951b76e7ac8030c18dbc31e4ccdf8e0c): [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L575)
- [`SetUserID`](../../symbols/22.md#sym-226455f042820f9df638ee8f9f4dbd9925cd7926): [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L484)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L386), [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L387), [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L424), [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L485)
- [`TerraDelCharacter`](../../symbols/22.md#sym-22728e19b9bf09dba695ca2606ee2872561ccb23): [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L173)
- [`TerraMsgSndChaDelInfoBack`](../../symbols/df.md#sym-dff70c893feb031a3441171a5adcbc0f5a2ed62f): [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L174)
- [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c): [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L362), [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L375), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L413), [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L448)
- [`WriteDatabase`](../../symbols/ef.md#sym-eff106914298a01d865e9095522a4285c61b9e44): [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L516), [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L526)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L362), [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L375), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L413), [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L448), [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L516), [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L526)
- [`insert`](../../symbols/a2.md#sym-a26aafc1f521420b84a65c0884ceaff6c083f05b): [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L389), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L426)
- [`make_pair`](../../symbols/c0.md#sym-c087b8a383720ea953fd432f3aea9b33ff23014c): [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L389), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L426)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L68), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L89), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L112), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L140), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L172), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L196), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L219), [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L239), [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L261), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L285), [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L460), [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L559)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L379), [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L417)

## Lexical fallback (review macro or parser coverage)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L33) `const char* szUserIP,`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L51) `int CCreateNewCharacter::Execute(CServer* pServer)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L75) `CDelCharacter::CDelCharacter(int nUserNum, int nChaNum, const char* szPass2, DWORD dwClient, const char* szUserIP, USHORT uPort)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L85) `int CDelCharacter::Execute(CServer* pServer)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L98) `CDaumDelCharacter::CDaumDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L108) `int CDaumDelCharacter::Execute(CServer* pServer)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L125) `const TCHAR* szUserIP,`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L136) `int CGspDelCharacter::Execute( CServer* pServer )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L158) `CTerraDelCharacter::CTerraDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L168) `int CTerraDelCharacter::Execute(CServer* pServer)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L181) `CExciteDelCharacter::CExciteDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L191) `int CExciteDelCharacter::Execute(CServer* pServer)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L204) `CJapanDelCharacter::CJapanDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L214) `int CJapanDelCharacter::Execute(CServer* pServer)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L225) `CGsDelCharacter::CGsDelCharacter(int nUserNum, int nChaNum, const char* szPass2, DWORD dwClient, const char* szUserIP, USHORT uPort)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L235) `int CGsDelCharacter::Execute(CServer* pServer)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L247) `CGetChaBAInfo::CGetChaBAInfo(int nUserNum, int nSvrGrp, DWORD dwClient, const char* szUserIP, USHORT uPort)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L257) `int CGetChaBAInfo::Execute(CServer* pServer)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L270) `CGetChaBInfo::CGetChaBInfo(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L279) `int CGetChaBInfo::Execute(CServer* pServer)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L290) `else`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L296) `else`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L351) `int CGetChaInfoAndJoin::Execute( CServer* pServer )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L474) `const char* szUID,`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L508) `int CGetChaInfoAndJoinField::Execute ( CServer* pServer )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L573) `int CSetCharacterOnline::Execute(CServer* pServer)`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionGame.cpp#L585) `int CSetCharacterOffline::Execute(CServer* pServer)`
