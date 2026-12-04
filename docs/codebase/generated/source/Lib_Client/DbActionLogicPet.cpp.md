# RanSource/Lib_Client/DbActionLogicPet.cpp

Source: [RanSource/Lib_Client/DbActionLogicPet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp)

- Encoding: `cp949`; lines: 606
- Parsed function definitions: 32; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L2) `./DbActionLogic.h` — relative-exact: [RanSource/Lib_Client/DbActionLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L3) `../Lib_Network/s_CSessionServer.h` — relative-exact: [RanSource/Lib_Network/s_CSessionServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L5) `../Lib_Network/s_CFieldServer.h` — relative-exact: [RanSource/Lib_Network/s_CFieldServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServer.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L6) `../Lib_Network/s_CAgentServer.h` — relative-exact: [RanSource/Lib_Network/s_CAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServer.h)

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L9-L10) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L8) `#ifdef _DEBUG`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L9) `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L10) `#endif`

## Function list
- [L23–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L23-L50) `CCreatePet::CCreatePet( DWORD dwClientID, int nChaNum, const TCHAR* szPetName, int nPetType, int nPetMID, int nPetSID, int nPetStyle, int nPetColor, WORD wPosX, WORD wPosY, int nPetCardMID, int nPetCardSID) : m_nChaNum(nChaNum) , m_nPetType(nPetType) , m_nPetMID(nPetMID) , m_nPetSID(nPetSID) , m_nPetStyle(nPetStyle) , m_nPetColor(nPetColor) , m_wPosX(wPosX) , m_wPosY(wPosY) , m_nPetCardMID(nPetCardMID) , m_nPetCardSID(nPetCardSID)` → [`CCreatePet`](../../symbols/a4.md#sym-a4a7c7db2cada6a8195ef71c944b5fe63de0563b)
- [L52–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L52-L91) `int CCreatePet::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L98–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L98-L107) `CRenamePet::CRenamePet(DWORD dwClientID, int nChaNum, int nPetNum, const TCHAR* szPetName, WORD wPosX, WORD wPosY) : m_nChaNum ( nChaNum ) , m_nPetNum(nPetNum) , m_wPosX(wPosX) , m_wPosY(wPosY)` → [`CRenamePet`](../../symbols/ab.md#sym-ab98220a0b5c77c55fe4a15b7ae21d940f84f577)
- [L109–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L109-L138) `int CRenamePet::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L145–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L145-L149) `CExchangePet::CExchangePet(int nChaNum, int nPetNum) : m_nChaNum(nChaNum) , m_nPetNum(nPetNum)` → [`CExchangePet`](../../symbols/86.md#sym-8638a4a826c77a39a21f1b3739063e55ecf2d0f2)
- [L151–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L151-L154) `int CExchangePet::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L161–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L161-L166) `CSetPetColor::CSetPetColor(int nChaNum, int nPetNum, int nPetColor) : m_nChaNum ( nChaNum ) , m_nPetNum(nPetNum) , m_nPetColor(nPetColor)` → [`CSetPetColor`](../../symbols/71.md#sym-71ef6e8ad51c17f42bf544faecefdbfcb897a276)
- [L168–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L168-L171) `int CSetPetColor::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L178–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L178-L183) `CSetPetStyle::CSetPetStyle(int nChaNum, int nPetNum, int nPetStyle) : m_nChaNum ( nChaNum ) , m_nPetNum(nPetNum) , m_nPetStyle(nPetStyle)` → [`CSetPetStyle`](../../symbols/a4.md#sym-a404b437dfddb701171dc463d10623634957e7a5)
- [L185–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L185-L188) `int CSetPetStyle::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L195–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L195-L204) `CSetPetFull::CSetPetFull( int nChaNum, int nPetNum, int nPetFull) : m_nChaNum ( nChaNum ) , m_nPetNum(nPetNum) , m_nPetFull(nPetFull)` → [`CSetPetFull`](../../symbols/73.md#sym-7351e25f64a0624e1a3b7aa62ee5783308228655)
- [L206–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L206-L209) `int CSetPetFull::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L213–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L213-L222) `CSetPetDualSkill::CSetPetDualSkill( int nChaNum, int nPetNum, bool bDualSkill) : m_nChaNum ( nChaNum ) , m_nPetNum(nPetNum) , m_bDualSkill(bDualSkill)` → [`CSetPetDualSkill`](../../symbols/40.md#sym-4025edc0186b4f570b26379ee72a33ffa85fa95a)
- [L225–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L225-L228) `int CSetPetDualSkill::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L235–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L235-L245) `CSetPetSkill_A::CSetPetSkill_A( int nChaNum, int nPetNum, PETSKILL& PetSkill, bool bActive) : m_nChaNum(nChaNum) , m_nPetNum(nPetNum) , m_bActive(bActive)` → [`CSetPetSkill_A`](../../symbols/8b.md#sym-8bc66da39b942943eb9bfbd4205d6e10ce93db2f)
- [L248–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L248-L278) `int CSetPetSkill_A::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L284–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L284-L294) `CSetPetSkill_B::CSetPetSkill_B( int nChaNum, int nPetNum, PETSKILL& PetSkill, bool bActive) : m_nChaNum(nChaNum) , m_nPetNum(nPetNum) , m_bActive(bActive)` → [`CSetPetSkill_B`](../../symbols/a5.md#sym-a5f13b4a60e1a2da827edb423436d6da81e59e2d)
- [L297–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L297-L327) `int CSetPetSkill_B::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L332–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L332-L340) `CSetPetInven::CSetPetInven( int nChaNum, int nPetNum, GLPET* pPet) : m_nChaNum(nChaNum) , m_nPetNum(nPetNum)` → [`CSetPetInven`](../../symbols/7e.md#sym-7eeb8565c0df103960337d57aa0df2819a8eca7c)
- [L342–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L342-L348) `int CSetPetInven::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L354–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L354-L358) `CDeletePet::CDeletePet(int nChaNum, int nPetNum) : m_nChaNum(nChaNum) , m_nPetNum(nPetNum)` → [`CDeletePet`](../../symbols/47.md#sym-47a7b165d11799448e66517460778efce29ed45b)
- [L360–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L360-L363) `int CDeletePet::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L368–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L368-L388) `CGetPet::CGetPet( GLPET* pPet, DWORD dwPetNum, DWORD dwClientID, DWORD dwCharNum, WORD wPosX, WORD wPosY, bool bLMTItemCheck, bool bCardInfo, bool bTrade) : m_pPet(pPet) , m_dwPetNum(dwPetNum) , m_wPosX ( wPosX ) , m_wPosY ( wPosY ) , m_bLMTItemCheck(bLMTItemCheck) , m_bCardInfo(bCardInfo) , m_bTrade(bTrade)` → [`CGetPet`](../../symbols/cd.md#sym-cddf324f7e6f1e5549cfa98a8a40fd31efc588d0)
- [L390–435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L390-L435) `int CGetPet::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L442–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L442-L459) `CGetPetFull::CGetPetFull( int nChaNum, DWORD dwPetNum, DWORD dwClientID, WORD wCureVolume, BOOL bRatio, SNATIVEID sID, PETTYPE emType ) : m_nChaNum( nChaNum ) , CDbAction( dwClientID ) , m_dwPetNum( dwPetNum ) , m_wCureVolume(wCureVolume) , m_bRatio(bRatio) , m_sNativeID(sID) , m_emType(emType)` → [`CGetPetFull`](../../symbols/1d.md#sym-1d5b9a8c46aaa701d05189a608fdb78c6e55e2ab)
- [L461–487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L461-L487) `int CGetPetFull::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L494–497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L494-L497) `CGetRestorePetList::CGetRestorePetList( int nChaNum, DWORD dwClientID ) : m_nChaNum(nChaNum)` → [`CGetRestorePetList`](../../symbols/3a.md#sym-3a89f7be657ea687ef36504c1ef67a9067c773b8)
- [L499–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L499-L536) `int CGetRestorePetList::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L543–554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L543-L554) `CRestorePet::CRestorePet( DWORD dwPetNum, DWORD dwClientID, int nChaNum, WORD wPosX, WORD wPosY ) : m_dwPetNum(dwPetNum), m_nChaNum(nChaNum), m_wPosX(wPosX), m_wPosY(wPosY)` → [`CRestorePet`](../../symbols/53.md#sym-5341add06331ef5dcdaed09816ca9ce45e212250)
- [L556–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L556-L580) `int CRestorePet::Execute( CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L588–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L588-L601) `CPetSkinPack::CPetSkinPack( int nChaNum, DWORD dwPetNum, int nPetSkinMID, int nPetSkinSID, int nPetSkinScale, int nPetSkinTime )` → [`CPetSkinPack`](../../symbols/aa.md#sym-aa8ead9e4a4332e60e192a8155ecfeb4d21b8394)
- [L603–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L603-L606) `int CPetSkinPack::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)

