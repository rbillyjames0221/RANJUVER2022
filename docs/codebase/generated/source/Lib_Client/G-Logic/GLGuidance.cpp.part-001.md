# RanSource/Lib_Client/G-Logic/GLGuidance.cpp — part 1

[Back to file index](GLGuidance.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L2) `algorithm` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L4) `GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L6) `IniLoader.h` — basename-candidate: [RanSource/Lib_Engine/Common/IniLoader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IniLoader.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L8) `GLOGIC.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L9) `GLGuidance.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGuidance.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L10) `dbactionlogic.h` — basename-candidate: [RanSource/Lib_Client/DbActionLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L12) `GLLandMan.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L13) `GLGaeaServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L14) `GLAgentServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServer.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L15) `GLChar.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L16) `GLCrow.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.h)


## Types, fields, declarations, enumerators and macros
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L19-L20) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L18) `#ifdef _DEBUG`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L19) `#define new DEBUG_NEW`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L20) `#endif`


## Function list
- [L22–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L22-L64) `GLGuidance::GLGuidance () : m_dwID(UINT_MAX), m_dwClubMap(0), m_dwCLubMapGate(0), m_dwClubHallMap(0), m_fItemDropRate(0), m_fDefaultCommissionPer(5), m_dwGuidanceClub(CLUB_NULL), m_fCommissionPercent(0.0f), m_dwBattleTime(3600), m_bNewCommission(false), m_fCommissionTimer(0.0f), m_fNewCommissionPercent(0.0f), m_bNotifyOneHour(false), m_bNotifyHalfHour(false), m_bNotify10MinHour(false), m_bBattle(false), m_dwBattleOrder(0), m_dwLastBattleDay(0), m_fBattleTimer(0.0f), m_dwCERTIFY_CHARID(0), m_dwCERTIFY_NPCID(0), m_fCERTIFY_TIMER(0), m_vCERTIFY_POS(0,0,0), m_bBattleEndCheck(false), m_fCHECK_TIMER(0.0f), m_fCHECK_TIME(0.0f)` → [`GLGuidance`](../../../symbols/91.md#sym-9105a88f52e6a5bf3cc3098c6218f7f88e68c012)
- [L66–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L66-L121) `GLGuidance& GLGuidance::operator= ( const GLGuidance& value )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L123–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L123-L214) `bool GLGuidance::Load ( std::string strFile )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L216–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L216-L219) `bool GLGuidance::IsNewCommission ()` → [`IsNewCommission`](../../../symbols/5d.md#sym-5d846861a5daf74ae33aecfad584fc2b376bd309)
- [L221–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L221-L236) `bool GLGuidance::IsGuidClub ( DWORD dwClubID )` → [`IsGuidClub`](../../../symbols/e6.md#sym-e6beb14c950b43cfd324cca9365427fb431f33c6)
- [L238–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L238-L241) `bool GLGuidance::IsBattle ()` → [`IsBattle`](../../../symbols/b8.md#sym-b8798cc205c2358e4b92929190b2a68c8801ac6e)
- [L243–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L243-L255) `DWORD GLGuidance::IsBattleWeekDay ( int nDayOfWeek, int nDay )` → [`IsBattleWeekDay`](../../../symbols/e5.md#sym-e5c03744d907d8e7ba5dca9879d4208f5c4981d0)
- [L257–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L257-L272) `bool GLGuidance::IsBattleHour ( DWORD dwORDER, int nHour )` → [`IsBattleHour`](../../../symbols/36.md#sym-36fcef822c9588f49eaeb5f459d4d75649b94aea)
- [L274–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L274-L277) `void GLGuidance::UpdateBattleDay ( int nDay )` → [`UpdateBattleDay`](../../../symbols/ed.md#sym-ed823c940a6d05824cdbf8a25c989dac31c489cf)
- [L279–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L279-L326) `void GLGuidance::UpdateNotifyBattle ( DWORD dwORDER, int nHour, int nMinute )` → [`UpdateNotifyBattle`](../../../symbols/69.md#sym-695e65e19554efeee0467a201c5c31f1932a5472)
- [L328–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L328-L358) `void GLGuidance::UpdateCommission ( float fElaps )` → [`UpdateCommission`](../../../symbols/e2.md#sym-e2fec5e887a78522871ff1257bf6268810df11e3)
- [L360–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L360-L409) `void GLGuidance::DoBattleStart ( DWORD dwORDER, int nDay )` → [`DoBattleStart`](../../../symbols/8c.md#sym-8c00d9e5a1cfe2c61d1a9ca6fd4076238df75a5c)
- [L411–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L411-L446) `void GLGuidance::DoBattleEnd()` → [`DoBattleEnd`](../../../symbols/8c.md#sym-8c123ac5bc73600a89d4b4e15de3eaf38362d5b9)
- [L448–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L448-L454) `void GLGuidance::DoCertifyEnd()` → [`DoCertifyEnd`](../../../symbols/ab.md#sym-ab31669d3a8651bf231025e9547aa2a491b7625e)
- [L456–473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L456-L473) `void GLGuidance::CheckExtraGuild ( float fElaps )` → [`CheckExtraGuild`](../../../symbols/52.md#sym-52750c9b8270deb8a762a72d22946a061fbe6d76)
- [L475–486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L475-L486) `bool GLGuidance::ChangeCommission ( float fRate )` → [`ChangeCommission`](../../../symbols/41.md#sym-4100f7be99227b27c9316045c3120d475a13aa92)
- [L488–497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L488-L497) `bool GLGuidance::ChangeGuidClub ( DWORD dwClubID )` → [`ChangeGuidClub`](../../../symbols/8a.md#sym-8a723ed7a41f05d557ee8a6e19a5e564b9afd5b8)
- [L499–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L499-L517) `bool GLGuidanceMan::Load ( std::vector<std::string> &vecFiles )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L519–533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L519-L533) `GLGuidance* GLGuidanceMan::Find ( DWORD dwID )` → [`Find`](../../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61)
- [L535–556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L535-L556) `bool GLGuidanceMan::SetState ( VECGUID_DB &vecGUID )` → [`SetState`](../../../symbols/2e.md#sym-2ebcab5fdb718e6dafa47a3477b3eaa6f3fe0daa)
- [L558–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L558-L568) `bool GLGuidanceMan::IsBattle ()` → [`IsBattle`](../../../symbols/b8.md#sym-b8798cc205c2358e4b92929190b2a68c8801ac6e)
- [L570–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L570-L580) `bool GLGuidanceMan::IsCheckExtraGuild ()` → [`IsCheckExtraGuild`](../../../symbols/0e.md#sym-0e32827c0f009ef94d3ea08d1935331e951cae8c)
- [L582–586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L582-L586) `GLGuidanceAgentMan& GLGuidanceAgentMan::GetInstance()` → [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L588–598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L588-L598) `GLGuidance* GLGuidanceAgentMan::FindByClubID ( DWORD dwClubID )` → [`FindByClubID`](../../../symbols/23.md#sym-2335b4966da5bd8223c1edb662dc3201a8101433)
- [L600–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L600-L610) `DWORD GLGuidanceAgentMan::GetGuidID ( DWORD dwClubID )` → [`GetGuidID`](../../../symbols/77.md#sym-773c33733f941c832830e806890ff034dfea4e34)
- [L612–644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L612-L644) `bool GLGuidanceAgentMan::SetMapState ()` → [`SetMapState`](../../../symbols/96.md#sym-965054795e7d52b89440434cd40dca540a6a3d12)
- [L646–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L646-L654) `bool GLGuidanceAgentMan::ChangeGuidClub ( DWORD dwID, DWORD dwClubID )` → [`ChangeGuidClub`](../../../symbols/8a.md#sym-8a723ed7a41f05d557ee8a6e19a5e564b9afd5b8)
- [L656–664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L656-L664) `bool GLGuidanceAgentMan::ChangeCommission ( DWORD dwID, float fRate )` → [`ChangeCommission`](../../../symbols/41.md#sym-4100f7be99227b27c9316045c3120d475a13aa92)
- [L666–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L666-L736) `bool GLGuidanceAgentMan::FrameMove ( float fElapsedAppTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L738–742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L738-L742) `GLGuidanceFieldMan& GLGuidanceFieldMan::GetInstance()` → [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L744–796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L744-L796) `bool GLGuidanceFieldMan::SetMapState ()` → [`SetMapState`](../../../symbols/96.md#sym-965054795e7d52b89440434cd40dca540a6a3d12)
- [L798–817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L798-L817) `bool GLGuidanceFieldMan::BeginBattle ( DWORD dwID )` → [`BeginBattle`](../../../symbols/77.md#sym-7711205a8574163f719e453b43836d735f93c17d)
- [L819–854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L819-L854) `bool GLGuidanceFieldMan::EndBattle ( DWORD dwID )` → [`EndBattle`](../../../symbols/43.md#sym-4378bf54617baa7af6891e327d025da3e8fe0872)
- [L856–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L856-L891) `bool GLGuidanceFieldMan::ChangeGuidClub ( DWORD dwID, DWORD dwClubID )` → [`ChangeGuidClub`](../../../symbols/8a.md#sym-8a723ed7a41f05d557ee8a6e19a5e564b9afd5b8)
- [L893–927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L893-L927) `bool GLGuidanceFieldMan::ChangeCommission ( DWORD dwID, float fRate )` → [`ChangeCommission`](../../../symbols/41.md#sym-4100f7be99227b27c9316045c3120d475a13aa92)
- [L929–940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L929-L940) `bool GLGuidanceFieldMan::DoCertify ( DWORD dwID, DWORD dwCHARID, DWORD dwNPCID, const D3DXVECTOR3 &vPOS )` → [`DoCertify`](../../../symbols/5a.md#sym-5a20db711656443049bfae00774f4466d3aac550)
- [L942–956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L942-L956) `EMCHECKCERTIFY GLGuidanceFieldMan::CheckCertify ( DWORD dwID, DWORD dwCHARID )` → [`CheckCertify`](../../../symbols/44.md#sym-445fda034064b92e1dd33c1eda346329b8f0a6be)
- [L958–964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L958-L964) `const std::string GLGuidanceFieldMan::GetName ( DWORD dwID )` → [`GetName`](../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L966–976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L966-L976) `DWORD GLGuidanceFieldMan::GetGuidID ( DWORD dwClubID )` → [`GetGuidID`](../../../symbols/77.md#sym-773c33733f941c832830e806890ff034dfea4e34)
- [L978–1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L978-L1142) `bool GLGuidanceFieldMan::FrameMove ( float fElaps )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L1144–1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L1144-L1154) `void GLGuidanceFieldMan::CheckExtraGuild ( float fElaps )` → [`CheckExtraGuild`](../../../symbols/52.md#sym-52750c9b8270deb8a762a72d22946a061fbe6d76)


### GLGuidance::GLGuidance — [L22–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L22-L64)

`GLGuidance::GLGuidance () : m_dwID(UINT_MAX), m_dwClubMap(0), m_dwCLubMapGate(0), m_dwClubHallMap(0), m_fItemDropRate(0), m_fDefaultCommissionPer(5), m_dwGuidanceClub(CLUB_NULL), m_fCommissionPercent(0.0f), m_dwBattleTime(3600), m_bNewCommission(false), m_fCommissionTimer(0.0f), m_fNewCommissionPercent(0.0f), m_bNotifyOneHour(false), m_bNotifyHalfHour(false), m_bNotify10MinHour(false), m_bBattle(false), m_dwBattleOrder(0), m_dwLastBattleDay(0), m_fBattleTimer(0.0f), m_dwCERTIFY_CHARID(0), m_dwCERTIFY_NPCID(0), m_fCERTIFY_TIMER(0), m_vCERTIFY_POS(0,0,0), m_bBattleEndCheck(false), m_fCHECK_TIMER(0.0f), m_fCHECK_TIME(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L60) **binary_expression** `i<MAX_MAP_LOCK`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L60) **for_statement** `for( int i=0; i<MAX_MAP_LOCK; ++i )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L60) **init_declarator** `i=0`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L60) **update_expression** `++i`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L62) **assignment_expression** `m_dwMapLock[i] = NATIVEID_NULL().dwID`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L62) **call_expression** `NATIVEID_NULL()`


### GLGuidance::operator= — [L66–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L66-L121)

`GLGuidance& GLGuidance::operator= ( const GLGuidance& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L68) **assignment_expression** `m_dwID = value.m_dwID`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L69) **assignment_expression** `m_strName = value.m_strName`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L70) **assignment_expression** `m_vecMaps = value.m_vecMaps`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L72) **assignment_expression** `m_dwClubMap = value.m_dwClubMap`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L73) **assignment_expression** `m_dwCLubMapGate = value.m_dwCLubMapGate`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L74) **assignment_expression** `m_dwClubHallMap = value.m_dwClubHallMap`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L76) **assignment_expression** `m_dwBattleTime = value.m_dwBattleTime`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L78) **binary_expression** `i<MAX_TIME`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L78) **for_statement** `for ( int i=0; i<MAX_TIME; ++i )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L78) **init_declarator** `i=0`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L78) **update_expression** `++i`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L79) **assignment_expression** `m_sTIME[i] = value.m_sTIME[i]`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L81) **call_expression** `m_vecAwardMob.clear()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L82) **binary_expression** `n<value.m_vecAwardMob.size()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L82) **call_expression** `value.m_vecAwardMob.size()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L82) **for_statement** `for ( size_t n=0; n<value.m_vecAwardMob.size(); ++n )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L82) **init_declarator** `n=0`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L82) **update_expression** `++n`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L84) **call_expression** `m_vecAwardMob.push_back( value.m_vecAwardMob[n] )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L87) **assignment_expression** `m_fItemDropRate = value.m_fItemDropRate`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L88) **assignment_expression** `m_fDefaultCommissionPer = value.m_fDefaultCommissionPer`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L90) **assignment_expression** `m_dwGuidanceClub = value.m_dwGuidanceClub`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L91) **assignment_expression** `m_fCommissionPercent = value.m_fCommissionPercent`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L93) **assignment_expression** `m_bNewCommission = value.m_bNewCommission`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L94) **assignment_expression** `m_fCommissionTimer = value.m_fCommissionTimer`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L95) **assignment_expression** `m_fNewCommissionPercent = value.m_fNewCommissionPercent`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L97) **assignment_expression** `m_bNotifyOneHour = value.m_bNotifyOneHour`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L98) **assignment_expression** `m_bNotifyHalfHour = value.m_bNotifyHalfHour`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L99) **assignment_expression** `m_bNotify10MinHour = value.m_bNotify10MinHour`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L101) **assignment_expression** `m_bBattle = value.m_bBattle`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L102) **assignment_expression** `m_dwLastBattleDay = value.m_dwLastBattleDay`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L103) **assignment_expression** `m_fBattleTimer = value.m_fBattleTimer`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L105) **assignment_expression** `m_dwCERTIFY_CHARID = value.m_dwCERTIFY_CHARID`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L106) **assignment_expression** `m_dwCERTIFY_NPCID = value.m_dwCERTIFY_NPCID`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L107) **assignment_expression** `m_fCERTIFY_TIMER = value.m_fCERTIFY_TIMER`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L108) **assignment_expression** `m_vCERTIFY_POS = value.m_vCERTIFY_POS`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L110) **assignment_expression** `m_bBattleEndCheck = value.m_bBattleEndCheck`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L111) **assignment_expression** `m_fCHECK_TIMER = value.m_fCHECK_TIMER`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L112) **assignment_expression** `m_fCHECK_TIME = value.m_fCHECK_TIME`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L115) **binary_expression** `i<MAX_MAP_LOCK`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L115) **for_statement** `for( int i=0; i<MAX_MAP_LOCK; ++i )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L115) **init_declarator** `i=0`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L115) **update_expression** `++i`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L117) **assignment_expression** `m_dwMapLock[i] = value.m_dwMapLock[i]`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L120) **return_statement** `return *this;`


### GLGuidance::Load — [L123–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L123-L214)

`bool GLGuidance::Load ( std::string strFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L125) **call_expression** `strFile.empty()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L125) **if_statement** `if( strFile.empty() )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L125) **return_statement** `return FALSE;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L128) **assignment_expression** `strPath = GLOGIC::GetServerPath ()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L128) **call_expression** `GLOGIC::GetServerPath ()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L129) **assignment_expression** `strPath += strFile`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L133) **if_statement** `if( GLOGIC::bGLOGIC_ZIPFILE )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L134) **call_expression** `cFILE.SetZipFile( GLOGIC::strGLOGIC_SERVER_ZIPFILE )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L136) **call_expression** `cFILE.open ( strPath, true )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L136) **if_statement** `if( !cFILE.open ( strPath, true ) )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L136) **unary_expression** `!cFILE.open ( strPath, true )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L138) **call_expression** `CDebugSet::ToLogFile ( "<string>", strFile.c_str() )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L138) **call_expression** `strFile.c_str()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L139) **return_statement** `return false;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L142) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 1, m_dwID )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L143) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 1, m_strName )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L146) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 2, nidMAP.wMainID )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L147) **call_expression** `cFILE.getflag( "<string>", "<string>", 1, 2, nidMAP.wSubID )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L148) **assignment_expression** `m_dwClubMap = nidMAP.dwID`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L150) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 1, m_dwCLubMapGate )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L152) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 2, nidMAP.wMainID )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L153) **call_expression** `cFILE.getflag( "<string>", "<string>", 1, 2, nidMAP.wSubID )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L154) **assignment_expression** `m_dwClubHallMap = nidMAP.dwID`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L156) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 1, m_fCommissionPercent )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L157) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 1, m_fItemDropRate )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L159) **call_expression** `cFILE.GetKeySize( "<string>", "<string>" )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L159) **init_declarator** `dwNUM = cFILE.GetKeySize( "<string>", "<string>" )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L160) **binary_expression** `dwNUM > 4`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L160) **if_statement** `if( dwNUM > 4 )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L162) **call_expression** `CDebugSet::ToLogFile( "<string>", strFile.c_str() )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L162) **call_expression** `strFile.c_str()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L163) **return_statement** `return false;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L166) **binary_expression** `i<dwNUM`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L166) **for_statement** `for( DWORD i=0; i<dwNUM; ++i )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L166) **init_declarator** `i=0`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L166) **update_expression** `++i`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L168) **call_expression** `cFILE.getflag( i, "<string>", "<string>", 0, 2, m_sTIME[i].dwWeekDay )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L169) **call_expression** `cFILE.getflag( i, "<string>", "<string>", 1, 2, m_sTIME[i].dwStartTime )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L173) **call_expression** `cFILE.GetKeySize( "<string>", "<string>" )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L173) **init_declarator** `dwnummaplock = cFILE.GetKeySize( "<string>", "<string>" )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L174) **binary_expression** `i<dwnummaplock`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L174) **for_statement** `for( DWORD i=0; i<dwnummaplock; ++i )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L174) **init_declarator** `i=0`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L174) **update_expression** `++i`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L177) **call_expression** `cFILE.getflag( i, "<string>", "<string>", 0, 2, sidmaplock.wMainID )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L178) **call_expression** `cFILE.getflag( i, "<string>", "<string>", 1, 2, sidmaplock.wSubID )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L180) **binary_expression** `i >= MAX_MAP_LOCK`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L180) **continue_statement** `continue;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L180) **if_statement** `if ( i >= MAX_MAP_LOCK )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L181) **assignment_expression** `m_dwMapLock[i] = sidmaplock.dwID`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L185) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 1, m_dwBattleTime )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L187) **call_expression** `m_vecMaps.clear ()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L189) **assignment_expression** `dwNUM = cFILE.GetKeySize( "<string>", "<string>" )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L189) **call_expression** `cFILE.GetKeySize( "<string>", "<string>" )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L190) **binary_expression** `i<dwNUM`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L190) **for_statement** `for ( DWORD i=0; i<dwNUM; ++i )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L190) **init_declarator** `i=0`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L190) **update_expression** `++i`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L192) **call_expression** `cFILE.getflag( i, "<string>", "<string>", 0, 2, nidMAP.wMainID )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L193) **call_expression** `cFILE.getflag( i, "<string>", "<string>", 1, 2, nidMAP.wSubID )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L195) **call_expression** `m_vecMaps.push_back ( nidMAP.dwID )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L198) **call_expression** `m_vecAwardMob.clear()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L200) **assignment_expression** `dwNUM = cFILE.GetKeySize( "<string>", "<string>" )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L200) **call_expression** `cFILE.GetKeySize( "<string>", "<string>" )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L201) **binary_expression** `i<dwNUM`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L201) **for_statement** `for ( DWORD i=0; i<dwNUM; ++i )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L201) **init_declarator** `i=0`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L201) **update_expression** `++i`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L205) **call_expression** `cFILE.getflag( i, "<string>", "<string>", 0, 4, sAwardMob.nidGenMob.wMainID )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L206) **call_expression** `cFILE.getflag( i, "<string>", "<string>", 1, 4, sAwardMob.nidGenMob.wSubID )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L207) **call_expression** `cFILE.getflag( i, "<string>", "<string>", 2, 4, sAwardMob.wGenPosX )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L208) **call_expression** `cFILE.getflag( i, "<string>", "<string>", 3, 4, sAwardMob.wGenPosY )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L210) **call_expression** `m_vecAwardMob.push_back( sAwardMob )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L213) **return_statement** `return true;`


### GLGuidance::IsNewCommission — [L216–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L216-L219)

`bool GLGuidance::IsNewCommission ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L218) **return_statement** `return m_bNewCommission;`


