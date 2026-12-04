# RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp — part 1

[Back to file index](GLClubDeathMatch.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L2) `algorithm` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L4) `GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L5) `gltexfile.h` — basename-candidate: [RanSource/Lib_Engine/Common/gltexfile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/gltexfile.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L6) `IniLoader.h` — basename-candidate: [RanSource/Lib_Engine/Common/IniLoader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IniLoader.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L7) `GLClubDeathMatch.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L8) `GLLandMan.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L10) `GLGaeaServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L11) `GLAgentServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServer.h)


## Types, fields, declarations, enumerators and macros
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L14-L15) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L13) `#ifdef _DEBUG`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L14) `#define new DEBUG_NEW`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L15) `#endif`


## Function list
- [L17–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L17-L37) `GLClubDeathMatch::GLClubDeathMatch () : m_dwID(UINT_MAX), m_dwClubMap(0), m_dwCLubMapGate(0), m_dwClubHallMap(0), m_dwClubHallGate(0), m_dwWinClub(CLUB_NULL), m_dwBattleTime(3600), m_bNotifyOneHour(false), m_bNotifyHalfHour(false), m_bNotify10MinHour(false), m_emBattleState(BATTLE_NOSTART), m_dwBattleOrder(0), m_dwLastBattleDay(0), m_fBattleTimer(0.0f), m_fCHECK_TIMER(0.0f), m_fCHECK_TIME(0.0f), m_bBattleEndCheck(false), m_fRankingUpdate(0.0f)` → [`GLClubDeathMatch`](../../../symbols/c0.md#sym-c02a0763a5bea9a33b3377377370ed0e66512867)
- [L39–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L39-L67) `GLClubDeathMatch& GLClubDeathMatch::operator= ( const GLClubDeathMatch& value )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L69–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L69-L130) `bool GLClubDeathMatch::Load ( std::string strFile )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L132–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L132-L144) `DWORD GLClubDeathMatch::IsBattleWeekDay ( int nDayOfWeek, int nDay )` → [`IsBattleWeekDay`](../../../symbols/e5.md#sym-e5c03744d907d8e7ba5dca9879d4208f5c4981d0)
- [L146–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L146-L161) `bool GLClubDeathMatch::IsBattleHour ( DWORD dwORDER, int nHour )` → [`IsBattleHour`](../../../symbols/36.md#sym-36fcef822c9588f49eaeb5f459d4d75649b94aea)
- [L163–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L163-L166) `void GLClubDeathMatch::UpdateBattleDay ( int nDay )` → [`UpdateBattleDay`](../../../symbols/ed.md#sym-ed823c940a6d05824cdbf8a25c989dac31c489cf)
- [L168–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L168-L219) `void GLClubDeathMatch::UpdateNotifyBattle ( DWORD dwORDER, int nHour, int nMinute )` → [`UpdateNotifyBattle`](../../../symbols/69.md#sym-695e65e19554efeee0467a201c5c31f1932a5472)
- [L221–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L221-L239) `void GLClubDeathMatch::DoBattleStart ( DWORD dwORDER, int nDay )` → [`DoBattleStart`](../../../symbols/8c.md#sym-8c00d9e5a1cfe2c61d1a9ca6fd4076238df75a5c)
- [L241–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L241-L265) `void GLClubDeathMatch::DoBattleEnd()` → [`DoBattleEnd`](../../../symbols/8c.md#sym-8c123ac5bc73600a89d4b4e15de3eaf38362d5b9)
- [L267–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L267-L285) `void GLClubDeathMatch::CheckExtraClub ( float fElaps )` → [`CheckExtraClub`](../../../symbols/de.md#sym-dee52f1fea9fea9f5d83a5836fc70663ad8d621b)
- [L287–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L287-L314) `void GLClubDeathMatch::CheckAwardClub( float fElaps )` → [`CheckAwardClub`](../../../symbols/28.md#sym-287b0233cee35c6daece694a84e7e851776cffb8)
- [L316–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L316-L323) `bool GLClubDeathMatch::IsEnterMap( DWORD dwClubID )` → [`IsEnterMap`](../../../symbols/f2.md#sym-f247bec3b6c9a182c92216bb0afe0cc642c469d6)
- [L325–334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L325-L334) `SCDM_RANK_INFO* GLClubDeathMatch::GetCDMRankInof( DWORD dwClubID )` → [`GetCDMRankInof`](../../../symbols/5e.md#sym-5e878be13fd7aef8c3926c73ef8098663c5b5f70)
- [L336–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L336-L381) `void GLClubDeathMatch::AddCDMScore( DWORD dwKillClub, DWORD dwDeathClub )` → [`AddCDMScore`](../../../symbols/6d.md#sym-6d3273145ba18f18ae12110dc256312ab51db4bf)
- [L383–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L383-L402) `bool GLClubDeathMatchMan::Load ( std::vector<std::string> &vecFiles )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L404–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L404-L418) `GLClubDeathMatch* GLClubDeathMatchMan::Find ( DWORD dwID )` → [`Find`](../../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61)
- [L420–430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L420-L430) `bool GLClubDeathMatchMan::IsBattle ()` → [`IsBattle`](../../../symbols/b8.md#sym-b8798cc205c2358e4b92929190b2a68c8801ac6e)
- [L432–436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L432-L436) `GLClubDeathMatchAgentMan& GLClubDeathMatchAgentMan::GetInstance()` → [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L438–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L438-L461) `bool GLClubDeathMatchAgentMan::SetMapState ()` → [`SetMapState`](../../../symbols/96.md#sym-965054795e7d52b89440434cd40dca540a6a3d12)
- [L463–527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L463-L527) `bool GLClubDeathMatchAgentMan::FrameMove ( float fElapsedAppTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L529–533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L529-L533) `GLClubDeathMatchFieldMan& GLClubDeathMatchFieldMan::GetInstance()` → [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L535–565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L535-L565) `bool GLClubDeathMatchFieldMan::SetMapState ()` → [`SetMapState`](../../../symbols/96.md#sym-965054795e7d52b89440434cd40dca540a6a3d12)
- [L566–574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L566-L574) `bool GLClubDeathMatchFieldMan::ReadyBattle( DWORD dwID )` → [`ReadyBattle`](../../../symbols/60.md#sym-60fbc99764f4ce3937a9f228bdf3c916992c2443)
- [L576–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L576-L584) `bool GLClubDeathMatchFieldMan::BeginBattle ( DWORD dwID )` → [`BeginBattle`](../../../symbols/77.md#sym-7711205a8574163f719e453b43836d735f93c17d)
- [L586–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L586-L601) `bool GLClubDeathMatchFieldMan::EndBattle ( DWORD dwID )` → [`EndBattle`](../../../symbols/43.md#sym-4378bf54617baa7af6891e327d025da3e8fe0872)
- [L603–609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L603-L609) `const std::string GLClubDeathMatchFieldMan::GetName ( DWORD dwID )` → [`GetName`](../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L611–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L611-L621) `DWORD GLClubDeathMatchFieldMan::GetWinClubID ( DWORD dwClubID )` → [`GetWinClubID`](../../../symbols/dd.md#sym-dd2736e8bb1777c66026f66e1adea3307e8a3ea0)
- [L623–653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L623-L653) `bool GLClubDeathMatchFieldMan::FrameMove ( float fElaps )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L655–738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L655-L738) `void GLClubDeathMatchFieldMan::UpdateCDMRanking( DWORD dwID )` → [`UpdateCDMRanking`](../../../symbols/f1.md#sym-f1fd2f72ee6609a3bf4961e4c7a7d296536a11c3)
- [L740–814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L740-L814) `void GLClubDeathMatchFieldMan::CDMAwardItem( DWORD dwID )` → [`CDMAwardItem`](../../../symbols/2b.md#sym-2b32cf497dd9578e13980a7d0efd263d346c2dd5)


### GLClubDeathMatch::GLClubDeathMatch — [L17–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L17-L37)

`GLClubDeathMatch::GLClubDeathMatch () : m_dwID(UINT_MAX), m_dwClubMap(0), m_dwCLubMapGate(0), m_dwClubHallMap(0), m_dwClubHallGate(0), m_dwWinClub(CLUB_NULL), m_dwBattleTime(3600), m_bNotifyOneHour(false), m_bNotifyHalfHour(false), m_bNotify10MinHour(false), m_emBattleState(BATTLE_NOSTART), m_dwBattleOrder(0), m_dwLastBattleDay(0), m_fBattleTimer(0.0f), m_fCHECK_TIMER(0.0f), m_fCHECK_TIME(0.0f), m_bBattleEndCheck(false), m_fRankingUpdate(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### GLClubDeathMatch::operator= — [L39–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L39-L67)

`GLClubDeathMatch& GLClubDeathMatch::operator= ( const GLClubDeathMatch& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L41) **assignment_expression** `m_dwID = value.m_dwID`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L42) **assignment_expression** `m_strName = value.m_strName`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L43) **assignment_expression** `m_dwClubMap = value.m_dwClubMap`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L44) **assignment_expression** `m_dwCLubMapGate = value.m_dwCLubMapGate`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L45) **assignment_expression** `m_dwClubHallMap = value.m_dwClubHallMap`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L46) **assignment_expression** `m_dwClubHallGate = value.m_dwClubHallGate`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L47) **assignment_expression** `m_dwBattleTime = value.m_dwBattleTime`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L48) **assignment_expression** `m_sCdmAwardItem = value.m_sCdmAwardItem`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L49) **assignment_expression** `m_dwWinClub = value.m_dwWinClub`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L50) **assignment_expression** `m_bNotifyOneHour = value.m_bNotifyOneHour`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L51) **assignment_expression** `m_bNotifyHalfHour = value.m_bNotifyHalfHour`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L52) **assignment_expression** `m_bNotify10MinHour = value.m_bNotify10MinHour`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L53) **assignment_expression** `m_emBattleState = value.m_emBattleState`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L54) **assignment_expression** `m_dwLastBattleDay = value.m_dwLastBattleDay`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L55) **assignment_expression** `m_fBattleTimer = value.m_fBattleTimer`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L56) **assignment_expression** `m_fCHECK_TIMER = value.m_fCHECK_TIMER`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L57) **assignment_expression** `m_fCHECK_TIME = value.m_fCHECK_TIME`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L58) **assignment_expression** `m_bBattleEndCheck = value.m_bBattleEndCheck`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L59) **assignment_expression** `m_vecCdmAwardChar = value.m_vecCdmAwardChar`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L60) **assignment_expression** `m_fRankingUpdate = value.m_fRankingUpdate`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L63) **binary_expression** `i<MAX_TIME`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L63) **for_statement** `for ( int i=0; i<MAX_TIME; ++i )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L63) **init_declarator** `i=0`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L63) **update_expression** `++i`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L64) **assignment_expression** `m_sCdmTIME[i] = value.m_sCdmTIME[i]`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L66) **return_statement** `return *this;`


### GLClubDeathMatch::Load — [L69–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L69-L130)

`bool GLClubDeathMatch::Load ( std::string strFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L71) **call_expression** `strFile.empty()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L71) **if_statement** `if( strFile.empty() )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L71) **return_statement** `return FALSE;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L74) **assignment_expression** `strPath = GLOGIC::GetServerPath ()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L74) **call_expression** `GLOGIC::GetServerPath ()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L75) **assignment_expression** `strPath += strFile`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L79) **if_statement** `if( GLOGIC::bGLOGIC_ZIPFILE )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L80) **call_expression** `cFILE.SetZipFile( GLOGIC::strGLOGIC_SERVER_ZIPFILE )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L82) **call_expression** `cFILE.open ( strPath, true )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L82) **if_statement** `if( !cFILE.open ( strPath, true ) )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L82) **unary_expression** `!cFILE.open ( strPath, true )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L84) **call_expression** `CDebugSet::ToLogFile ( "<string>", strFile.c_str() )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L84) **call_expression** `strFile.c_str()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L85) **return_statement** `return false;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L88) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 1, m_dwID )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L89) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 1, m_strName )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L92) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 2, nidMAP.wMainID )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L93) **call_expression** `cFILE.getflag( "<string>", "<string>", 1, 2, nidMAP.wSubID )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L94) **assignment_expression** `m_dwClubMap = nidMAP.dwID`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L96) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 1, m_dwCLubMapGate )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L98) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 2, nidMAP.wMainID )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L99) **call_expression** `cFILE.getflag( "<string>", "<string>", 1, 2, nidMAP.wSubID )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L100) **assignment_expression** `m_dwClubHallMap = nidMAP.dwID`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L102) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 1, m_dwClubHallGate )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L104) **call_expression** `cFILE.GetKeySize( "<string>", "<string>" )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L104) **init_declarator** `dwNUM = cFILE.GetKeySize( "<string>", "<string>" )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L105) **binary_expression** `dwNUM > 4`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L105) **if_statement** `if( dwNUM > 4 )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L107) **call_expression** `CDebugSet::ToLogFile( "<string>", strFile.c_str() )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L107) **call_expression** `strFile.c_str()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L108) **return_statement** `return false;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L111) **binary_expression** `i<dwNUM`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L111) **for_statement** `for( DWORD i=0; i<dwNUM; ++i )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L111) **init_declarator** `i=0`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L111) **update_expression** `++i`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L113) **call_expression** `cFILE.getflag( i, "<string>", "<string>", 0, 2, m_sCdmTIME[i].dwWeekDay )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L114) **call_expression** `cFILE.getflag( i, "<string>", "<string>", 1, 2, m_sCdmTIME[i].dwStartTime )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L117) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 1, m_dwBattleTime )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L119) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 2, m_sCdmAwardItem.nAwardItem[0].wMainID )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L120) **call_expression** `cFILE.getflag( "<string>", "<string>", 1, 2, m_sCdmAwardItem.nAwardItem[0].wSubID )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L121) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 2, m_sCdmAwardItem.nAwardItem[1].wMainID )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L122) **call_expression** `cFILE.getflag( "<string>", "<string>", 1, 2, m_sCdmAwardItem.nAwardItem[1].wSubID )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L123) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 2, m_sCdmAwardItem.nAwardItem[2].wMainID )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L124) **call_expression** `cFILE.getflag( "<string>", "<string>", 1, 2, m_sCdmAwardItem.nAwardItem[2].wSubID )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L125) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 2, m_sCdmAwardItem.nAwardItem[3].wMainID )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L126) **call_expression** `cFILE.getflag( "<string>", "<string>", 1, 2, m_sCdmAwardItem.nAwardItem[3].wSubID )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L128) **call_expression** `cFILE.getflag( "<string>", "<string>", 0, 1, m_sCdmAwardItem.dwAwardLimit )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L129) **return_statement** `return true;`