### CCreatePet::CCreatePet — [L23–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L23-L50)

`CCreatePet::CCreatePet( DWORD dwClientID, int nChaNum, const TCHAR* szPetName, int nPetType, int nPetMID, int nPetSID, int nPetStyle, int nPetColor, WORD wPosX, WORD wPosY, int nPetCardMID, int nPetCardSID) : m_nChaNum(nChaNum) , m_nPetType(nPetType) , m_nPetMID(nPetMID) , m_nPetSID(nPetSID) , m_nPetStyle(nPetStyle) , m_nPetColor(nPetColor) , m_wPosX(wPosX) , m_wPosY(wPosY) , m_nPetCardMID(nPetCardMID) , m_nPetCardSID(nPetCardSID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L47) **assignment_expression** `m_dwClient = dwClientID`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L48) **assignment_expression** `m_strPetName = szPetName`

### CCreatePet::Execute — [L52–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L52-L91)

`int CCreatePet::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L54-L63) **call_expression** `m_pDbManager->CreatePet( m_nChaNum, m_strPetName.GetString(), m_nPetType, m_nPetMID, m_nPetSID, m_nPetStyle, m_nPetColor, m_nPetCardMID, // PetCard의 MID 추가 m_nPetCardSID // PetCard의 SID 추가 )`
- [L54–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L54-L63) **init_declarator** `nResult = m_pDbManager->CreatePet( m_nChaNum, m_strPetName.GetString(), m_nPetType, m_nPetMID, m_nPetSID, m_nPetStyle, m_nPetColor, m_nPetCardMID, // PetCard의 MID 추가 m_nPetCardSID // PetCard의 SID 추가 )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L55) **call_expression** `m_strPetName.GetString()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L68) **binary_expression** `nResult != DB_ERROR`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L68) **if_statement** `if ( nResult != DB_ERROR )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L70) **assignment_expression** `InternalMsg.dwPetID = nResult`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L71) **assignment_expression** `InternalMsg.wPosX = m_wPosX`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L72) **assignment_expression** `InternalMsg.wPosY = m_wPosY`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L74) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L74) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L75) **call_expression** `pTemp->InsertMsg ( m_dwClient, (char*) &InternalMsg )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L75) **cast_expression** `(char*) &InternalMsg`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L80) **call_expression** `GLGaeaServer::GetInstance()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L80) **call_expression** `GLGaeaServer::GetInstance().GetCharID ( m_nChaNum )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L80) **init_declarator** `pOwner = GLGaeaServer::GetInstance().GetCharID ( m_nChaNum )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L81) **if_statement** `if ( pOwner )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L83) **call_expression** `pOwner->m_cInventory.FindPosItem ( m_wPosX, m_wPosY )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L83) **init_declarator** `* pInvenItem = pOwner->m_cInventory.FindPosItem ( m_wPosX, m_wPosY )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L84) **assignment_expression** `pInvenItem->sItemCustom.dwPetID = 0`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L84) **if_statement** `if ( pInvenItem )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L86) **assignment_expression** `pOwner->m_bGetPetFromDB = false`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L90) **return_statement** `return nResult;`

### CRenamePet::CRenamePet — [L98–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L98-L107)

`CRenamePet::CRenamePet(DWORD dwClientID, int nChaNum, int nPetNum, const TCHAR* szPetName, WORD wPosX, WORD wPosY) : m_nChaNum ( nChaNum ) , m_nPetNum(nPetNum) , m_wPosX(wPosX) , m_wPosY(wPosY)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L104) **assignment_expression** `m_dwClient = dwClientID`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L105) **assignment_expression** `m_strPetName = szPetName`