### GLGuidance::IsGuidClub — [L221–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L221-L236)

`bool GLGuidance::IsGuidClub ( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L223) **binary_expression** `m_dwGuidanceClub==CLUB_NULL`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L223) **if_statement** `if ( m_dwGuidanceClub==CLUB_NULL )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L225) **return_statement** `return false;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L228) **binary_expression** `m_dwGuidanceClub==dwClubID`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L228) **if_statement** `if (m_dwGuidanceClub==dwClubID)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L230) **return_statement** `return true;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L234) **return_statement** `return false;`


### GLGuidance::IsBattle — [L238–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L238-L241)

`bool GLGuidance::IsBattle ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L240) **return_statement** `return m_bBattle;`


### GLGuidance::IsBattleWeekDay — [L243–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L243-L255)

`DWORD GLGuidance::IsBattleWeekDay ( int nDayOfWeek, int nDay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L245) **call_expression** `IsBattle()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L245) **if_statement** `if ( IsBattle() )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L245) **return_statement** `return UINT_MAX;`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L247) **binary_expression** `i<MAX_TIME`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L247) **for_statement** `for ( DWORD i=0; i<MAX_TIME; ++i )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L247) **init_declarator** `i=0`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L247) **update_expression** `++i`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L249) **binary_expression** `(nDayOfWeek==m_sTIME[i].dwWeekDay) && (m_dwLastBattleDay!=nDay)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L249) **binary_expression** `m_dwLastBattleDay!=nDay`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L249) **binary_expression** `nDayOfWeek==m_sTIME[i].dwWeekDay`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L249) **if_statement** `if ( (nDayOfWeek==m_sTIME[i].dwWeekDay) && (m_dwLastBattleDay!=nDay) )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L251) **return_statement** `return i;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L254) **return_statement** `return UINT_MAX;`


### GLGuidance::IsBattleHour — [L257–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L257-L272)

`bool GLGuidance::IsBattleHour ( DWORD dwORDER, int nHour )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L259) **binary_expression** `dwORDER>=MAX_TIME`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L259) **if_statement** `if ( dwORDER>=MAX_TIME )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L261) **return_statement** `return false;`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L264) **binary_expression** `m_sTIME[dwORDER].dwStartTime == nHour`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L264) **if_statement** `if (m_sTIME[dwORDER].dwStartTime == nHour)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L266) **return_statement** `return true;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L270) **return_statement** `return false;`


### GLGuidance::UpdateBattleDay — [L274–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L274-L277)

`void GLGuidance::UpdateBattleDay ( int nDay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L276) **assignment_expression** `m_dwLastBattleDay = nDay`