### GLClubDeathMatch::IsBattleWeekDay — [L132–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L132-L144)

`DWORD GLClubDeathMatch::IsBattleWeekDay ( int nDayOfWeek, int nDay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L134) **call_expression** `IsBattle()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L134) **if_statement** `if ( IsBattle() )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L134) **return_statement** `return UINT_MAX;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L136) **binary_expression** `i<MAX_TIME`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L136) **for_statement** `for ( DWORD i=0; i<MAX_TIME; ++i )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L136) **init_declarator** `i=0`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L136) **update_expression** `++i`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L138) **binary_expression** `(nDayOfWeek==m_sCdmTIME[i].dwWeekDay) && (m_dwLastBattleDay!=nDay)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L138) **binary_expression** `m_dwLastBattleDay!=nDay`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L138) **binary_expression** `nDayOfWeek==m_sCdmTIME[i].dwWeekDay`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L138) **if_statement** `if ( (nDayOfWeek==m_sCdmTIME[i].dwWeekDay) && (m_dwLastBattleDay!=nDay) )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L140) **return_statement** `return i;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L143) **return_statement** `return UINT_MAX;`


### GLClubDeathMatch::IsBattleHour — [L146–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L146-L161)

`bool GLClubDeathMatch::IsBattleHour ( DWORD dwORDER, int nHour )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L148) **binary_expression** `dwORDER>=MAX_TIME`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L148) **if_statement** `if ( dwORDER>=MAX_TIME )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L150) **return_statement** `return false;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L153) **binary_expression** `m_sCdmTIME[dwORDER].dwStartTime == nHour`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L153) **if_statement** `if (m_sCdmTIME[dwORDER].dwStartTime == nHour)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L155) **return_statement** `return true;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L159) **return_statement** `return false;`


### GLClubDeathMatch::UpdateBattleDay — [L163–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L163-L166)

`void GLClubDeathMatch::UpdateBattleDay ( int nDay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L165) **assignment_expression** `m_dwLastBattleDay = nDay`