### CRenamePet::Execute — [L109–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L109-L138)

`int CRenamePet::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L111) **binary_expression** `pServer == NULL`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L111) **if_statement** `if (pServer == NULL)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L113) **return_statement** `return DB_ERROR;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L117) **call_expression** `m_pDbManager->RenamePet(m_nChaNum, m_nPetNum, m_strPetName.GetString())`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L117) **call_expression** `m_strPetName.GetString()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L117) **init_declarator** `nRESULT = m_pDbManager->RenamePet(m_nChaNum, m_nPetNum, m_strPetName.GetString())`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L121) **binary_expression** `nRESULT == DB_OK`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L121) **if_statement** `if ( nRESULT == DB_OK )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L123) **assignment_expression** `NetMsgDB2Fld.emFB = EMPET_REQ_RENAME_FB_FROM_DB_OK`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L124) **assignment_expression** `NetMsgDB2Fld.wPosX = m_wPosX`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L125) **assignment_expression** `NetMsgDB2Fld.wPosY = m_wPosY`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L126) **binary_expression** `PETNAMESIZE+1`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L126) **call_expression** `StringCchCopy ( NetMsgDB2Fld.szName, PETNAMESIZE+1, m_strPetName.GetString() )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L126) **call_expression** `m_strPetName.GetString()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L130) **assignment_expression** `NetMsgDB2Fld.emFB = EMPET_REQ_RENAME_FB_FROM_DB_FAIL`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L131) **binary_expression** `PETNAMESIZE+1`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L131) **call_expression** `StringCchCopy ( NetMsgDB2Fld.szName, PETNAMESIZE+1, m_strPetName.GetString() )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L131) **call_expression** `m_strPetName.GetString()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L134) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L134) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L135) **call_expression** `pTemp->InsertMsg(m_dwClient, (char*) &NetMsgDB2Fld )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L135) **cast_expression** `(char*) &NetMsgDB2Fld`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L136) **return_statement** `return nRESULT;`