### GLGuidance::UpdateNotifyBattle — [L279–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L279-L326)

`void GLGuidance::UpdateNotifyBattle ( DWORD dwORDER, int nHour, int nMinute )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L281) **binary_expression** `dwORDER>=MAX_TIME`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L281) **if_statement** `if ( dwORDER>=MAX_TIME )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L281) **return_statement** `return;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L283) **init_declarator** `dwOTime = m_sTIME[dwORDER].dwStartTime`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L284) **binary_expression** `dwOTime > 0`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L284) **if_statement** `if ( dwOTime > 0 )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L286) **assignment_expression** `dwOTime -= 1`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L287) **binary_expression** `nHour == dwOTime`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L287) **if_statement** `if ( nHour == dwOTime )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L289) **if_statement** `if ( !m_bNotifyOneHour )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L289) **unary_expression** `!m_bNotifyOneHour`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L291) **assignment_expression** `m_bNotifyOneHour = true`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L294) **assignment_expression** `NetMsgBrd.nTIME = 60-nMinute`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L294) **binary_expression** `60-nMinute`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L295) **call_expression** `StringCchCopy ( NetMsgBrd.szName, GLMSG::SNET_CLUB_BATTLE_START_BRD::TEXT_LEN, m_strName.c_str() )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L295) **call_expression** `m_strName.c_str()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L296) **call_expression** `GLAgentServer::GetInstance()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L296) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L299) **binary_expression** `nMinute == 30`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L299) **if_statement** `if ( nMinute == 30 )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L301) **if_statement** `if ( !m_bNotifyHalfHour )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L301) **unary_expression** `!m_bNotifyHalfHour`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L303) **assignment_expression** `m_bNotifyHalfHour = true`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L306) **assignment_expression** `NetMsgBrd.nTIME = 30`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L307) **call_expression** `StringCchCopy ( NetMsgBrd.szName, GLMSG::SNET_CLUB_BATTLE_START_BRD::TEXT_LEN, m_strName.c_str() )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L307) **call_expression** `m_strName.c_str()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L308) **call_expression** `GLAgentServer::GetInstance()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L308) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L312) **binary_expression** `nMinute == 50`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L312) **if_statement** `if ( nMinute == 50 )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L314) **if_statement** `if ( !m_bNotify10MinHour )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L314) **unary_expression** `!m_bNotify10MinHour`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L316) **assignment_expression** `m_bNotify10MinHour = true`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L319) **assignment_expression** `NetMsgBrd.nTIME = 10`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L320) **call_expression** `StringCchCopy ( NetMsgBrd.szName, GLMSG::SNET_CLUB_BATTLE_START_BRD::TEXT_LEN, m_strName.c_str() )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L320) **call_expression** `m_strName.c_str()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L321) **call_expression** `GLAgentServer::GetInstance()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L321) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`