### GLClubDeathMatch::UpdateNotifyBattle — [L168–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L168-L219)

`void GLClubDeathMatch::UpdateNotifyBattle ( DWORD dwORDER, int nHour, int nMinute )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L170) **binary_expression** `dwORDER>=MAX_TIME`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L170) **if_statement** `if ( dwORDER>=MAX_TIME )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L170) **return_statement** `return;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L172) **init_declarator** `dwOTime = m_sCdmTIME[dwORDER].dwStartTime`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L173) **binary_expression** `dwOTime <= 0`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L173) **if_statement** `if ( dwOTime <= 0 )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L173) **return_statement** `return;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L175) **assignment_expression** `dwOTime -= 1`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L176) **binary_expression** `nHour == dwOTime`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L176) **if_statement** `if ( nHour == dwOTime )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L178) **if_statement** `if ( !m_bNotifyOneHour )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L178) **unary_expression** `!m_bNotifyOneHour`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L180) **assignment_expression** `m_bNotifyOneHour = true`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L183) **assignment_expression** `NetMsgBrd.nTIME = 60-nMinute`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L183) **binary_expression** `60-nMinute`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L184) **call_expression** `StringCchCopy ( NetMsgBrd.szName, GLMSG::SNET_CLUB_DEATHMATCH_START_BRD::TEXT_LEN, m_strName.c_str() )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L184) **call_expression** `m_strName.c_str()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L185) **call_expression** `GLAgentServer::GetInstance()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L185) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L188) **binary_expression** `nMinute == 30`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L188) **if_statement** `if ( nMinute == 30 )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L190) **if_statement** `if ( !m_bNotifyHalfHour )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L190) **unary_expression** `!m_bNotifyHalfHour`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L192) **assignment_expression** `m_bNotifyHalfHour = true`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L195) **assignment_expression** `NetMsgBrd.nTIME = 30`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L196) **call_expression** `StringCchCopy ( NetMsgBrd.szName, GLMSG::SNET_CLUB_DEATHMATCH_START_BRD::TEXT_LEN, m_strName.c_str() )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L196) **call_expression** `m_strName.c_str()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L197) **call_expression** `GLAgentServer::GetInstance()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L197) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L201) **binary_expression** `nMinute == 50`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L201) **if_statement** `if ( nMinute == 50 )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L203) **if_statement** `if ( !m_bNotify10MinHour )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L203) **unary_expression** `!m_bNotify10MinHour`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L205) **assignment_expression** `m_bNotify10MinHour = true`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L206) **assignment_expression** `m_emBattleState = BATTLE_READY`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L209) **assignment_expression** `NetMsgBrd.nTIME = 10`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L210) **call_expression** `StringCchCopy ( NetMsgBrd.szName, GLMSG::SNET_CLUB_DEATHMATCH_START_BRD::TEXT_LEN, m_strName.c_str() )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L210) **call_expression** `m_strName.c_str()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L211) **call_expression** `GLAgentServer::GetInstance()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L211) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L214) **assignment_expression** `NetMsgFld.dwID = m_dwID`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L215) **call_expression** `GLAgentServer::GetInstance()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L215) **call_expression** `GLAgentServer::GetInstance().SENDTOCHANNEL ( &NetMsgFld, 0 )`


### GLClubDeathMatch::DoBattleStart — [L221–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L221-L239)

`void GLClubDeathMatch::DoBattleStart ( DWORD dwORDER, int nDay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L223) **assignment_expression** `m_emBattleState = BATTLE_START`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L224) **assignment_expression** `m_dwBattleOrder = dwORDER`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L225) **assignment_expression** `m_fRankingUpdate = 0.0f`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L226) **call_expression** `m_vecCdmAwardChar.clear()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L227) **call_expression** `m_mapCdmScore.clear()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L229) **call_expression** `UpdateBattleDay ( nDay )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L232) **assignment_expression** `NetMsgFld.dwID = m_dwID`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L233) **call_expression** `GLAgentServer::GetInstance()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L233) **call_expression** `GLAgentServer::GetInstance().SENDTOCHANNEL ( &NetMsgFld, 0 )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L236) **assignment_expression** `NetMsgBrd.nTIME = 0`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L237) **call_expression** `StringCchCopy ( NetMsgBrd.szName, GLMSG::SNET_CLUB_BATTLE_START_BRD::TEXT_LEN, m_strName.c_str() )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L237) **call_expression** `m_strName.c_str()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L238) **call_expression** `GLAgentServer::GetInstance()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L238) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`


### GLClubDeathMatch::DoBattleEnd — [L241–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L241-L265)

`void GLClubDeathMatch::DoBattleEnd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L243) **assignment_expression** `m_emBattleState = BATTLE_END`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L244) **assignment_expression** `m_dwBattleOrder = UINT_MAX`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L246) **assignment_expression** `m_bNotifyOneHour = false`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L247) **assignment_expression** `m_bNotifyHalfHour = false`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L248) **assignment_expression** `m_bNotify10MinHour = false`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L249) **assignment_expression** `m_fBattleTimer = 0.0f`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L250) **assignment_expression** `m_fRankingUpdate = 0.0f`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L252) **call_expression** `GLAgentServer::GetInstance()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L252) **call_expression** `GLAgentServer::GetInstance().GetClubMan()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L252) **call_expression** `GLAgentServer::GetInstance().GetClubMan().GetClub(m_dwWinClub)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L252) **init_declarator** `*pCLUB = GLAgentServer::GetInstance().GetClubMan().GetClub(m_dwWinClub)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L255) **assignment_expression** `strClubName = pCLUB->m_szName`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L255) **if_statement** `if ( pCLUB )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L258) **assignment_expression** `NetMsgFld.dwID = m_dwID`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L259) **call_expression** `GLAgentServer::GetInstance()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L259) **call_expression** `GLAgentServer::GetInstance().SENDTOCHANNEL ( &NetMsgFld, 0 )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L262) **call_expression** `StringCchCopy ( NetMsgBrd.szName, GLMSG::SNET_CLUB_DEATHMATCH_END_BRD::TEXT_LEN, m_strName.c_str() )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L262) **call_expression** `m_strName.c_str()`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L263) **call_expression** `StringCchCopy ( NetMsgBrd.szClubName, CHAR_SZNAME, strClubName.c_str() )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L263) **call_expression** `strClubName.c_str()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L264) **call_expression** `GLAgentServer::GetInstance()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L264) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`


### GLClubDeathMatch::CheckExtraClub — [L267–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L267-L285)