### CExchangePet::CExchangePet — [L145–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L145-L149)

`CExchangePet::CExchangePet(int nChaNum, int nPetNum) : m_nChaNum(nChaNum) , m_nPetNum(nPetNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CExchangePet::Execute — [L151–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L151-L154)

`int CExchangePet::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L153) **call_expression** `m_pDbManager->ExchangePet(m_nChaNum, m_nPetNum)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L153) **return_statement** `return m_pDbManager->ExchangePet(m_nChaNum, m_nPetNum);`

### CSetPetColor::CSetPetColor — [L161–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L161-L166)

`CSetPetColor::CSetPetColor(int nChaNum, int nPetNum, int nPetColor) : m_nChaNum ( nChaNum ) , m_nPetNum(nPetNum) , m_nPetColor(nPetColor)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSetPetColor::Execute — [L168–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L168-L171)

`int CSetPetColor::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L170) **call_expression** `m_pDbManager->SetPetColor( m_nChaNum, m_nPetNum, m_nPetColor)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L170) **return_statement** `return m_pDbManager->SetPetColor( m_nChaNum, m_nPetNum, m_nPetColor);`

### CSetPetStyle::CSetPetStyle — [L178–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L178-L183)

`CSetPetStyle::CSetPetStyle(int nChaNum, int nPetNum, int nPetStyle) : m_nChaNum ( nChaNum ) , m_nPetNum(nPetNum) , m_nPetStyle(nPetStyle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSetPetStyle::Execute — [L185–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L185-L188)

`int CSetPetStyle::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L187) **call_expression** `m_pDbManager->SetPetStyle(m_nChaNum, m_nPetNum, m_nPetStyle)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L187) **return_statement** `return m_pDbManager->SetPetStyle(m_nChaNum, m_nPetNum, m_nPetStyle);`

### CSetPetFull::CSetPetFull — [L195–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L195-L204)

`CSetPetFull::CSetPetFull( int nChaNum, int nPetNum, int nPetFull) : m_nChaNum ( nChaNum ) , m_nPetNum(nPetNum) , m_nPetFull(nPetFull)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSetPetFull::Execute — [L206–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L206-L209)

`int CSetPetFull::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L208) **call_expression** `m_pDbManager->SetPetFull(m_nChaNum, m_nPetNum, m_nPetFull)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L208) **return_statement** `return m_pDbManager->SetPetFull(m_nChaNum, m_nPetNum, m_nPetFull);`

### CSetPetDualSkill::CSetPetDualSkill — [L213–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L213-L222)

`CSetPetDualSkill::CSetPetDualSkill( int nChaNum, int nPetNum, bool bDualSkill) : m_nChaNum ( nChaNum ) , m_nPetNum(nPetNum) , m_bDualSkill(bDualSkill)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSetPetDualSkill::Execute — [L225–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L225-L228)

`int CSetPetDualSkill::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L227) **call_expression** `m_pDbManager->SetPetDualSkill(m_nChaNum, m_nPetNum, m_bDualSkill)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L227) **return_statement** `return m_pDbManager->SetPetDualSkill(m_nChaNum, m_nPetNum, m_bDualSkill);`

### CSetPetSkill_A::CSetPetSkill_A — [L235–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L235-L245)

`CSetPetSkill_A::CSetPetSkill_A( int nChaNum, int nPetNum, PETSKILL& PetSkill, bool bActive) : m_nChaNum(nChaNum) , m_nPetNum(nPetNum) , m_bActive(bActive)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L244) **assignment_expression** `m_PetSkill = PetSkill`

### CSetPetSkill_A::Execute — [L248–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L248-L278)