### GLGuidance::UpdateCommission — [L328–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L328-L358)

`void GLGuidance::UpdateCommission ( float fElaps )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L330) **assignment_expression** `m_fCommissionTimer += fElaps`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L332) **binary_expression** `m_fCommissionTimer > 600.0f`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L332) **if_statement** `if ( m_fCommissionTimer > 600.0f )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L334) **call_expression** `ChangeCommission ( m_fNewCommissionPercent )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L337) **assignment_expression** `NetMsgCommissionFld.dwID = m_dwID`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L338) **assignment_expression** `NetMsgCommissionFld.fCommission = m_fCommissionPercent`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L339) **call_expression** `GLAgentServer::GetInstance()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L339) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCHANNEL ( &NetMsgCommissionFld )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L342) **assignment_expression** `NetMsgBrd.fCommission = m_fCommissionPercent`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L344) **call_expression** `m_vecMaps.size()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L344) **init_declarator** `nSize = m_vecMaps.size()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L345) **binary_expression** `i<nSize`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L345) **for_statement** `for ( std::vector<DWORD>::size_type i=0; i<nSize; ++i )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L345) **init_declarator** `i=0`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L345) **update_expression** `++i`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L347) **init_declarator** `nidMAP = (m_vecMaps[i])`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L348) **call_expression** `GLAgentServer::GetInstance()`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L348) **call_expression** `GLAgentServer::GetInstance().GetByMapID ( nidMAP )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L348) **init_declarator** `*pLand = GLAgentServer::GetInstance().GetByMapID ( nidMAP )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L349) **continue_statement** `continue;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L349) **if_statement** `if ( !pLand )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L349) **unary_expression** `!pLand`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L351) **call_expression** `pLand->SENDTOALLCLIENT ( &NetMsgBrd )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L354) **assignment_expression** `m_bNewCommission = false`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L355) **assignment_expression** `m_fCommissionTimer = 0`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L356) **assignment_expression** `m_fNewCommissionPercent = 0`


### GLGuidance::DoBattleStart — [L360–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L360-L409)

`void GLGuidance::DoBattleStart ( DWORD dwORDER, int nDay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L362) **assignment_expression** `m_bBattle = true`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L363) **assignment_expression** `m_dwBattleOrder = dwORDER`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L365) **call_expression** `UpdateBattleDay ( nDay )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L368) **assignment_expression** `NetMsgGuidFld.dwID = m_dwID`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L369) **assignment_expression** `NetMsgGuidFld.dwCLUBID = m_dwGuidanceClub`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L370) **call_expression** `GLAgentServer::GetInstance()`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L370) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCHANNEL ( &NetMsgGuidFld )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L373) **assignment_expression** `NetMsgCommissionFld.dwID = m_dwID`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L374) **assignment_expression** `NetMsgCommissionFld.fCommission = m_fCommissionPercent`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L375) **call_expression** `GLAgentServer::GetInstance()`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L375) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCHANNEL ( &NetMsgCommissionFld )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L378) **assignment_expression** `NetMsgCmBrd.fCommission = m_fCommissionPercent`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L380) **call_expression** `m_vecMaps.size()`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L380) **init_declarator** `nSize = m_vecMaps.size()`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L381) **binary_expression** `i<nSize`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L381) **for_statement** `for ( std::vector<DWORD>::size_type i=0; i<nSize; ++i )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L381) **init_declarator** `i=0`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L381) **update_expression** `++i`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L383) **init_declarator** `nidMAP = (m_vecMaps[i])`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L384) **call_expression** `GLAgentServer::GetInstance()`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L384) **call_expression** `GLAgentServer::GetInstance().GetByMapID ( nidMAP )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L384) **init_declarator** `*pLand = GLAgentServer::GetInstance().GetByMapID ( nidMAP )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L385) **continue_statement** `continue;`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L385) **if_statement** `if ( !pLand )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L385) **unary_expression** `!pLand`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L387) **call_expression** `pLand->SENDTOALLCLIENT ( &NetMsgCmBrd )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L391) **assignment_expression** `NetMsgFld.dwID = m_dwID`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L392) **call_expression** `GLAgentServer::GetInstance()`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L392) **call_expression** `GLAgentServer::GetInstance().SENDTOCHANNEL ( &NetMsgFld, 0 )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L395) **assignment_expression** `NetMsgBrd.nTIME = 0`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L396) **call_expression** `StringCchCopy ( NetMsgBrd.szName, GLMSG::SNET_CLUB_BATTLE_START_BRD::TEXT_LEN, m_strName.c_str() )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L396) **call_expression** `m_strName.c_str()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L397) **call_expression** `GLAgentServer::GetInstance()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L397) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L402) **binary_expression** `i<GLGuidance::MAX_MAP_LOCK`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L402) **for_statement** `for( int i=0; i<GLGuidance::MAX_MAP_LOCK; ++i )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L402) **init_declarator** `i=0`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L402) **update_expression** `++i`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L405) **call_expression** `GLAgentServer::GetInstance()`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L405) **call_expression** `GLAgentServer::GetInstance().GetByMapID( nidmap )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L405) **init_declarator** `* pLandMan = GLAgentServer::GetInstance().GetByMapID( nidmap )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L406) **if_statement** `if ( pLandMan )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L407) **assignment_expression** `pLandMan->m_bClubWarLock = true`


### GLGuidance::DoBattleEnd — [L411–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L411-L446)

`void GLGuidance::DoBattleEnd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L414) **assignment_expression** `m_bBattle = (false)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L415) **assignment_expression** `m_dwBattleOrder = UINT_MAX`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L417) **assignment_expression** `m_bNotifyOneHour = (false)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L418) **assignment_expression** `m_bNotifyHalfHour = (false)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L419) **assignment_expression** `m_bNotify10MinHour = (false)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L420) **assignment_expression** `m_fBattleTimer = 0.0f`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L422) **call_expression** `GLAgentServer::GetInstance()`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L422) **call_expression** `GLAgentServer::GetInstance().GetClubMan()`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L422) **call_expression** `GLAgentServer::GetInstance().GetClubMan().GetClub(m_dwGuidanceClub)`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L422) **init_declarator** `*pCLUB = GLAgentServer::GetInstance().GetClubMan().GetClub(m_dwGuidanceClub)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L425) **assignment_expression** `strClubName = pCLUB->m_szName`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L425) **if_statement** `if ( pCLUB )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L428) **assignment_expression** `NetMsgFld.dwID = m_dwID`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L429) **call_expression** `GLAgentServer::GetInstance()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L429) **call_expression** `GLAgentServer::GetInstance().SENDTOCHANNEL ( &NetMsgFld, 0 )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L432) **call_expression** `StringCchCopy ( NetMsgBrd.szName, GLMSG::SNET_CLUB_BATTLE_END_BRD::TEXT_LEN, m_strName.c_str() )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L432) **call_expression** `m_strName.c_str()`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L433) **call_expression** `StringCchCopy ( NetMsgBrd.szClubName, CHAR_SZNAME, strClubName.c_str() )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L433) **call_expression** `strClubName.c_str()`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L434) **call_expression** `GLAgentServer::GetInstance()`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L434) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L439) **binary_expression** `i<GLGuidance::MAX_MAP_LOCK`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L439) **for_statement** `for( int i=0; i<GLGuidance::MAX_MAP_LOCK; ++i )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L439) **init_declarator** `i=0`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L439) **update_expression** `++i`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L442) **call_expression** `GLAgentServer::GetInstance()`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L442) **call_expression** `GLAgentServer::GetInstance().GetByMapID( nidmap )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L442) **init_declarator** `* pLandMan = GLAgentServer::GetInstance().GetByMapID( nidmap )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L443) **if_statement** `if ( pLandMan )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L444) **assignment_expression** `pLandMan->m_bClubWarLock = false`