`void GLClubDeathMatch::CheckExtraClub ( float fElaps )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L269) **assignment_expression** `m_fCHECK_TIMER += fElaps`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L270) **binary_expression** `m_fCHECK_TIMER > m_fCHECK_TIME`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L270) **if_statement** `if ( m_fCHECK_TIMER > m_fCHECK_TIME )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L272) **binary_expression** `m_fCHECK_TIME >= 300.0f`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L272) **if_statement** `if ( m_fCHECK_TIME >= 300.0f )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L274) **assignment_expression** `m_bBattleEndCheck = false`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L275) **assignment_expression** `m_fCHECK_TIMER = 0.0f`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L278) **call_expression** `GLGaeaServer::GetInstance()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L278) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( m_dwClubMap )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L278) **init_declarator** `*pLandMan = GLGaeaServer::GetInstance().GetByMapID ( m_dwClubMap )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L279) **if_statement** `if ( pLandMan )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L281) **call_expression** `pLandMan->DoGateOutPCAll ( m_dwCLubMapGate )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L283) **assignment_expression** `m_fCHECK_TIME += 10.0f`


### GLClubDeathMatch::CheckAwardClub — [L287–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L287-L314)

`void GLClubDeathMatch::CheckAwardClub( float fElaps )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L289) **assignment_expression** `m_fCHECK_TIMER += fElaps`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L290) **binary_expression** `m_fCHECK_TIMER > m_fCHECK_TIME`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L290) **if_statement** `if ( m_fCHECK_TIMER > m_fCHECK_TIME )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L292) **binary_expression** `m_fCHECK_TIME < 30.0f`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L292) **if_statement** `if ( m_fCHECK_TIME < 30.0f )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L294) **assignment_expression** `m_fCHECK_TIME += 10.0f`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L295) **return_statement** `return;`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L298) **assignment_expression** `m_fCHECK_TIME = 999.0f`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L301) **binary_expression** `m_fCHECK_TIMER > 60.0f`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L301) **if_statement** `if ( m_fCHECK_TIMER > 60.0f )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L303) **call_expression** `SetBattle( EM_BATTLE_STATE::BATTLE_END )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L304) **assignment_expression** `m_fCHECK_TIMER = 0.0f`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L305) **assignment_expression** `m_fCHECK_TIME = 0.0f`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L307) **assignment_expression** `m_bBattleEndCheck = true`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L309) **call_expression** `m_vecCdmAwardChar.clear()`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L310) **call_expression** `m_mapCdmScore.clear()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L312) **return_statement** `return;`


### GLClubDeathMatch::IsEnterMap — [L316–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L316-L323)

`bool GLClubDeathMatch::IsEnterMap( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L318) **binary_expression** `dwClubID == CLUB_NULL`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L318) **if_statement** `if ( dwClubID == CLUB_NULL )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L318) **return_statement** `return false;`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L319) **call_expression** `IsBattle()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L319) **if_statement** `if ( IsBattle() )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L319) **return_statement** `return true;`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L320) **call_expression** `IsBattleReady()`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L320) **if_statement** `if ( IsBattleReady() )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L320) **return_statement** `return true;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L322) **return_statement** `return false;`


### GLClubDeathMatch::GetCDMRankInof — [L325–334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L325-L334)

`SCDM_RANK_INFO* GLClubDeathMatch::GetCDMRankInof( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L327) **call_expression** `m_mapCdmScore.find( dwClubID )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L327) **init_declarator** `pos = m_mapCdmScore.find( dwClubID )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L328) **binary_expression** `pos == m_mapCdmScore.end()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L328) **call_expression** `m_mapCdmScore.end()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L328) **if_statement** `if( pos == m_mapCdmScore.end() )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L330) **return_statement** `return NULL;`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L333) **return_statement** `return &(*pos).second;`


### GLClubDeathMatch::AddCDMScore — [L336–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L336-L381)

`void GLClubDeathMatch::AddCDMScore( DWORD dwKillClub, DWORD dwDeathClub )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L338) **call_expression** `IsBattle()`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L338) **if_statement** `if ( !IsBattle() )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L338) **return_statement** `return;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L338) **unary_expression** `!IsBattle()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L340) **call_expression** `GetCDMRankInof( dwKillClub )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L340) **init_declarator** `* pKillCdmRankInfo = GetCDMRankInof( dwKillClub )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L341) **if_statement** `if ( pKillCdmRankInfo )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L343) **update_expression** `pKillCdmRankInfo->wKillNum++`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L348) **assignment_expression** `sCdmRankInfo.dwClubID = dwKillClub`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L349) **update_expression** `sCdmRankInfo.wKillNum++`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L351) **call_expression** `GLGaeaServer::GetInstance()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L351) **call_expression** `GLGaeaServer::GetInstance().GetClubMan()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L351) **call_expression** `GLGaeaServer::GetInstance().GetClubMan().GetClub( dwKillClub )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L351) **init_declarator** `* pClub = GLGaeaServer::GetInstance().GetClubMan().GetClub( dwKillClub )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L352) **if_statement** `if ( pClub )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L354) **binary_expression** `CLUB_NAME+1`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L354) **call_expression** `StringCchCopy ( sCdmRankInfo.szClubName, CLUB_NAME+1, pClub->m_szName )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L355) **assignment_expression** `sCdmRankInfo.szClubName[CLUB_NAME] = "<string>"`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L358) **assignment_expression** `m_mapCdmScore[sCdmRankInfo.dwClubID] = sCdmRankInfo`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L361) **call_expression** `GetCDMRankInof( dwDeathClub )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L361) **init_declarator** `* pDeathCdmRankInfo = GetCDMRankInof( dwDeathClub )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L362) **if_statement** `if ( pDeathCdmRankInfo )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L364) **update_expression** `pDeathCdmRankInfo->wDeathNum++`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L369) **assignment_expression** `sCdmRankInfo.dwClubID = dwDeathClub`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L370) **update_expression** `sCdmRankInfo.wDeathNum++`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L372) **call_expression** `GLGaeaServer::GetInstance()`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L372) **call_expression** `GLGaeaServer::GetInstance().GetClubMan()`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L372) **call_expression** `GLGaeaServer::GetInstance().GetClubMan().GetClub( dwDeathClub )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L372) **init_declarator** `* pClub = GLGaeaServer::GetInstance().GetClubMan().GetClub( dwDeathClub )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L373) **if_statement** `if ( pClub )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L375) **binary_expression** `CLUB_NAME+1`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L375) **call_expression** `StringCchCopy ( sCdmRankInfo.szClubName, CLUB_NAME+1, pClub->m_szName )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L376) **assignment_expression** `sCdmRankInfo.szClubName[CLUB_NAME] = "<string>"`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L379) **assignment_expression** `m_mapCdmScore[sCdmRankInfo.dwClubID] = sCdmRankInfo`


### GLClubDeathMatchMan::Load — [L383–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L383-L402)

`bool GLClubDeathMatchMan::Load ( std::vector<std::string> &vecFiles )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L385) **call_expression** `vecFiles.size()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L385) **init_declarator** `i = 0`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L385) **init_declarator** `j = vecFiles.size()`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L386) **binary_expression** `i < j`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L386) **for_statement** `for( ; i < j; ++i )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L386) **update_expression** `++i`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L389) **call_expression** `sClubDM.Load( vecFiles[i] )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L389) **init_declarator** `bOK = sClubDM.Load( vecFiles[i] )`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L390) **if_statement** `if( !bOK )`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L390) **unary_expression** `!bOK`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L392) **call_expression** `CDebugSet::ToLogFile ( "<string>", vecFiles[i].c_str() )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L392) **call_expression** `vecFiles[i].c_str()`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L393) **continue_statement** `continue;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L396) **call_expression** `m_vecClubDM.push_back ( sClubDM )`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L399) **call_expression** `m_vecClubDM.begin()`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L399) **call_expression** `m_vecClubDM.end()`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L399) **call_expression** `std::sort( m_vecClubDM.begin(), m_vecClubDM.end() )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L401) **return_statement** `return true;`


### GLClubDeathMatchMan::Find — [L404–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L404-L418)

`GLClubDeathMatch* GLClubDeathMatchMan::Find ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L407) **assignment_expression** `cObj.m_dwID = dwID`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L409) **call_expression** `m_vecClubDM.begin()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L409) **call_expression** `m_vecClubDM.end()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L409) **call_expression** `std::lower_bound ( m_vecClubDM.begin(), m_vecClubDM.end(), cObj )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L409) **init_declarator** `pos = std::lower_bound ( m_vecClubDM.begin(), m_vecClubDM.end(), cObj )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L410) **binary_expression** `pos==m_vecClubDM.end()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L410) **call_expression** `m_vecClubDM.end()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L410) **if_statement** `if ( pos==m_vecClubDM.end() )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L412) **return_statement** `return NULL;`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L416) **return_statement** `return &(*pos);`


### GLClubDeathMatchMan::IsBattle — [L420–430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L420-L430)