`int CSetPetSkill_A::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L251) **if_statement** `if (m_bActive)`
- [L254–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L254-L262) **call_expression** `m_pDbManager->SetPetSkill( m_nChaNum, m_nPetNum, 3, m_PetSkill.sNativeID.wMainID, m_PetSkill.sNativeID.wSubID, 0, 0, 1)`
- [L267–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L267-L275) **call_expression** `m_pDbManager->SetPetSkill( m_nChaNum, m_nPetNum, 3, m_PetSkill.sNativeID.wMainID, m_PetSkill.sNativeID.wSubID, 0, 0, 0)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L277) **return_statement** `return DB_OK;`

### CSetPetSkill_B::CSetPetSkill_B — [L284–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L284-L294)

`CSetPetSkill_B::CSetPetSkill_B( int nChaNum, int nPetNum, PETSKILL& PetSkill, bool bActive) : m_nChaNum(nChaNum) , m_nPetNum(nPetNum) , m_bActive(bActive)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L293) **assignment_expression** `m_PetSkill = PetSkill`

### CSetPetSkill_B::Execute — [L297–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L297-L327)

`int CSetPetSkill_B::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L300) **if_statement** `if (m_bActive)`
- [L303–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L303-L311) **call_expression** `m_pDbManager->SetPetSkill( m_nChaNum, m_nPetNum, 3, m_PetSkill.sNativeID.wMainID, m_PetSkill.sNativeID.wSubID, 0, 0, 2)`
- [L316–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L316-L324) **call_expression** `m_pDbManager->SetPetSkill( m_nChaNum, m_nPetNum, 3, m_PetSkill.sNativeID.wMainID, m_PetSkill.sNativeID.wSubID, 0, 0, 0)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L326) **return_statement** `return DB_OK;`

### CSetPetInven::CSetPetInven — [L332–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L332-L340)

`CSetPetInven::CSetPetInven( int nChaNum, int nPetNum, GLPET* pPet) : m_nChaNum(nChaNum) , m_nPetNum(nPetNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L339) **call_expression** `pPet->GETPUTONITEMS_BYBUF( m_ByteStream )`

### CSetPetInven::Execute — [L342–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L342-L348)

`int CSetPetInven::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L344-L347) **call_expression** `m_pDbManager->SetPetInven( m_nChaNum, m_nPetNum, m_ByteStream)`
- [L344–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L344-L347) **return_statement** `return m_pDbManager->SetPetInven( m_nChaNum, m_nPetNum, m_ByteStream);`

### CDeletePet::CDeletePet — [L354–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L354-L358)

`CDeletePet::CDeletePet(int nChaNum, int nPetNum) : m_nChaNum(nChaNum) , m_nPetNum(nPetNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDeletePet::Execute — [L360–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L360-L363)

`int CDeletePet::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L362) **call_expression** `m_pDbManager->DeletePet(m_nChaNum,m_nPetNum)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L362) **return_statement** `return m_pDbManager->DeletePet(m_nChaNum,m_nPetNum);`

### CGetPet::CGetPet — [L368–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L368-L388)