### GLGuidance::DoCertifyEnd — [L448–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L448-L454)

`void GLGuidance::DoCertifyEnd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L450) **assignment_expression** `m_dwCERTIFY_CHARID = 0`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L451) **assignment_expression** `m_dwCERTIFY_NPCID = 0`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L452) **assignment_expression** `m_fCERTIFY_TIMER = 0.0f`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L453) **assignment_expression** `m_vCERTIFY_POS = D3DXVECTOR3(0,0,0)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L453) **call_expression** `D3DXVECTOR3(0,0,0)`


### GLGuidance::CheckExtraGuild — [L456–473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L456-L473)

`void GLGuidance::CheckExtraGuild ( float fElaps )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L458) **assignment_expression** `m_fCHECK_TIMER += fElaps`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L459) **binary_expression** `m_fCHECK_TIMER > m_fCHECK_TIME`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L459) **if_statement** `if ( m_fCHECK_TIMER > m_fCHECK_TIME )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L461) **binary_expression** `m_fCHECK_TIME >= 30.0f`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L461) **if_statement** `if ( m_fCHECK_TIME >= 30.0f )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L463) **assignment_expression** `m_bBattleEndCheck = false`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L464) **assignment_expression** `m_fCHECK_TIMER = 0.0f`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L466) **call_expression** `GLGaeaServer::GetInstance()`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L466) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( m_dwClubMap )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L466) **init_declarator** `*pLandMan = GLGaeaServer::GetInstance().GetByMapID ( m_dwClubMap )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L467) **if_statement** `if ( pLandMan )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L469) **call_expression** `pLandMan->DoGateOutPCAll ( m_dwGuidanceClub, m_dwCLubMapGate )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L471) **assignment_expression** `m_fCHECK_TIME += 10.0f`


### GLGuidance::ChangeCommission — [L475–486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L475-L486)

`bool GLGuidance::ChangeCommission ( float fRate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L477) **assignment_expression** `fRate = 0.0f`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L477) **binary_expression** `0 > fRate`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L477) **if_statement** `if ( 0 > fRate )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L478) **assignment_expression** `fRate = GLCONST_CHAR::fMAX_COMMISSION`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L478) **binary_expression** `GLCONST_CHAR::fMAX_COMMISSION < fRate`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L478) **if_statement** `if ( GLCONST_CHAR::fMAX_COMMISSION < fRate )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L480) **assignment_expression** `m_fCommissionPercent = fRate`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L482) **init_declarator** `*pDbAction = new CSetClubRegion ( m_dwID, m_dwGuidanceClub, m_fCommissionPercent )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L482) **new_expression** `new CSetClubRegion ( m_dwID, m_dwGuidanceClub, m_fCommissionPercent )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L483) **call_expression** `GLAgentServer::GetInstance()`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L483) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L483) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDbAction )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L485) **return_statement** `return true;`


### GLGuidance::ChangeGuidClub — [L488–497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L488-L497)

`bool GLGuidance::ChangeGuidClub ( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L490) **assignment_expression** `m_dwGuidanceClub = dwClubID`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L491) **assignment_expression** `m_fCommissionPercent = m_fDefaultCommissionPer`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L493) **init_declarator** `*pDbAction = new CSetClubRegion ( m_dwID, m_dwGuidanceClub, m_fCommissionPercent )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L493) **new_expression** `new CSetClubRegion ( m_dwID, m_dwGuidanceClub, m_fCommissionPercent )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L494) **call_expression** `GLAgentServer::GetInstance()`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L494) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L494) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDbAction )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L496) **return_statement** `return true;`


### GLGuidanceMan::Load — [L499–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L499-L517)

`bool GLGuidanceMan::Load ( std::vector<std::string> &vecFiles )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L501) **call_expression** `vecFiles.size()`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L501) **init_declarator** `i = 0`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L501) **init_declarator** `j = vecFiles.size()`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L502) **binary_expression** `i < j`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L502) **for_statement** `for( ; i < j; ++i )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L502) **update_expression** `++i`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L505) **call_expression** `sGuidance.Load( vecFiles[i] )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L505) **init_declarator** `bOK = sGuidance.Load( vecFiles[i] )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L506) **if_statement** `if( !bOK )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L506) **unary_expression** `!bOK`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L508) **call_expression** `CDebugSet::ToLogFile ( "<string>", vecFiles[i].c_str() )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L508) **call_expression** `vecFiles[i].c_str()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L511) **call_expression** `m_vecGuidance.push_back ( sGuidance )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L514) **call_expression** `m_vecGuidance.begin()`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L514) **call_expression** `m_vecGuidance.end()`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L514) **call_expression** `std::sort( m_vecGuidance.begin(), m_vecGuidance.end() )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L516) **return_statement** `return true;`


### GLGuidanceMan::Find — [L519–533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L519-L533)

`GLGuidance* GLGuidanceMan::Find ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L522) **assignment_expression** `cObj.m_dwID = dwID`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L524) **call_expression** `m_vecGuidance.begin()`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L524) **call_expression** `m_vecGuidance.end()`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L524) **call_expression** `std::lower_bound ( m_vecGuidance.begin(), m_vecGuidance.end(), cObj )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L524) **init_declarator** `pos = std::lower_bound ( m_vecGuidance.begin(), m_vecGuidance.end(), cObj )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L525) **binary_expression** `pos==m_vecGuidance.end()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L525) **call_expression** `m_vecGuidance.end()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L525) **if_statement** `if ( pos==m_vecGuidance.end() )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L527) **return_statement** `return NULL;`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L531) **return_statement** `return &(*pos);`


### GLGuidanceMan::SetState — [L535–556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L535-L556)

`bool GLGuidanceMan::SetState ( VECGUID_DB &vecGUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L537) **binary_expression** `i<vecGUID.size()`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L537) **call_expression** `vecGUID.size()`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L537) **for_statement** `for ( VECGUID_DB::size_type i=0; i<vecGUID.size(); ++i )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L537) **init_declarator** `i=0`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L537) **update_expression** `++i`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L539) **init_declarator** `&sGUID = vecGUID[i]`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L541) **call_expression** `Find ( sGUID.m_dwID )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L541) **init_declarator** `* pGuid = Find ( sGUID.m_dwID )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L542) **if_statement** `if ( !pGuid )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L542) **unary_expression** `!pGuid`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L544) **init_declarator** `szTemp[128] = {0}`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L545) **call_expression** `_snprintf( szTemp, 128, "<string>", sGUID.m_dwID )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L547) **call_expression** `MessageBox ( NULL, szTemp, "<string>", MB_OK )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L548) **continue_statement** `continue;`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L551) **assignment_expression** `pGuid->m_dwGuidanceClub = sGUID.m_dwCLUBID`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L552) **assignment_expression** `pGuid->m_fCommissionPercent = sGUID.m_fCommissionPer`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L555) **return_statement** `return true;`


### GLGuidanceMan::IsBattle — [L558–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L558-L568)