`bool GLClubDeathMatchMan::IsBattle ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L422) **binary_expression** `i<m_vecClubDM.size()`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L422) **call_expression** `m_vecClubDM.size()`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L422) **for_statement** `for ( CDM_VEC::size_type i=0; i<m_vecClubDM.size(); ++i )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L422) **init_declarator** `i=0`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L422) **update_expression** `++i`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L424) **init_declarator** `&sClubDM = m_vecClubDM[i]`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L426) **call_expression** `sClubDM.IsBattle()`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L426) **if_statement** `if ( sClubDM.IsBattle() )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L426) **return_statement** `return true;`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L429) **return_statement** `return false;`


### GLClubDeathMatchAgentMan::GetInstance — [L432–436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L432-L436)

`GLClubDeathMatchAgentMan& GLClubDeathMatchAgentMan::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L435) **return_statement** `return cInstance;`


### GLClubDeathMatchAgentMan::SetMapState — [L438–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L438-L461)

`bool GLClubDeathMatchAgentMan::SetMapState ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L440) **binary_expression** `i<m_vecClubDM.size()`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L440) **call_expression** `m_vecClubDM.size()`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L440) **for_statement** `for ( CDM_VEC::size_type i=0; i<m_vecClubDM.size(); ++i )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L440) **init_declarator** `i=0`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L440) **update_expression** `++i`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L442) **init_declarator** `&sCDM= m_vecClubDM[i]`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L444) **init_declarator** `nidHallMAP ( sCDM.m_dwClubHallMap )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L445) **call_expression** `GLAgentServer::GetInstance()`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L445) **call_expression** `GLAgentServer::GetInstance().GetByMapID ( nidHallMAP )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L445) **init_declarator** `*pLandMan = GLAgentServer::GetInstance().GetByMapID ( nidHallMAP )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L446) **if_statement** `if ( pLandMan )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L448) **assignment_expression** `pLandMan->m_dwClubMapID = sCDM.m_dwID`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L451) **init_declarator** `nidMAP ( sCDM.m_dwClubMap )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L452) **assignment_expression** `pLandMan = GLAgentServer::GetInstance().GetByMapID ( nidMAP )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L452) **call_expression** `GLAgentServer::GetInstance()`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L452) **call_expression** `GLAgentServer::GetInstance().GetByMapID ( nidMAP )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L453) **if_statement** `if ( pLandMan )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L455) **assignment_expression** `pLandMan->m_dwClubMapID = sCDM.m_dwID`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L456) **assignment_expression** `pLandMan->m_bClubDeathMatchMap = true`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L460) **return_statement** `return true;`


### GLClubDeathMatchAgentMan::FrameMove — [L463–527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L463-L527)

`bool GLClubDeathMatchAgentMan::FrameMove ( float fElapsedAppTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L465) **if_statement** `if ( GLCONST_CHAR::bPKLESS )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L465) **return_statement** `return false;`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L467) **binary_expression** `i<m_vecClubDM.size()`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L467) **call_expression** `m_vecClubDM.size()`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L467) **for_statement** `for ( CDM_VEC::size_type i=0; i<m_vecClubDM.size(); ++i )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L467) **init_declarator** `i=0`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L467) **update_expression** `++i`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L469) **init_declarator** `&sClubDM = m_vecClubDM[i]`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L471) **call_expression** `CTime::GetCurrentTime()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L471) **init_declarator** `cCurTime = CTime::GetCurrentTime()`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L472) **call_expression** `cCurTime.GetDayOfWeek ()`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L472) **init_declarator** `nDayOfWeek = cCurTime.GetDayOfWeek ()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L473) **call_expression** `cCurTime.GetDay ()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L473) **init_declarator** `nDay = cCurTime.GetDay ()`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L474) **call_expression** `cCurTime.GetHour()`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L474) **init_declarator** `nHour = cCurTime.GetHour()`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L475) **call_expression** `cCurTime.GetMinute ()`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L475) **init_declarator** `nMinute = cCurTime.GetMinute ()`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L477) **call_expression** `sClubDM.IsBattleWeekDay(nDayOfWeek,nDay)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L477) **init_declarator** `dwORDER = sClubDM.IsBattleWeekDay(nDayOfWeek,nDay)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L478) **binary_expression** `dwORDER!=UINT_MAX`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L478) **if_statement** `if ( dwORDER!=UINT_MAX )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L480) **call_expression** `sClubDM.IsBattleHour ( dwORDER, nHour )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L480) **if_statement** `if ( sClubDM.IsBattleHour ( dwORDER, nHour ) )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L482) **call_expression** `sClubDM.DoBattleStart ( dwORDER, nDay )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L483) **assignment_expression** `m_fRemainTimer = (float)sClubDM.m_dwBattleTime`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L483) **cast_expression** `(float)sClubDM.m_dwBattleTime`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L484) **assignment_expression** `m_fTimer = 0.0f`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L488) **call_expression** `sClubDM.UpdateNotifyBattle ( dwORDER, nHour, nMinute )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L492) **call_expression** `sClubDM.IsBattle()`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L492) **if_statement** `if ( sClubDM.IsBattle() )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L494) **assignment_expression** `sClubDM.m_fBattleTimer += fElapsedAppTime`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L495) **binary_expression** `sClubDM.m_fBattleTimer > float(sClubDM.m_dwBattleTime)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L495) **call_expression** `float(sClubDM.m_dwBattleTime)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L495) **if_statement** `if ( sClubDM.m_fBattleTimer > float(sClubDM.m_dwBattleTime) )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L497) **call_expression** `sClubDM.DoBattleEnd()`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L502) **call_expression** `m_vecClubDM.empty()`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L502) **if_statement** `if ( !m_vecClubDM.empty() )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L502) **unary_expression** `!m_vecClubDM.empty()`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L504) **call_expression** `m_vecClubDM[0].IsBattle()`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L504) **if_statement** `if ( m_vecClubDM[0].IsBattle() )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L508) **binary_expression** `m_fRemainTimer == m_vecClubDM[0].m_dwBattleTime`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L508) **if_statement** `if ( m_fRemainTimer == m_vecClubDM[0].m_dwBattleTime )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L510) **assignment_expression** `NetMsgBrd.dwTime = (DWORD)m_fRemainTimer`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L510) **cast_expression** `(DWORD)m_fRemainTimer`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L511) **call_expression** `GLAgentServer::GetInstance()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L511) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L514) **assignment_expression** `m_fTimer += fElapsedAppTime`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L515) **assignment_expression** `m_fRemainTimer -= fElapsedAppTime`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L517) **binary_expression** `m_fTimer > 600.0f`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L517) **if_statement** `if ( m_fTimer > 600.0f )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L519) **assignment_expression** `NetMsgBrd.dwTime = (DWORD)m_fRemainTimer`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L519) **cast_expression** `(DWORD)m_fRemainTimer`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L520) **call_expression** `GLAgentServer::GetInstance()`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L520) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCLIENT ( &NetMsgBrd )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L521) **assignment_expression** `m_fTimer = 0.0f`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L526) **return_statement** `return true;`


### GLClubDeathMatchFieldMan::GetInstance — [L529–533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L529-L533)