`CGetPet::CGetPet( GLPET* pPet, DWORD dwPetNum, DWORD dwClientID, DWORD dwCharNum, WORD wPosX, WORD wPosY, bool bLMTItemCheck, bool bCardInfo, bool bTrade) : m_pPet(pPet) , m_dwPetNum(dwPetNum) , m_wPosX ( wPosX ) , m_wPosY ( wPosY ) , m_bLMTItemCheck(bLMTItemCheck) , m_bCardInfo(bCardInfo) , m_bTrade(bTrade)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L386) **assignment_expression** `m_dwClient = dwClientID`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L387) **assignment_expression** `m_dwCharNum = dwCharNum`

### CGetPet::Execute — [L390–435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L390-L435)

`int CGetPet::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L392) **call_expression** `m_pDbManager->GetPet(m_pPet, m_dwPetNum, m_dwCharNum)`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L392) **init_declarator** `nResult = m_pDbManager->GetPet(m_pPet, m_dwPetNum, m_dwCharNum)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L395) **binary_expression** `nResult == DB_OK`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L395) **if_statement** `if ( nResult == DB_OK )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L398) **assignment_expression** `InternalMsg.pPet = m_pPet`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L399) **assignment_expression** `InternalMsg.dwPetID = m_dwPetNum`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L400) **assignment_expression** `InternalMsg.bLMTItemCheck = m_bLMTItemCheck`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L401) **assignment_expression** `InternalMsg.bCardInfo = m_bCardInfo`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L402) **assignment_expression** `InternalMsg.bTrade = m_bTrade`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L404) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L404) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L405) **call_expression** `pTemp->InsertMsg ( m_dwClient, (char*) &InternalMsg )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L405) **cast_expression** `(char*) &InternalMsg`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L408) **binary_expression** `nResult == DB_ROWCNT_ERROR`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L408) **if_statement** `if ( nResult == DB_ROWCNT_ERROR )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L412) **assignment_expression** `InternalMsg.bLMTItemCheck = m_bLMTItemCheck`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L413) **assignment_expression** `InternalMsg.bCardInfo = m_bCardInfo`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L414) **assignment_expression** `InternalMsg.bTrade = m_bTrade`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L415) **assignment_expression** `InternalMsg.wPosX = m_wPosX`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L416) **assignment_expression** `InternalMsg.wPosY = m_wPosY`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L418) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L418) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L419) **call_expression** `pTemp->InsertMsg ( m_dwClient, (char*) &InternalMsg )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L419) **cast_expression** `(char*) &InternalMsg`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L421) **call_expression** `SAFE_DELETE ( m_pPet )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L425) **call_expression** `GLGaeaServer::GetInstance()`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L425) **call_expression** `GLGaeaServer::GetInstance().GetCharID ( m_dwCharNum )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L425) **init_declarator** `pOwner = GLGaeaServer::GetInstance().GetCharID ( m_dwCharNum )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L426) **if_statement** `if ( pOwner )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L428) **assignment_expression** `pOwner->m_bGetPetFromDB = false`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L431) **call_expression** `SAFE_DELETE ( m_pPet )`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L434) **return_statement** `return nResult;`

### CGetPetFull::CGetPetFull — [L442–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L442-L459)

`CGetPetFull::CGetPetFull( int nChaNum, DWORD dwPetNum, DWORD dwClientID, WORD wCureVolume, BOOL bRatio, SNATIVEID sID, PETTYPE emType ) : m_nChaNum( nChaNum ) , CDbAction( dwClientID ) , m_dwPetNum( dwPetNum ) , m_wCureVolume(wCureVolume) , m_bRatio(bRatio) , m_sNativeID(sID) , m_emType(emType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L458) **assignment_expression** `m_dwClient = dwClientID`

### CGetPetFull::Execute — [L461–487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L461-L487)

`int CGetPetFull::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L463) **call_expression** `m_pDbManager->GetPetFull( m_nChaNum, m_dwPetNum )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L463) **init_declarator** `nResult = m_pDbManager->GetPetFull( m_nChaNum, m_dwPetNum )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L467) **binary_expression** `nResult != DB_ERROR`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L467) **if_statement** `if ( nResult != DB_ERROR )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L469) **assignment_expression** `InternalMsg.dwPetID = m_dwPetNum`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L470) **assignment_expression** `InternalMsg.nFull = nResult`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L471) **assignment_expression** `InternalMsg.wCureVolume = m_wCureVolume`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L472) **assignment_expression** `InternalMsg.bRatio = m_bRatio`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L473) **assignment_expression** `InternalMsg.sNativeID = m_sNativeID`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L474) **assignment_expression** `InternalMsg.emFB = EMPET_REQ_GETFULL_FROMDB_OK`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L475) **assignment_expression** `InternalMsg.emType = m_emType`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L480) **assignment_expression** `InternalMsg.emFB = EMPET_REQ_GETFULL_FROMDB_FAIL`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L483) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L483) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L484) **call_expression** `pTemp->InsertMsg ( m_dwClient, (char*) &InternalMsg )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L484) **cast_expression** `(char*) &InternalMsg`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L486) **return_statement** `return nResult;`

### CGetRestorePetList::CGetRestorePetList — [L494–497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L494-L497)

`CGetRestorePetList::CGetRestorePetList( int nChaNum, DWORD dwClientID ) : m_nChaNum(nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L496) **assignment_expression** `m_dwClient = dwClientID`

### CGetRestorePetList::Execute — [L499–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L499-L536)