`bool GLGuidanceMan::IsBattle ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L560) **binary_expression** `i<m_vecGuidance.size()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L560) **call_expression** `m_vecGuidance.size()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L560) **for_statement** `for ( GUIDANCE_VEC::size_type i=0; i<m_vecGuidance.size(); ++i )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L560) **init_declarator** `i=0`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L560) **update_expression** `++i`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L562) **init_declarator** `&sGuidance = m_vecGuidance[i]`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L564) **if_statement** `if ( sGuidance.m_bBattle )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L564) **return_statement** `return true;`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L567) **return_statement** `return false;`


### GLGuidanceMan::IsCheckExtraGuild — [L570–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L570-L580)

`bool GLGuidanceMan::IsCheckExtraGuild ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L572) **binary_expression** `i<m_vecGuidance.size()`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L572) **call_expression** `m_vecGuidance.size()`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L572) **for_statement** `for ( GUIDANCE_VEC::size_type i=0; i<m_vecGuidance.size(); ++i )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L572) **init_declarator** `i=0`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L572) **update_expression** `++i`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L574) **init_declarator** `&sGuidance = m_vecGuidance[i]`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L576) **if_statement** `if ( sGuidance.m_bBattleEndCheck )`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L576) **return_statement** `return true;`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L579) **return_statement** `return false;`


### GLGuidanceAgentMan::GetInstance — [L582–586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L582-L586)

`GLGuidanceAgentMan& GLGuidanceAgentMan::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L585) **return_statement** `return cInstance;`


### GLGuidanceAgentMan::FindByClubID — [L588–598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L588-L598)

`GLGuidance* GLGuidanceAgentMan::FindByClubID ( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L590) **binary_expression** `i<m_vecGuidance.size()`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L590) **call_expression** `m_vecGuidance.size()`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L590) **for_statement** `for ( GUIDANCE_VEC::size_type i=0; i<m_vecGuidance.size(); ++i )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L590) **init_declarator** `i=0`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L590) **update_expression** `++i`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L592) **init_declarator** `&sGuidance = m_vecGuidance[i]`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L594) **binary_expression** `sGuidance.m_dwGuidanceClub == dwClubID`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L594) **if_statement** `if ( sGuidance.m_dwGuidanceClub == dwClubID )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L594) **return_statement** `return &sGuidance;`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L597) **return_statement** `return NULL;`


### GLGuidanceAgentMan::GetGuidID — [L600–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L600-L610)

`DWORD GLGuidanceAgentMan::GetGuidID ( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L602) **binary_expression** `i<m_vecGuidance.size()`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L602) **call_expression** `m_vecGuidance.size()`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L602) **for_statement** `for ( GUIDANCE_VEC::size_type i=0; i<m_vecGuidance.size(); ++i )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L602) **init_declarator** `i=0`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L602) **update_expression** `++i`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L604) **init_declarator** `&sGuidance = m_vecGuidance[i]`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L606) **binary_expression** `sGuidance.m_dwGuidanceClub == dwClubID`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L606) **if_statement** `if ( sGuidance.m_dwGuidanceClub == dwClubID )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L606) **return_statement** `return sGuidance.m_dwID;`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L609) **return_statement** `return UINT_MAX;`


### GLGuidanceAgentMan::SetMapState — [L612–644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L612-L644)

`bool GLGuidanceAgentMan::SetMapState ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L614) **binary_expression** `i<m_vecGuidance.size()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L614) **call_expression** `m_vecGuidance.size()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L614) **for_statement** `for ( GUIDANCE_VEC::size_type i=0; i<m_vecGuidance.size(); ++i )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L614) **init_declarator** `i=0`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L614) **update_expression** `++i`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L616) **init_declarator** `&sGuidance = m_vecGuidance[i]`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L618) **binary_expression** `m<sGuidance.m_vecMaps.size()`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L618) **call_expression** `sGuidance.m_vecMaps.size()`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L618) **for_statement** `for ( std::vector<DWORD>::size_type m=0; m<sGuidance.m_vecMaps.size(); ++m )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L618) **init_declarator** `m=0`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L618) **update_expression** `++m`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L620) **init_declarator** `nidMAP ( sGuidance.m_vecMaps[m] )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L621) **call_expression** `GLAgentServer::GetInstance()`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L621) **call_expression** `GLAgentServer::GetInstance().GetByMapID ( nidMAP )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L621) **init_declarator** `*pLandMan = GLAgentServer::GetInstance().GetByMapID ( nidMAP )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L622) **continue_statement** `continue;`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L622) **if_statement** `if ( !pLandMan )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L622) **unary_expression** `!pLandMan`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L624) **assignment_expression** `pLandMan->m_dwClubMapID = sGuidance.m_dwID`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L627) **init_declarator** `nidHallMAP ( sGuidance.m_dwClubHallMap )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L628) **call_expression** `GLAgentServer::GetInstance()`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L628) **call_expression** `GLAgentServer::GetInstance().GetByMapID ( nidHallMAP )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L628) **init_declarator** `*pLandMan = GLAgentServer::GetInstance().GetByMapID ( nidHallMAP )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L629) **if_statement** `if ( pLandMan )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L631) **assignment_expression** `pLandMan->m_dwClubMapID = sGuidance.m_dwID`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L634) **init_declarator** `nidMAP ( sGuidance.m_dwClubMap )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L635) **assignment_expression** `pLandMan = GLAgentServer::GetInstance().GetByMapID ( nidMAP )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L635) **call_expression** `GLAgentServer::GetInstance()`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L635) **call_expression** `GLAgentServer::GetInstance().GetByMapID ( nidMAP )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L636) **if_statement** `if ( pLandMan )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L638) **assignment_expression** `pLandMan->m_dwClubMapID = sGuidance.m_dwID`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L639) **assignment_expression** `pLandMan->m_bGuidBattleMap = true`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L643) **return_statement** `return true;`


### GLGuidanceAgentMan::ChangeGuidClub — [L646–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L646-L654)

`bool GLGuidanceAgentMan::ChangeGuidClub ( DWORD dwID, DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L648) **call_expression** `Find ( dwID )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L648) **init_declarator** `*pGuid = Find ( dwID )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L649) **if_statement** `if ( !pGuid )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L649) **return_statement** `return false;`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L649) **unary_expression** `!pGuid`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L651) **call_expression** `pGuid->ChangeGuidClub ( dwClubID )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L653) **return_statement** `return true;`


### GLGuidanceAgentMan::ChangeCommission — [L656–664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L656-L664)