`GLClubDeathMatchFieldMan& GLClubDeathMatchFieldMan::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L532) **return_statement** `return cInstance;`


### GLClubDeathMatchFieldMan::SetMapState — [L535–565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L535-L565)

`bool GLClubDeathMatchFieldMan::SetMapState ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L537) **binary_expression** `i<m_vecClubDM.size()`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L537) **call_expression** `m_vecClubDM.size()`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L537) **for_statement** `for ( CDM_VEC::size_type i=0; i<m_vecClubDM.size(); ++i )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L537) **init_declarator** `i=0`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L537) **update_expression** `++i`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L539) **init_declarator** `&sCDM = m_vecClubDM[i]`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L541) **init_declarator** `nidHallMAP ( sCDM.m_dwClubHallMap )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L542) **call_expression** `GLGaeaServer::GetInstance()`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L542) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( nidHallMAP )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L542) **init_declarator** `*pLandMan = GLGaeaServer::GetInstance().GetByMapID ( nidHallMAP )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L543) **if_statement** `if ( pLandMan )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L545) **assignment_expression** `pLandMan->m_dwClubMapID = sCDM.m_dwID`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L546) **assignment_expression** `pLandMan->m_bClubDeathMatchMapHall = true`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L549) **init_declarator** `nidMAP ( sCDM.m_dwClubMap )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L550) **call_expression** `GLGaeaServer::GetInstance()`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L550) **call_expression** `GLGaeaServer::GetInstance().FindMapNode ( nidMAP )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L550) **init_declarator** `*pMAPNODE = GLGaeaServer::GetInstance().FindMapNode ( nidMAP )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L551) **if_statement** `if ( pMAPNODE )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L553) **assignment_expression** `pMAPNODE->bCDMZone = TRUE`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L556) **assignment_expression** `pLandMan = GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L556) **call_expression** `GLGaeaServer::GetInstance()`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L556) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( nidMAP )`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L557) **if_statement** `if ( pLandMan )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L559) **assignment_expression** `pLandMan->m_dwClubMapID = sCDM.m_dwID`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L560) **assignment_expression** `pLandMan->m_bClubDeathMatchMap = true`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L564) **return_statement** `return true;`


### GLClubDeathMatchFieldMan::ReadyBattle — [L566–574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L566-L574)

`bool GLClubDeathMatchFieldMan::ReadyBattle( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L568) **call_expression** `Find ( dwID )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L568) **init_declarator** `*pCDM = Find ( dwID )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L569) **if_statement** `if ( !pCDM )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L569) **return_statement** `return false;`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L569) **unary_expression** `!pCDM`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L571) **call_expression** `pCDM->SetBattle( GLClubDeathMatch::BATTLE_READY )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L573) **return_statement** `return true;`


### GLClubDeathMatchFieldMan::BeginBattle — [L576–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L576-L584)

`bool GLClubDeathMatchFieldMan::BeginBattle ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L578) **call_expression** `Find ( dwID )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L578) **init_declarator** `*pCDM = Find ( dwID )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L579) **if_statement** `if ( !pCDM )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L579) **return_statement** `return false;`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L579) **unary_expression** `!pCDM`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L581) **call_expression** `pCDM->SetBattle( GLClubDeathMatch::BATTLE_START )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L583) **return_statement** `return true;`


### GLClubDeathMatchFieldMan::EndBattle — [L586–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L586-L601)

`bool GLClubDeathMatchFieldMan::EndBattle ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L588) **call_expression** `Find ( dwID )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L588) **init_declarator** `*pCDM = Find ( dwID )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L589) **if_statement** `if ( !pCDM )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L589) **return_statement** `return false;`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L589) **unary_expression** `!pCDM`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L591) **call_expression** `pCDM->SetBattle( GLClubDeathMatch::BATTLE_END_AWARD )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L592) **assignment_expression** `pCDM->m_fCHECK_TIME = 10.0f`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L594) **call_expression** `UpdateCDMRanking( dwID )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L595) **call_expression** `CDMAwardItem( dwID )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L597) **call_expression** `pCDM->m_vecCdmAwardChar.clear()`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L598) **call_expression** `pCDM->m_mapCdmScore.clear()`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L600) **return_statement** `return true;`


### GLClubDeathMatchFieldMan::GetName — [L603–609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L603-L609)

`const std::string GLClubDeathMatchFieldMan::GetName ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L605) **call_expression** `Find ( dwID )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L605) **init_declarator** `*pCDM = Find ( dwID )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L606) **if_statement** `if ( !pCDM )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L606) **return_statement** `return "<string>";`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L606) **unary_expression** `!pCDM`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L608) **return_statement** `return pCDM->m_strName;`


### GLClubDeathMatchFieldMan::GetWinClubID — [L611–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L611-L621)

`DWORD GLClubDeathMatchFieldMan::GetWinClubID ( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L613) **binary_expression** `i<m_vecClubDM.size()`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L613) **call_expression** `m_vecClubDM.size()`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L613) **for_statement** `for ( CDM_VEC::size_type i=0; i<m_vecClubDM.size(); ++i )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L613) **init_declarator** `i=0`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L613) **update_expression** `++i`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L615) **init_declarator** `&sClubDM = m_vecClubDM[i]`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L617) **binary_expression** `sClubDM.m_dwWinClub == dwClubID`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L617) **if_statement** `if ( sClubDM.m_dwWinClub == dwClubID )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L617) **return_statement** `return sClubDM.m_dwID;`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L620) **return_statement** `return UINT_MAX;`


### GLClubDeathMatchFieldMan::FrameMove — [L623–653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L623-L653)

`bool GLClubDeathMatchFieldMan::FrameMove ( float fElaps )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L625) **binary_expression** `i<m_vecClubDM.size()`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L625) **call_expression** `m_vecClubDM.size()`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L625) **for_statement** `for ( CDM_VEC::size_type i=0; i<m_vecClubDM.size(); ++i )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L625) **init_declarator** `i=0`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L625) **update_expression** `++i`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L627) **init_declarator** `&sClubDM = m_vecClubDM[i]`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L629) **call_expression** `sClubDM.IsBattle()`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L629) **if_statement** `if( sClubDM.IsBattle() )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L631) **assignment_expression** `sClubDM.m_fRankingUpdate += fElaps`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L633) **binary_expression** `sClubDM.m_fRankingUpdate > 30.0f`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L633) **if_statement** `if ( sClubDM.m_fRankingUpdate > 30.0f )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L635) **call_expression** `UpdateCDMRanking( sClubDM.m_dwID )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L636) **assignment_expression** `sClubDM.m_fRankingUpdate = 0.0f`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L640) **call_expression** `sClubDM.IsBattleEndAward()`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L640) **if_statement** `if ( sClubDM.IsBattleEndAward() )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L642) **call_expression** `sClubDM.CheckAwardClub( fElaps )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L645) **call_expression** `sClubDM.IsBattleEnd()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L645) **if_statement** `if ( sClubDM.IsBattleEnd() )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L647) **if_statement** `if ( sClubDM.m_bBattleEndCheck )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L648) **call_expression** `sClubDM.CheckExtraClub( fElaps )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L652) **return_statement** `return true;`


### GLClubDeathMatchFieldMan::UpdateCDMRanking — [L655–738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L655-L738)