`int CGetRestorePetList::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L502) **call_expression** `m_pDbManager->GetRestorePetList( m_nChaNum, vecPetReList )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L502) **init_declarator** `nResult = m_pDbManager->GetRestorePetList( m_nChaNum, vecPetReList )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L504) **binary_expression** `nResult != DB_ERROR`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L504) **if_statement** `if( nResult != DB_ERROR )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L508) **init_declarator** `wNum(0)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L510) **binary_expression** `i < vecPetReList.size()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L510) **call_expression** `vecPetReList.size()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L510) **for_statement** `for ( WORD i = 0; i < vecPetReList.size(); ++i )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L510) **init_declarator** `i = 0`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L510) **update_expression** `++i`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L512) **assignment_expression** `NetMsg.arryPetReviveInfo[wNum].dwPetID = vecPetReList[i].nPetNum`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L513) **assignment_expression** `NetMsg.arryPetReviveInfo[wNum].sPetCardID = vecPetReList[i].sPetCardID`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L514) **assignment_expression** `NetMsg.arryPetReviveInfo[wNum].emType = vecPetReList[i].emType`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L515) **binary_expression** `PETNAMESIZE+1`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L515) **call_expression** `StringCchCopy ( NetMsg.arryPetReviveInfo[wNum].szPetName, PETNAMESIZE+1, vecPetReList[i].szPetName )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L516) **binary_expression** `++wNum >= MAXPETREVINFO`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L516) **if_statement** `if ( ++wNum >= MAXPETREVINFO )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L516) **update_expression** `++wNum`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L518) **assignment_expression** `NetMsg.wPetReviveNum = MAXPETREVINFO`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L519) **binary_expression** `(LPVOID)&NetMsg`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L519) **call_expression** `GLGaeaServer::GetInstance()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L519) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClient, (LPVOID)&NetMsg )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L520) **assignment_expression** `wNum = 0`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L524) **binary_expression** `wNum > 0`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L524) **if_statement** `if ( wNum > 0 )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L526) **assignment_expression** `NetMsg.wPetReviveNum = wNum`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L527) **binary_expression** `(LPVOID)&NetMsg`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L527) **call_expression** `GLGaeaServer::GetInstance()`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L527) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClient, (LPVOID)&NetMsg )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L535) **return_statement** `return nResult;`

### CRestorePet::CRestorePet — [L543–554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L543-L554)

`CRestorePet::CRestorePet( DWORD dwPetNum, DWORD dwClientID, int nChaNum, WORD wPosX, WORD wPosY ) : m_dwPetNum(dwPetNum), m_nChaNum(nChaNum), m_wPosX(wPosX), m_wPosY(wPosY)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L553) **assignment_expression** `m_dwClient = dwClientID`

### CRestorePet::Execute — [L556–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L556-L580)

`int CRestorePet::Execute( CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L558) **call_expression** `m_pDbManager->RestorePet( m_dwPetNum, m_nChaNum )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L558) **init_declarator** `nResult = m_pDbManager->RestorePet( m_dwPetNum, m_nChaNum )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L560) **binary_expression** `nResult != DB_ERROR`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L560) **if_statement** `if( nResult != DB_ERROR )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L564) **assignment_expression** `InternalMsg.wPosX = m_wPosX`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L565) **assignment_expression** `InternalMsg.wPosY = m_wPosY`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L566) **assignment_expression** `InternalMsg.dwPetID = m_dwPetNum`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L568) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L568) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L569) **call_expression** `pTemp->InsertMsg ( m_dwClient, (char*) &InternalMsg )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L569) **cast_expression** `(char*) &InternalMsg`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L575) **assignment_expression** `NetMsg.emFB = EMPET_REQ_REVIVE_FB_DBFAIL`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L576) **assignment_expression** `NetMsg.dwPetID = m_dwPetNum`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L577) **binary_expression** `(LPVOID)&NetMsg`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L577) **call_expression** `GLGaeaServer::GetInstance()`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L577) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT ( m_dwClient, (LPVOID)&NetMsg )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L579) **return_statement** `return nResult;`

### CPetSkinPack::CPetSkinPack — [L588–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L588-L601)