`bool GLGuidanceAgentMan::ChangeCommission ( DWORD dwID, float fRate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L658) **call_expression** `Find ( dwID )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L658) **init_declarator** `*pGuid = Find ( dwID )`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L659) **if_statement** `if ( !pGuid )`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L659) **return_statement** `return false;`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L659) **unary_expression** `!pGuid`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L661) **call_expression** `pGuid->ChangeCommission ( fRate )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L663) **return_statement** `return true;`


### GLGuidanceAgentMan::FrameMove — [L666–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L666-L736)

`bool GLGuidanceAgentMan::FrameMove ( float fElapsedAppTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L668) **if_statement** `if ( GLCONST_CHAR::bPKLESS )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L668) **return_statement** `return false;`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L670) **binary_expression** `i<m_vecGuidance.size()`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L670) **call_expression** `m_vecGuidance.size()`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L670) **for_statement** `for ( GUIDANCE_VEC::size_type i=0; i<m_vecGuidance.size(); ++i )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L670) **init_declarator** `i=0`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L670) **update_expression** `++i`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L672) **init_declarator** `&sGuidance = m_vecGuidance[i]`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L674) **call_expression** `sGuidance.IsNewCommission()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L674) **if_statement** `if ( sGuidance.IsNewCommission() )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L676) **call_expression** `sGuidance.UpdateCommission ( fElapsedAppTime )`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L679) **call_expression** `CTime::GetCurrentTime()`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L679) **init_declarator** `cCurTime = CTime::GetCurrentTime()`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L680) **call_expression** `cCurTime.GetDayOfWeek ()`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L680) **init_declarator** `nDayOfWeek = cCurTime.GetDayOfWeek ()`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L681) **call_expression** `cCurTime.GetDay ()`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L681) **init_declarator** `nDay = cCurTime.GetDay ()`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L682) **call_expression** `cCurTime.GetHour()`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L682) **init_declarator** `nHour = cCurTime.GetHour()`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L683) **call_expression** `cCurTime.GetMinute ()`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L683) **init_declarator** `nMinute = cCurTime.GetMinute ()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L685) **call_expression** `sGuidance.IsBattleWeekDay(nDayOfWeek,nDay)`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L685) **init_declarator** `dwORDER = sGuidance.IsBattleWeekDay(nDayOfWeek,nDay)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L686) **binary_expression** `dwORDER!=UINT_MAX`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L686) **if_statement** `if ( dwORDER!=UINT_MAX )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L688) **call_expression** `sGuidance.IsBattleHour ( dwORDER, nHour )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L688) **if_statement** `if ( sGuidance.IsBattleHour ( dwORDER, nHour ) )`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L690) **call_expression** `sGuidance.DoBattleStart ( dwORDER, nDay )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L691) **assignment_expression** `m_fRemainTimer = (float)m_vecGuidance[0].m_dwBattleTime`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L691) **cast_expression** `(float)m_vecGuidance[0].m_dwBattleTime`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L692) **assignment_expression** `m_fTimer = 0.0f`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L697) **call_expression** `sGuidance.UpdateNotifyBattle ( dwORDER, nHour, nMinute )`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L701) **call_expression** `sGuidance.IsBattle()`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L701) **if_statement** `if ( sGuidance.IsBattle() )`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L703) **assignment_expression** `sGuidance.m_fBattleTimer += fElapsedAppTime`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L704) **binary_expression** `sGuidance.m_fBattleTimer > float(sGuidance.m_dwBattleTime)`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L704) **call_expression** `float(sGuidance.m_dwBattleTime)`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L704) **if_statement** `if ( sGuidance.m_fBattleTimer > float(sGuidance.m_dwBattleTime) )`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L706) **call_expression** `sGuidance.DoBattleEnd()`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L711) **call_expression** `m_vecGuidance.empty()`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L711) **if_statement** `if ( !m_vecGuidance.empty() )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L711) **unary_expression** `!m_vecGuidance.empty()`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L713) **call_expression** `m_vecGuidance[0].IsBattle()`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L713) **if_statement** `if ( m_vecGuidance[0].IsBattle() )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L717) **binary_expression** `m_fRemainTimer == m_vecGuidance[0].m_dwBattleTime`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L717) **if_statement** `if ( m_fRemainTimer == m_vecGuidance[0].m_dwBattleTime )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L719) **assignment_expression** `NetMsgBrd.dwTime = (DWORD)m_fRemainTimer`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L719) **cast_expression** `(DWORD)m_fRemainTimer`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L720) **call_expression** `GLAgentServer::GetInstance()`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L720) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L723) **assignment_expression** `m_fTimer += fElapsedAppTime`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L724) **assignment_expression** `m_fRemainTimer -= fElapsedAppTime`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L726) **binary_expression** `m_fTimer > 600.0f`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L726) **if_statement** `if ( m_fTimer > 600.0f )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L728) **assignment_expression** `NetMsgBrd.dwTime = (DWORD)m_fRemainTimer`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L728) **cast_expression** `(DWORD)m_fRemainTimer`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L729) **call_expression** `GLAgentServer::GetInstance()`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L729) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L730) **assignment_expression** `m_fTimer = 0.0f`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L735) **return_statement** `return true;`


### GLGuidanceFieldMan::GetInstance — [L738–742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L738-L742)

`GLGuidanceFieldMan& GLGuidanceFieldMan::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L741) **return_statement** `return cInstance;`


### GLGuidanceFieldMan::SetMapState — [L744–796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L744-L796)

`bool GLGuidanceFieldMan::SetMapState ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L746) **binary_expression** `i<m_vecGuidance.size()`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L746) **call_expression** `m_vecGuidance.size()`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L746) **for_statement** `for ( GUIDANCE_VEC::size_type i=0; i<m_vecGuidance.size(); ++i )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L746) **init_declarator** `i=0`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L746) **update_expression** `++i`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L748) **init_declarator** `&sGuidance = m_vecGuidance[i]`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L750) **binary_expression** `m<sGuidance.m_vecMaps.size()`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L750) **call_expression** `sGuidance.m_vecMaps.size()`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L750) **for_statement** `for ( std::vector<DWORD>::size_type m=0; m<sGuidance.m_vecMaps.size(); ++m )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L750) **init_declarator** `m=0`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L750) **update_expression** `++m`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L752) **init_declarator** `nidMAP ( sGuidance.m_vecMaps[m] )`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L754) **call_expression** `GLGaeaServer::GetInstance()`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L754) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L754) **init_declarator** `*pLandMan = GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L755) **continue_statement** `continue;`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L755) **if_statement** `if ( !pLandMan )`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L755) **unary_expression** `!pLandMan`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L757) **assignment_expression** `pLandMan->m_dwClubMapID = sGuidance.m_dwID`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L758) **assignment_expression** `pLandMan->m_pGuidance = GLGuidanceFieldMan::GetInstance().Find ( sGuidance.m_dwID )`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L758) **call_expression** `GLGuidanceFieldMan::GetInstance()`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L758) **call_expression** `GLGuidanceFieldMan::GetInstance().Find ( sGuidance.m_dwID )`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L760) **assignment_expression** `pLandMan->m_dwGuidClubID = sGuidance.m_dwGuidanceClub`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L761) **assignment_expression** `pLandMan->m_fCommissionRate = sGuidance.m_fCommissionPercent`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L764) **init_declarator** `nidHallMAP ( sGuidance.m_dwClubHallMap )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L765) **call_expression** `GLGaeaServer::GetInstance()`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L765) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( nidHallMAP )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L765) **init_declarator** `*pLandMan = GLGaeaServer::GetInstance().GetByMapID ( nidHallMAP )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L766) **if_statement** `if ( pLandMan )`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L768) **assignment_expression** `pLandMan->m_dwClubMapID = sGuidance.m_dwID`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L769) **assignment_expression** `pLandMan->m_pGuidance = GLGuidanceFieldMan::GetInstance().Find ( sGuidance.m_dwID )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L769) **call_expression** `GLGuidanceFieldMan::GetInstance()`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L769) **call_expression** `GLGuidanceFieldMan::GetInstance().Find ( sGuidance.m_dwID )`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L771) **assignment_expression** `pLandMan->m_bGuidBattleMapHall = true`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L772) **assignment_expression** `pLandMan->m_dwGuidClubID = sGuidance.m_dwGuidanceClub`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L773) **assignment_expression** `pLandMan->m_fCommissionRate = sGuidance.m_fCommissionPercent`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L776) **init_declarator** `nidMAP ( sGuidance.m_dwClubMap )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L777) **call_expression** `GLGaeaServer::GetInstance()`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L777) **call_expression** `GLGaeaServer::GetInstance().FindMapNode ( nidMAP )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L777) **init_declarator** `*pMAPNODE = GLGaeaServer::GetInstance().FindMapNode ( nidMAP )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L778) **if_statement** `if ( pMAPNODE )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L780) **assignment_expression** `pMAPNODE->bBattleZone = TRUE`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L783) **assignment_expression** `pLandMan = GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L783) **call_expression** `GLGaeaServer::GetInstance()`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L783) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L784) **if_statement** `if ( pLandMan )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L786) **assignment_expression** `pLandMan->m_dwClubMapID = sGuidance.m_dwID`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L787) **assignment_expression** `pLandMan->m_pGuidance = GLGuidanceFieldMan::GetInstance().Find ( sGuidance.m_dwID )`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L787) **call_expression** `GLGuidanceFieldMan::GetInstance()`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L787) **call_expression** `GLGuidanceFieldMan::GetInstance().Find ( sGuidance.m_dwID )`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L789) **assignment_expression** `pLandMan->m_bGuidBattleMap = true`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L790) **assignment_expression** `pLandMan->m_dwGuidClubID = sGuidance.m_dwGuidanceClub`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L791) **assignment_expression** `pLandMan->m_fCommissionRate = sGuidance.m_fCommissionPercent`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L795) **return_statement** `return true;`


### GLGuidanceFieldMan::BeginBattle — [L798–817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L798-L817)

`bool GLGuidanceFieldMan::BeginBattle ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L800) **call_expression** `Find ( dwID )`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L800) **init_declarator** `*pGuid = Find ( dwID )`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L801) **if_statement** `if ( !pGuid )`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L801) **return_statement** `return false;`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L801) **unary_expression** `!pGuid`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L803) **assignment_expression** `pGuid->m_bBattle = true`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L807) **binary_expression** `i<GLGuidance::MAX_MAP_LOCK`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L807) **for_statement** `for( int i=0; i<GLGuidance::MAX_MAP_LOCK; ++i )`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L807) **init_declarator** `i=0`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L807) **update_expression** `++i`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L809) **init_declarator** `nidmap ( pGuid->m_dwMapLock[i] )`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L810) **call_expression** `GLGaeaServer::GetInstance()`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L810) **call_expression** `GLGaeaServer::GetInstance().GetByMapID( nidmap )`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L810) **init_declarator** `* pLandMan = GLGaeaServer::GetInstance().GetByMapID( nidmap )`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L811) **if_statement** `if ( pLandMan )`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L812) **assignment_expression** `pLandMan->m_bClubWarLock = true`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L816) **return_statement** `return true;`