`void GLClubDeathMatchFieldMan::UpdateCDMRanking( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L657) **call_expression** `Find ( dwID )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L657) **init_declarator** `*pCDM = Find ( dwID )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L658) **if_statement** `if ( !pCDM )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L658) **return_statement** `return;`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L658) **unary_expression** `!pCDM`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L660) **init_declarator** `&sClubDM = *pCDM`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L663) **call_expression** `m_vecCdmRankNew.reserve( sClubDM.m_mapCdmScore.size() )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L663) **call_expression** `sClubDM.m_mapCdmScore.size()`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L665) **call_expression** `sClubDM.m_mapCdmScore.begin()`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L665) **init_declarator** `pos = sClubDM.m_mapCdmScore.begin()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L666) **call_expression** `sClubDM.m_mapCdmScore.end()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L666) **init_declarator** `end = sClubDM.m_mapCdmScore.end()`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L668) **binary_expression** `pos != end`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L668) **for_statement** `for ( ; pos != end; pos++ )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L668) **update_expression** `pos++`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L670) **init_declarator** `& sRankInfo = pos->second`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L671) **call_expression** `m_vecCdmRankNew.push_back( sRankInfo )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L674) **call_expression** `m_vecCdmRankNew.begin()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L674) **call_expression** `m_vecCdmRankNew.end()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L674) **call_expression** `std::sort( m_vecCdmRankNew.begin(), m_vecCdmRankNew.end() )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L676) **call_expression** `m_vecCdmRankNew.size()`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L676) **init_declarator** `nSize = m_vecCdmRankNew.size()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L678) **binary_expression** `i < nSize`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L678) **for_statement** `for ( int i = 0; i < nSize; ++i )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L678) **init_declarator** `i = 0`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L678) **update_expression** `++i`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L680) **assignment_expression** `m_vecCdmRankNew[i].wClubRanking = i+1`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L680) **binary_expression** `i+1`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L681) **assignment_expression** `m_vecCdmRankNew[i].nIndex = i`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L686) **binary_expression** `i > 0`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L686) **binary_expression** `nSize-1`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L686) **for_statement** `for ( int i = nSize-1; i > 0; --i )`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L686) **init_declarator** `i = nSize-1`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L686) **update_expression** `--i`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L688) **binary_expression** `i-1`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L688) **binary_expression** `m_vecCdmRankNew[i] == m_vecCdmRankNew[i-1]`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L688) **if_statement** `if ( m_vecCdmRankNew[i] == m_vecCdmRankNew[i-1] )`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L690) **assignment_expression** `m_vecCdmRankNew[i-1].wClubRanking = m_vecCdmRankNew[i].wClubRanking`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L690) **binary_expression** `i-1`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L697) **binary_expression** `i < m_vecCdmRankNew.size()`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L697) **call_expression** `m_vecCdmRankNew.size()`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L697) **for_statement** `for ( int i = 0; i < m_vecCdmRankNew.size(); ++i )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L697) **init_declarator** `i = 0`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L697) **update_expression** `++i`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L699) **call_expression** `sClubDM.m_mapCdmScore.find( m_vecCdmRankNew[i].dwClubID )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L699) **init_declarator** `iter = sClubDM.m_mapCdmScore.find( m_vecCdmRankNew[i].dwClubID )`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L700) **binary_expression** `iter == sClubDM.m_mapCdmScore.end()`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L700) **call_expression** `sClubDM.m_mapCdmScore.end()`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L700) **continue_statement** `continue;`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L700) **if_statement** `if ( iter == sClubDM.m_mapCdmScore.end() )`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L702) **init_declarator** `& sRankInfo = iter->second`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L707) **assignment_expression** `sRankInfo.wClubRanking = m_vecCdmRankNew[i].wClubRanking`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L708) **assignment_expression** `sRankInfo.nIndex = m_vecCdmRankNew[i].nIndex`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L710) **binary_expression** `m_vecCdmRankNew[i].nIndex < RANKING_NUM`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L710) **if_statement** `if ( m_vecCdmRankNew[i].nIndex < RANKING_NUM )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L712) **init_declarator** `sCdmRank = sRankInfo`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L713) **call_expression** `NetMsg.ADDCLUB( sCdmRank )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L718) **binary_expression** `NetMsg.wRankNum > 0`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L718) **if_statement** `if ( NetMsg.wRankNum > 0 )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L719) **call_expression** `GLGaeaServer::GetInstance()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L719) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT_ONMAP( sClubDM.m_dwClubMap, &NetMsg )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L724) **assignment_expression** `pos = sClubDM.m_mapCdmScore.begin()`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L724) **call_expression** `sClubDM.m_mapCdmScore.begin()`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L725) **assignment_expression** `end = sClubDM.m_mapCdmScore.end()`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L725) **call_expression** `sClubDM.m_mapCdmScore.end()`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L727) **binary_expression** `pos != end`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L727) **for_statement** `for ( ; pos != end; pos++ )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L727) **update_expression** `pos++`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L729) **init_declarator** `& sRankInfo = pos->second`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L730) **assignment_expression** `NetMsgMy.sMyCdmRank.wClubRanking = sRankInfo.wClubRanking`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L731) **assignment_expression** `NetMsgMy.sMyCdmRank.wKillNum = sRankInfo.wKillNum`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L732) **assignment_expression** `NetMsgMy.sMyCdmRank.wDeathNum = sRankInfo.wDeathNum`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L733) **binary_expression** `CLUB_NAME+1`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L733) **call_expression** `StringCchCopy( NetMsgMy.sMyCdmRank.szClubName, CLUB_NAME+1, sRankInfo.szClubName )`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L735) **call_expression** `GLGaeaServer::GetInstance()`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L735) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLUBCLIENT_ONMAP( sClubDM.m_dwClubMap, sRankInfo.dwClubID, &NetMsgMy )`


### GLClubDeathMatchFieldMan::CDMAwardItem — [L740–814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L740-L814)