`CPetSkinPack::CPetSkinPack( int nChaNum, DWORD dwPetNum, int nPetSkinMID, int nPetSkinSID, int nPetSkinScale, int nPetSkinTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L595) **assignment_expression** `m_nChaNum = nChaNum`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L596) **assignment_expression** `m_dwPetNum = dwPetNum`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L597) **assignment_expression** `m_nPetSkinMID = nPetSkinMID`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L598) **assignment_expression** `m_nPetSkinSID = nPetSkinSID`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L599) **assignment_expression** `m_nPetSkinScale = nPetSkinScale`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L600) **assignment_expression** `m_nPetSkinTime = nPetSkinTime`

### CPetSkinPack::Execute — [L603–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L603-L606)

`int CPetSkinPack::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L605) **call_expression** `m_pDbManager->UpdatePetSkin( m_nChaNum, m_dwPetNum, m_nPetSkinMID, m_nPetSkinSID, m_nPetSkinScale, m_nPetSkinTime )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L605) **return_statement** `return m_pDbManager->UpdatePetSkin( m_nChaNum, m_dwPetNum, m_nPetSkinMID, m_nPetSkinSID, m_nPetSkinScale, m_nPetSkinTime );`

## Call-name cross-reference candidates
- [`CreatePet`](../../symbols/70.md#sym-70e24294c04fcf72d4897bd13a74e2eebf46d2d1): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L54)
- [`DeletePet`](../../symbols/05.md#sym-053281222833abc07adab0c926ebd27368a1b828): [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L362)
- [`ExchangePet`](../../symbols/53.md#sym-533adbb5d5499bee64294d80050f4cb2ed8be5fc): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L153)
- [`FindPosItem`](../../symbols/49.md#sym-49e3477db4d24a222f999500c4f312a37801c2b1): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L83)
- [`GETPUTONITEMS_BYBUF`](../../symbols/f6.md#sym-f6cf23335515f39ec3ef028c3ffc48403985c4c6): [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L339)
- [`GetCharID`](../../symbols/20.md#sym-20a27dcb58d13a5d443b3abb867880a16d750213): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L80), [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L425)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L80), [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L425), [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L519), [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L527), [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L577)
- [`GetPet`](../../symbols/05.md#sym-05cd7460396a1c3cc1ccaf4f3959256c1d415393): [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L392)
- [`GetPetFull`](../../symbols/a6.md#sym-a60cbd6c12b77cba2531574c8363729795986be6): [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L463)
- [`GetRestorePetList`](../../symbols/83.md#sym-83805362bd76da44a862fa225629ea70f9eb5d68): [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L502)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L55), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L117), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L126), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L131)
- [`InsertMsg`](../../symbols/c8.md#sym-c818362871dd8f6f21a94cbfce52bbb9f9abafa8): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L75), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L135), [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L405), [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L419), [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L484), [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L569)
- [`RenamePet`](../../symbols/1c.md#sym-1c87b3416590d90d31091979bf360d2d8592b17f): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L117)
- [`RestorePet`](../../symbols/60.md#sym-6054b805af4916dc35dacddab3da4b32cdedd334): [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L558)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L421), [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L431)
- [`SENDTOCLIENT`](../../symbols/1c.md#sym-1c73622d9dcd75d25df8d16e9769d00016329f1c): [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L519), [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L527), [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L577)
- [`SetPetColor`](../../symbols/ee.md#sym-ee5d74e45626817c81811758e5005a7670a45fa4): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L170)
- [`SetPetDualSkill`](../../symbols/3f.md#sym-3ff43ece4b215bcc9ccc5cb4e766bc1eac3bc0cd): [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L227)
- [`SetPetFull`](../../symbols/ba.md#sym-ba438962a4d784ab9c13151fdb6e06df80f10bf2): [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L208)
- [`SetPetInven`](../../symbols/0a.md#sym-0a094377c60ae0ab2cf0dd6b4273b297964845c6): [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L344)
- [`SetPetSkill`](../../symbols/c2.md#sym-c25e2e64c5a8aa4646f3bc29d627d801eaff83c5): [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L254), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L267), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L303), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L316)
- [`SetPetStyle`](../../symbols/1a.md#sym-1a5de86327b20bd39ecd425f9abf06fd82dd4ffa): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L187)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L126), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L131), [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L515)
- [`UpdatePetSkin`](../../symbols/a6.md#sym-a6edd039ba19f14c73a4e371e59d4163960dca6e): [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L605)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L74), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L134), [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L404), [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L418), [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L483), [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L568)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L510)

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L26) `const TCHAR* szPetName,`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L52) `int CCreatePet::Execute(CServer* pServer)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L77) `else`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L98) `CRenamePet::CRenamePet(DWORD dwClientID, int nChaNum, int nPetNum, const TCHAR* szPetName, WORD wPosX, WORD wPosY)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L109) `int CRenamePet::Execute(CServer* pServer)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L115) `else`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L128) `else`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L151) `int CExchangePet::Execute(CServer* pServer)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L168) `int CSetPetColor::Execute(CServer* pServer)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L185) `int CSetPetStyle::Execute(CServer* pServer)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L206) `int CSetPetFull::Execute(CServer* pServer)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L225) `int CSetPetDualSkill::Execute(CServer* pServer)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L248) `int CSetPetSkill_A::Execute(CServer* pServer)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L264) `else`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L297) `int CSetPetSkill_B::Execute(CServer* pServer)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L313) `else`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L335) `GLPET* pPet)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L342) `int CSetPetInven::Execute(CServer* pServer)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L360) `int CDeletePet::Execute(CServer* pServer)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L369) `GLPET* pPet,`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L390) `int CGetPet::Execute(CServer* pServer)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L423) `else`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L461) `int CGetPetFull::Execute( CServer* pServer )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L478) `else`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L499) `int CGetRestorePetList::Execute( CServer* pServer )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L530) `else`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L556) `int CRestorePet::Execute( CServer* pServer)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L571) `else`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicPet.cpp#L603) `int CPetSkinPack::Execute(CServer* pServer)`