### GLGuidanceFieldMan::EndBattle — [L819–854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L819-L854)

`bool GLGuidanceFieldMan::EndBattle ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L821) **call_expression** `Find ( dwID )`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L821) **init_declarator** `*pGuid = Find ( dwID )`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L822) **if_statement** `if ( !pGuid )`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L822) **return_statement** `return false;`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L822) **unary_expression** `!pGuid`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L824) **assignment_expression** `pGuid->m_bBattle = false`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L827) **assignment_expression** `pGuid->m_bBattleEndCheck = true`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L828) **assignment_expression** `pGuid->m_fCHECK_TIME = 10.0f`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L830) **call_expression** `GLGaeaServer::GetInstance()`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L830) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( pGuid->m_dwClubMap )`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L830) **init_declarator** `*pLandMan = GLGaeaServer::GetInstance().GetByMapID ( pGuid->m_dwClubMap )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L831) **if_statement** `if ( pLandMan )`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L833) **call_expression** `pLandMan->DoGateOutPCAll ( pGuid->m_dwGuidanceClub, pGuid->m_dwCLubMapGate )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L835) **binary_expression** `n < pGuid->m_vecAwardMob.size()`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L835) **call_expression** `pGuid->m_vecAwardMob.size()`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L835) **for_statement** `for ( size_t n=0; n < pGuid->m_vecAwardMob.size(); ++n )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L835) **init_declarator** `n=0`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L835) **update_expression** `++n`
- [L837–839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L837-L839) **call_expression** `pLandMan->DropCrow( pGuid->m_vecAwardMob[n].nidGenMob, pGuid->m_vecAwardMob[n].wGenPosX, pGuid->m_vecAwardMob[n].wGenPosY )`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L845) **binary_expression** `i<GLGuidance::MAX_MAP_LOCK`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L845) **for_statement** `for( int i=0; i<GLGuidance::MAX_MAP_LOCK; ++i )`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L845) **init_declarator** `i=0`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L845) **update_expression** `++i`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L847) **init_declarator** `nidmap ( pGuid->m_dwMapLock[i] )`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L848) **call_expression** `GLGaeaServer::GetInstance()`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L848) **call_expression** `GLGaeaServer::GetInstance().GetByMapID( nidmap )`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L848) **init_declarator** `* pLandMan = GLGaeaServer::GetInstance().GetByMapID( nidmap )`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L849) **if_statement** `if ( pLandMan )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L850) **assignment_expression** `pLandMan->m_bClubWarLock = false`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L853) **return_statement** `return true;`


### GLGuidanceFieldMan::ChangeGuidClub — [L856–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L856-L891)

`bool GLGuidanceFieldMan::ChangeGuidClub ( DWORD dwID, DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L858) **call_expression** `Find ( dwID )`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L858) **init_declarator** `*pGuid = Find ( dwID )`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L859) **if_statement** `if ( !pGuid )`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L859) **return_statement** `return false;`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L859) **unary_expression** `!pGuid`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L861) **assignment_expression** `pGuid->m_dwGuidanceClub = dwClubID`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L862) **assignment_expression** `pGuid->m_fCommissionPercent = pGuid->m_fDefaultCommissionPer`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L864) **binary_expression** `m<pGuid->m_vecMaps.size()`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L864) **call_expression** `pGuid->m_vecMaps.size()`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L864) **for_statement** `for ( std::vector<DWORD>::size_type m=0; m<pGuid->m_vecMaps.size(); ++m )`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L864) **init_declarator** `m=0`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L864) **update_expression** `++m`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L866) **init_declarator** `nidMAP ( pGuid->m_vecMaps[m] )`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L867) **call_expression** `GLGaeaServer::GetInstance()`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L867) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L867) **init_declarator** `*pLandMan = GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L868) **continue_statement** `continue;`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L868) **if_statement** `if ( !pLandMan )`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L868) **unary_expression** `!pLandMan`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L870) **assignment_expression** `pLandMan->m_dwGuidClubID = pGuid->m_dwGuidanceClub`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L871) **assignment_expression** `pLandMan->m_fCommissionRate = pGuid->m_fCommissionPercent`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L874) **init_declarator** `nidHallMAP ( pGuid->m_dwClubHallMap )`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L875) **call_expression** `GLGaeaServer::GetInstance()`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L875) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( nidHallMAP )`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L875) **init_declarator** `*pLandMan = GLGaeaServer::GetInstance().GetByMapID ( nidHallMAP )`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L876) **if_statement** `if ( pLandMan )`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L878) **assignment_expression** `pLandMan->m_dwGuidClubID = pGuid->m_dwGuidanceClub`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L879) **assignment_expression** `pLandMan->m_fCommissionRate = pGuid->m_fCommissionPercent`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L882) **init_declarator** `nidMAP ( pGuid->m_dwClubMap )`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L883) **assignment_expression** `pLandMan = GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L883) **call_expression** `GLGaeaServer::GetInstance()`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L883) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L884) **if_statement** `if ( pLandMan )`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L886) **assignment_expression** `pLandMan->m_dwGuidClubID = pGuid->m_dwGuidanceClub`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L887) **assignment_expression** `pLandMan->m_fCommissionRate = pGuid->m_fCommissionPercent`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L890) **return_statement** `return true;`


### GLGuidanceFieldMan::ChangeCommission — [L893–927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L893-L927)

`bool GLGuidanceFieldMan::ChangeCommission ( DWORD dwID, float fRate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L895) **call_expression** `Find ( dwID )`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L895) **init_declarator** `*pGuid = Find ( dwID )`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L896) **if_statement** `if ( !pGuid )`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L896) **return_statement** `return false;`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L896) **unary_expression** `!pGuid`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L898) **assignment_expression** `fRate = 0.0f`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L898) **binary_expression** `0 > fRate`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L898) **if_statement** `if ( 0 > fRate )`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L899) **assignment_expression** `fRate = GLCONST_CHAR::fMAX_COMMISSION`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L899) **binary_expression** `GLCONST_CHAR::fMAX_COMMISSION < fRate`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L899) **if_statement** `if ( GLCONST_CHAR::fMAX_COMMISSION < fRate )`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L901) **assignment_expression** `pGuid->m_fCommissionPercent = fRate`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L903) **binary_expression** `m<pGuid->m_vecMaps.size()`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L903) **call_expression** `pGuid->m_vecMaps.size()`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L903) **for_statement** `for ( std::vector<DWORD>::size_type m=0; m<pGuid->m_vecMaps.size(); ++m )`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L903) **init_declarator** `m=0`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L903) **update_expression** `++m`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L905) **init_declarator** `nidMAP ( pGuid->m_vecMaps[m] )`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L906) **call_expression** `GLGaeaServer::GetInstance()`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L906) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L906) **init_declarator** `*pLandMan = GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L907) **continue_statement** `continue;`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L907) **if_statement** `if ( !pLandMan )`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L907) **unary_expression** `!pLandMan`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L909) **assignment_expression** `pLandMan->m_fCommissionRate = pGuid->m_fCommissionPercent`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L912) **init_declarator** `nidHallMAP ( pGuid->m_dwClubHallMap )`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L913) **call_expression** `GLGaeaServer::GetInstance()`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L913) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( nidHallMAP )`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L913) **init_declarator** `*pLandMan = GLGaeaServer::GetInstance().GetByMapID ( nidHallMAP )`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L914) **if_statement** `if ( pLandMan )`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L916) **assignment_expression** `pLandMan->m_fCommissionRate = pGuid->m_fCommissionPercent`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L919) **init_declarator** `nidMAP ( pGuid->m_dwClubMap )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.cpp#L920) **assignment_expression** `pLandMan = GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