`void GLClubDeathMatchFieldMan::CDMAwardItem( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L742) **call_expression** `Find ( dwID )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L742) **init_declarator** `*pCDM = Find ( dwID )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L743) **if_statement** `if ( !pCDM )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L743) **return_statement** `return;`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L743) **unary_expression** `!pCDM`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L745) **call_expression** `pCDM->IsBattleEndAward()`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L745) **if_statement** `if ( !pCDM->IsBattleEndAward() )`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L745) **return_statement** `return;`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L745) **unary_expression** `!pCDM->IsBattleEndAward()`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L747) **call_expression** `GLGaeaServer::GetInstance()`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L747) **call_expression** `GLGaeaServer::GetInstance().GetByMapID ( pCDM->m_dwClubMap )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L747) **init_declarator** `*pLandMan = GLGaeaServer::GetInstance().GetByMapID ( pCDM->m_dwClubMap )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L748) **if_statement** `if ( !pLandMan )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L748) **return_statement** `return;`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L748) **unary_expression** `!pLandMan`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L751) **call_expression** `GLGaeaServer::GetInstance()`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L751) **call_expression** `GLGaeaServer::GetInstance().GetClubMan()`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L751) **init_declarator** `& cClubMan = GLGaeaServer::GetInstance().GetClubMan()`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L753) **init_declarator** `* pCharNode = pLandMan->m_GlobPCList.m_pHead`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L754) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L754) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L756) **call_expression** `GLGaeaServer::GetInstance()`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L756) **call_expression** `GLGaeaServer::GetInstance().GetChar( pCharNode->Data->m_dwGaeaID )`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L756) **init_declarator** `pChar = GLGaeaServer::GetInstance().GetChar( pCharNode->Data->m_dwGaeaID )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L757) **continue_statement** `continue;`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L757) **if_statement** `if ( !pChar )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L757) **unary_expression** `!pChar`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L759) **call_expression** `cClubMan.GetClub( pChar->m_dwGuild )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L759) **init_declarator** `* pClub = cClubMan.GetClub( pChar->m_dwGuild )`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L760) **continue_statement** `continue;`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L760) **if_statement** `if ( !pClub )`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L760) **unary_expression** `!pClub`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L762) **call_expression** `pCDM->m_mapCdmScore.find( pClub->m_dwID )`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L762) **init_declarator** `iter = pCDM->m_mapCdmScore.find( pClub->m_dwID )`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L763) **binary_expression** `iter != pCDM->m_mapCdmScore.end()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L763) **call_expression** `pCDM->m_mapCdmScore.end()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L763) **if_statement** `if ( iter != pCDM->m_mapCdmScore.end() )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L765) **init_declarator** `& sCdmRankInfo = iter->second`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L767) **call_expression** `pCDM->m_vecCdmAwardChar.find( pChar->m_dwCharID )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L767) **init_declarator** `iter = pCDM->m_vecCdmAwardChar.find( pChar->m_dwCharID )`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L768) **binary_expression** `iter != pCDM->m_vecCdmAwardChar.end()`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L768) **call_expression** `pCDM->m_vecCdmAwardChar.end()`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L768) **continue_statement** `continue;`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L768) **if_statement** `if ( iter != pCDM->m_vecCdmAwardChar.end() )`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L771) **assignment_expression** `nAwardIndex = sCdmRankInfo.wClubRanking - 1`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L771) **binary_expression** `sCdmRankInfo.wClubRanking - 1`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L771) **binary_expression** `sCdmRankInfo.wClubRanking < 4`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L771) **if_statement** `if ( sCdmRankInfo.wClubRanking < 4 )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L772) **assignment_expression** `nAwardIndex = 3`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L772) **binary_expression** `sCdmRankInfo.wClubRanking <= pCDM->m_sCdmAwardItem.dwAwardLimit`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L772) **if_statement** `if ( sCdmRankInfo.wClubRanking <= pCDM->m_sCdmAwardItem.dwAwardLimit )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L773) **continue_statement** `continue;`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L775) **init_declarator** `sNativeID = pCDM->m_sCdmAwardItem.nAwardItem[nAwardIndex]`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L777) **call_expression** `GLItemMan::GetInstance()`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L777) **call_expression** `GLItemMan::GetInstance().GetItem( sNativeID )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L777) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( sNativeID )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L778) **continue_statement** `continue;`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L778) **if_statement** `if ( !pItem )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L778) **unary_expression** `!pItem`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L781) **assignment_expression** `sITEM_NEW.sNativeID = sNativeID`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L782) **assignment_expression** `sITEM_NEW.tBORNTIME = CTime::GetCurrentTime().GetTime()`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L782) **call_expression** `CTime::GetCurrentTime()`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L782) **call_expression** `CTime::GetCurrentTime().GetTime()`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L783) **assignment_expression** `sITEM_NEW.cGenType = EMGEN_SYSTEM`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L784) **assignment_expression** `sITEM_NEW.cChnID = (BYTE)GLGaeaServer::GetInstance().GetServerChannel()`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L784) **call_expression** `GLGaeaServer::GetInstance()`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L784) **call_expression** `GLGaeaServer::GetInstance().GetServerChannel()`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L784) **cast_expression** `(BYTE)GLGaeaServer::GetInstance().GetServerChannel()`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L785) **assignment_expression** `sITEM_NEW.cFieldID = (BYTE)GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L785) **call_expression** `GLGaeaServer::GetInstance()`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L785) **call_expression** `GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L785) **cast_expression** `(BYTE)GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L786) **assignment_expression** `sITEM_NEW.lnGenNum = GLITEMLMT::GetInstance().RegItemGen ( sITEM_NEW.sNativeID, (EMITEMGEN)sITEM_NEW.cGenType )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L786) **call_expression** `GLITEMLMT::GetInstance()`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L786) **call_expression** `GLITEMLMT::GetInstance().RegItemGen ( sITEM_NEW.sNativeID, (EMITEMGEN)sITEM_NEW.cGenType )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L786) **cast_expression** `(EMITEMGEN)sITEM_NEW.cGenType`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L789) **call_expression** `GLItemMan::GetInstance()`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L789) **call_expression** `GLItemMan::GetInstance().GetItem( sITEM_NEW.sNativeID )`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L789) **init_declarator** `* pitem_data_check = GLItemMan::GetInstance().GetItem( sITEM_NEW.sNativeID )`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L790) **binary_expression** `pitem_data_check && pitem_data_check->sBasicOp.bItemColor`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L790) **if_statement** `if ( pitem_data_check && pitem_data_check->sBasicOp.bItemColor )`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L792) **assignment_expression** `sITEM_NEW.wColor1 = pitem_data_check->sBasicOp.wItemColor1`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L793) **assignment_expression** `sITEM_NEW.wColor2 = pitem_data_check->sBasicOp.wItemColor2`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L797) **assignment_expression** `cDropItem.sItemCustom = sITEM_NEW`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L798) **call_expression** `pChar->IsInsertToInvenEx ( &cDropItem )`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L798) **if_statement** `if ( pChar->IsInsertToInvenEx ( &cDropItem ) )`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L800) **call_expression** `pChar->InsertToInvenEx ( &cDropItem )`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L802) **call_expression** `GLITEMLMT::GetInstance()`
- [L802–803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L802-L803) **call_expression** `GLITEMLMT::GetInstance().ReqItemRoute ( sITEM_NEW, ID_CLUB, pChar->m_dwGuild, ID_CHAR, pChar->m_dwCharID, EMITEM_ROUTE_SYSTEM, sITEM_NEW.wTurnNum )`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L807) **call_expression** `pLandMan->DropItem ( pChar->m_vPos, &(cDropItem.sItemCustom), EMGROUP_ONE, pChar->m_dwGaeaID )`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L810) **call_expression** `pCDM->m_vecCdmAwardChar.insert( pChar->m_dwCharID )`


## Call-name cross-reference candidates
- [`ADDCLUB`](../../../symbols/cc.md#sym-cc7704a1d3a8a8bd5a986029dcf7d690b8835a0a): [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L713)
- [`CDMAwardItem`](../../../symbols/2b.md#sym-2b32cf497dd9578e13980a7d0efd263d346c2dd5): [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L595)
- [`CheckAwardClub`](../../../symbols/28.md#sym-287b0233cee35c6daece694a84e7e851776cffb8): [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L642)
- [`CheckExtraClub`](../../../symbols/de.md#sym-dee52f1fea9fea9f5d83a5836fc70663ad8d621b): [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L648)
- [`DoBattleEnd`](../../../symbols/8c.md#sym-8c123ac5bc73600a89d4b4e15de3eaf38362d5b9): [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L497)
- [`DoBattleStart`](../../../symbols/8c.md#sym-8c00d9e5a1cfe2c61d1a9ca6fd4076238df75a5c): [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L482)
- [`DoGateOutPCAll`](../../../symbols/c8.md#sym-c858bcc6f1fa7c21c9e8abddb4df6cf34280b72d): [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L281)
- [`DropItem`](../../../symbols/06.md#sym-064fba9964dc509761edc40dfa22125dd30f94cc): [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L807)
- [`Find`](../../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61): [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L568), [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L578), [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L588), [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L605), [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L657), [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L742)
- [`FindMapNode`](../../../symbols/c0.md#sym-c013b35a924cb9807bd29303a0d962316bd7c2dd): [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L550)
- [`GetByMapID`](../../../symbols/6f.md#sym-6fef9044d68a565a941fd953df2ead0cd6e1ae2d): [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L278), [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L445), [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L452), [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L542), [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L556), [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L747)
- [`GetCDMRankInof`](../../../symbols/5e.md#sym-5e878be13fd7aef8c3926c73ef8098663c5b5f70): [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L340), [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L361)
- [`GetChar`](../../../symbols/ff.md#sym-ff1e53c965210183a3567ac7d7f481777fb5b5bf): [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L756)
- [`GetClub`](../../../symbols/52.md#sym-5242643aa7853239814626a9c04fa26d8f0bd1a4): [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L252), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L351), [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L372), [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L759)
- [`GetClubMan`](../../../symbols/af.md#sym-af084677beec3ace05d7feb08abefeb719fb44d8): [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L252), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L351), [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L372), [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L751)
- [`GetCurrentTime`](../../../symbols/16.md#sym-16b39430f26563609bf8c1638441c269b636340d): [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L471), [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L782)
- [`GetDay`](../../../symbols/5d.md#sym-5d31621c5fbd4db9066caabd502e7f486ee3e5b1): [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L473)
- [`GetDayOfWeek`](../../../symbols/db.md#sym-dbe52d4a4b4d699f710036176e2b6a9bb7f59bb3): [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L472)
- [`GetFieldSvrID`](../../../symbols/4a.md#sym-4afc50fb569b97d8c3ebaff2d3419bb57080edd1): [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L785)
- [`GetHour`](../../../symbols/3b.md#sym-3b156f58cad62688611629fcdf71abc53cfef5f1): [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L474)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L185), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L197), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L211), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L215), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L233), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L238), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L252), [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L259), [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L264), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L278), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L351), [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L372), [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L445), [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L452), [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L511), [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L520), [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L542), [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L550), [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L556), [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L719), [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L735), [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L747), [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L751), [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L756), [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L777), [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L784), [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L785), [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L786), [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L789), [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L802)
- [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L777), [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L789)
- [`GetKeySize`](../../../symbols/6a.md#sym-6ad883ff56d37d145372db310cfa252bb9b7fbc9): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L104)
- [`GetMinute`](../../../symbols/fb.md#sym-fbac074c454a28eb5bc3652325337229670aceab): [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L475)
- [`GetServerChannel`](../../../symbols/39.md#sym-3938f69e211afa9ffef5e79990a8a43a4be6fc32): [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L784)
- [`GetServerPath`](../../../symbols/f4.md#sym-f451903aa402952f0e6a4be6b23422fe6a91fcb5): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L74)
- [`GetTime`](../../../symbols/95.md#sym-95a4b66ee9ef2bdb4ce87d311f9c7b7401d4056f): [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L782)
- [`InsertToInvenEx`](../../../symbols/b1.md#sym-b1e23738b237d8b323707f55c577240b01cb45ec): [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.cpp#L800)
