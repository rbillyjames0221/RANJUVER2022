# RanSource/Lib_Client/G-Logic/GLClubMan.cpp — part 1

[Back to file index](GLClubMan.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L2) `./GLClubMan.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLClubMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L3) `./GLGaeaServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L4) `../DbActionLogic.h` — relative-exact: [RanSource/Lib_Client/DbActionLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L5) `./GLAgentServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServer.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L6) `../Lib_ClientUI/Interface/GameTextControl.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/GameTextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GameTextControl.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L7) `../Lib_Network/s_CCfg.h` — basename-candidate: [RanSource/Lib_Network/s_CCfg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CCfg.h)


## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L10-L11) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L9) `#ifdef _DEBUG`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L10) `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L11) `#endif`


## Function list
- [L13–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L13-L27) `GLCLUBMEMBER& GLCLUBMEMBER::operator = ( const GLCLUBMEMBER& value )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L29–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L29-L68) `GLCLUBINFO& GLCLUBINFO::operator = ( const GLCLUBINFO& value )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L70–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L70-L92) `GLCLUBBATTLE& GLCLUBBATTLE::operator = ( const GLCLUBBATTLE& value )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L94–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L94-L106) `GLCLUBBATTLE& GLCLUBBATTLE::operator = ( const GLCLUBBATTLE_LOBY& value )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L108–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L108-L120) `GLCLUBBATTLE_LOBY& GLCLUBBATTLE_LOBY::operator = ( const GLCLUBBATTLE_LOBY& value )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L122–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L122-L134) `GLCLUBBATTLE_LOBY& GLCLUBBATTLE_LOBY::operator = ( const GLCLUBBATTLE& value )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L136–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L136-L178) `GLCLUB::GLCLUB () : m_dwID(0) , m_dwMasterID(0) , m_dwRank(0) , m_dwCDCertifior(0) , m_dwMarkVER(0) , m_dwconftCLUB(CLUB_NULL) , m_fconftTIMER(0) , m_fTIMER_MONEY(0) , m_fTIMER_POS(0) , m_fTIMER_BATTLE(0) , m_bVALID_STORAGE(FALSE) , m_lnIncomeMoney(0) , m_lnStorageMoney(0) , m_dwAlliance(CLUB_NULL) , m_dwReqClubID(CLUB_NULL) , m_dwBattleArmisticeReq(0) , m_dwBattleWin(0) , m_dwBattleLose(0) , m_dwBattleDraw(0) , m_dwAllianceBattleWin(0) , m_dwAllianceBattleLose(0) , m_dwAllianceBattleDraw(0)` → [`GLCLUB`](../../../symbols/fa.md#sym-fad6bf2c627e4b8fabc0d4bcd3b1eed5e81c2e83)
- [L180–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L180-L182) `GLCLUB::~GLCLUB ()` → [`~GLCLUB`](../../../symbols/46.md#sym-467825289a2c23459db69fd99dced83bf03d77ec)
- [L184–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L184-L249) `GLCLUB& GLCLUB::operator = ( const GLCLUB& value )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L251–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L251-L285) `void GLCLUB::SetInfo ( GLCLUBINFO& value )` → [`SetInfo`](../../../symbols/f7.md#sym-f71af485c01d0a85dcc1bb2221e98f7f921e6ea0)
- [L287–302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L287-L302) `BOOL GLCLUB::SETSTORAGE_BYBUF ( CByteStream &ByteStream )` → [`SETSTORAGE_BYBUF`](../../../symbols/b6.md#sym-b6fff0ac1b1fbe91642e9c407bedb9aae4825d51)
- [L304–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L304-L312) `BOOL GLCLUB::GETSTORAGE_BYBUF ( CByteStream &ByteStream ) const` → [`GETSTORAGE_BYBUF`](../../../symbols/a5.md#sym-a5ad8503f8d9b01110fc9c2cca4dc18cd6154e42)
- [L314–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L314-L318) `bool GLCLUB::DoDissolution ( __time64_t tDISSOLUTION )` → [`DoDissolution`](../../../symbols/e9.md#sym-e90eb3ce63cb92666cd43b195740069ddb8a1ecd)
- [L320–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L320-L325) `bool GLCLUB::DoDissolutionCancel ()` → [`DoDissolutionCancel`](../../../symbols/f9.md#sym-f9520788e3216ebbeeed6148b8adc0986373ff54)
- [L327–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L327-L331) `bool GLCLUB::IsRegDissolution ()` → [`IsRegDissolution`](../../../symbols/bc.md#sym-bc8f6b3510f8a698954bac9b2d75e13deeb511fd)
- [L333–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L333-L339) `bool GLCLUB::CheckDissolution ()` → [`CheckDissolution`](../../../symbols/51.md#sym-51160f71c71ce6ef214029455d172db5f178fb5e)
- [L341–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L341-L394) `void GLCLUB::RESET ()` → [`RESET`](../../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710)
- [L396–403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L396-L403) `void GLCLUB::RESET_STORAGE ()` → [`RESET_STORAGE`](../../../symbols/88.md#sym-889e55bfb682ec4eb9c9138f46b4cca513f0cb84)
- [L405–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L405-L415) `bool GLCLUB::AddMember ( DWORD dwCharID, const char *szCharName, DWORD dwFlags )` → [`AddMember`](../../../symbols/e6.md#sym-e6773d0408cf404eb9e7d5798b4cf472faf6a9da)
- [L417–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L417-L427) `bool GLCLUB::DelMember ( DWORD dwCharID )` → [`DelMember`](../../../symbols/ac.md#sym-acc47b9c31c90ce9d3e7028a3ff84ef6b091d412)
- [L429–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L429-L433) `bool GLCLUB::IsMember ( DWORD dwCharID )` → [`IsMember`](../../../symbols/e2.md#sym-e230169f78fbe71bbd254b0d429d22c1d2549d29)
- [L435–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L435-L441) `inline GLCLUBMEMBER* GLCLUB::GetMember ( DWORD dwCharID )` → [`GetMember`](../../../symbols/06.md#sym-06d7fa174c6b9c8e48ebe2720788c3b7d47e81f3)
- [L443–451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L443-L451) `void GLCLUB::SetMemberState ( DWORD dwCharID, bool bONLINE, int nCHANNEL, SNATIVEID nidMAP )` → [`SetMemberState`](../../../symbols/28.md#sym-2835343df1fc25d49d4f03dd1fcf63e5f324cffe)
- [L453–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L453-L459) `void GLCLUB::SetMemberPos ( DWORD dwCharID, D3DXVECTOR3 vecPOS )` → [`SetMemberPos`](../../../symbols/2b.md#sym-2bf83ddfcecb5f21ba0b3a680ed7558dcd5ed497)
- [L461–499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L461-L499) `bool GLCLUB::SetMemberFlag ( DWORD dwCharID, DWORD dwFlags )` → [`SetMemberFlag`](../../../symbols/43.md#sym-437ba2ea1ea35ac01923701f727993023fbc0c38)
- [L501–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L501-L507) `DWORD GLCLUB::GetMemberFlag ( DWORD dwCharID )` → [`GetMemberFlag`](../../../symbols/f3.md#sym-f391f385fb12fb041d6e9c549afed68e80f91c16)
- [L509–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L509-L531) `bool GLCLUB::SetMemberCDMFlag ( DWORD dwCharID, BOOL bSet )` → [`SetMemberCDMFlag`](../../../symbols/23.md#sym-233cd0be6422a9f35a4a51e083c7f687a5e60bf7)
- [L533–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L533-L544) `bool GLCLUB::AddAlliance ( DWORD dwAlliance, const char *szClubName )` → [`AddAlliance`](../../../symbols/8f.md#sym-8fa155397fee6a5e7d91192bd7e90e7b5fa6d513)
- [L546–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L546-L552) `bool GLCLUB::DelAlliance ( DWORD dwAlliance )` → [`DelAlliance`](../../../symbols/9c.md#sym-9c62514c4290da929c629615b1bb15dd6839f9eb)
- [L554–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L554-L562) `bool GLCLUB::ClearAlliance ()` → [`ClearAlliance`](../../../symbols/b3.md#sym-b3069ac15036a3de6cd69d1da83f708263852937)
- [L564–572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L564-L572) `void GLCLUB::SetAllianceDis ()` → [`SetAllianceDis`](../../../symbols/9b.md#sym-9b7cc063c0b338e4f3a6614f707bde6f375915e8)
- [L574–582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L574-L582) `void GLCLUB::SetAllianceSec ()` → [`SetAllianceSec`](../../../symbols/35.md#sym-359e5f6c0d623d0b684f374f4b51f0e7b605470e)
- [L584–592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L584-L592) `void GLCLUB::SetAuthority ()` → [`SetAuthority`](../../../symbols/08.md#sym-08a097c9fbe373fc39aa9a93b4e4c704fe5e3256)
- [L595–598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L595-L598) `bool GLCLUB::IsMaster ( DWORD dwCharID )` → [`IsMaster`](../../../symbols/3d.md#sym-3dce56c0eddb749f3b688af20aa005a63fdacd45)
- [L600–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L600-L606) `bool GLCLUB::IsSubMaster ( DWORD dwCharID )` → [`IsSubMaster`](../../../symbols/e7.md#sym-e7404f9cda10613371f5ee8905cb65f698351f59)
- [L608–611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L608-L611) `bool GLCLUB::IsAlliance()` → [`IsAlliance`](../../../symbols/f2.md#sym-f2dd5d6fb8f6dc95d50e395285d6dd6f0a965d1c)
- [L613–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L613-L621) `bool GLCLUB::IsAllianceGuild ( DWORD dwGuildID )` → [`IsAllianceGuild`](../../../symbols/2b.md#sym-2b04b4c2ee78fb97bb2c73f18e04d18b0b5f4833)
- [L623–626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L623-L626) `bool GLCLUB::IsChief ()` → [`IsChief`](../../../symbols/6a.md#sym-6af574ca41e5be3e2a88b756ebfa9fd03cc8ad13)
- [L631–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L631-L654) `bool GLCLUB::IsAllianceDis ()` → [`IsAllianceDis`](../../../symbols/25.md#sym-2580ccab6dc46f7060dc92e8f2de9f8ecd233243)
- [L659–677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L659-L677) `bool GLCLUB::IsAllianceSec ()` → [`IsAllianceSec`](../../../symbols/01.md#sym-01f49519b1c085b18f710444e1c539d7f1582e88)
- [L679–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L679-L697) `bool GLCLUB::IsAuthority ()` → [`IsAuthority`](../../../symbols/dc.md#sym-dcf3350d4dbdf0c7027a57a919c03e835329e4ea)
- [L699–742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L699-L742) `bool GLCLUB::SetAuthorityMaster( DWORD dwCharID )` → [`SetAuthorityMaster`](../../../symbols/35.md#sym-35b480f4a09fc3d80588ef4cf1ed90133af944d7)
- [L744–752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L744-L752) `bool GLCLUB::IsMemberFlgJoin ( DWORD dwCharID )` → [`IsMemberFlgJoin`](../../../symbols/78.md#sym-7861d114730c3dc83b260ca1a68c5fc5b8b058c6)
- [L754–762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L754-L762) `bool GLCLUB::IsMemberFlgKick ( DWORD dwCharID )` → [`IsMemberFlgKick`](../../../symbols/a9.md#sym-a98544a180e87ee744e0669900a37ab5b6af0131)
- [L764–772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L764-L772) `bool GLCLUB::IsMemberFlgNotice ( DWORD dwCharID )` → [`IsMemberFlgNotice`](../../../symbols/b5.md#sym-b5525343c581db94ebe21821817e70189038fb0d)
- [L774–811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L774-L811) `bool GLCLUB::IsMemberFlgCDCertify ( DWORD dwCharID )` → [`IsMemberFlgCDCertify`](../../../symbols/b6.md#sym-b6974d554b8710f8cbc86e8b1f618b292a57b60b)
- [L813–821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L813-L821) `bool GLCLUB::IsMemberFlgMarkChange ( DWORD dwCharID )` → [`IsMemberFlgMarkChange`](../../../symbols/3e.md#sym-3ef90bfea730cabef939b4c224ee9ddda60f2685)
- [L823–831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L823-L831) `bool GLCLUB::IsMemberFlgCDM ( DWORD dwCharID )` → [`IsMemberFlgCDM`](../../../symbols/02.md#sym-029e2f722bbd273fd35125183c180231215f01ac)
- [L833–840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L833-L840) `bool GLCLUB::EnableCDMFlag( DWORD dwCharID )` → [`EnableCDMFlag`](../../../symbols/e2.md#sym-e2875517649a5f4b570524c973af341a615c3ef6)
- [L842–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L842-L850) `void GLCLUB::CLEARCONFT ()` → [`CLEARCONFT`](../../../symbols/24.md#sym-24df983297e49a129458e117a9d13d1fa58454ad)
- [L852–855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L852-L855) `void GLCLUB::ADDCONFT_MEMBER ( DWORD dwID )` → [`ADDCONFT_MEMBER`](../../../symbols/8a.md#sym-8a2990a6c2a2d1a3a8cfed58425249fc19dda94b)
- [L857–861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L857-L861) `void GLCLUB::DELCONFT_MEMBER ( DWORD dwID )` → [`DELCONFT_MEMBER`](../../../symbols/db.md#sym-db0ff175ff2ad899daf051c1aeecb8fd63c8aa26)
- [L863–866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L863-L866) `DWORD GLCLUB::GETCONFT_NUM ()` → [`GETCONFT_NUM`](../../../symbols/71.md#sym-713b27129fbef371a3f1bed810ee310fc4c8cc04)
- [L868–871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L868-L871) `void GLCLUB::SETCONFT_MEMBER ()` → [`SETCONFT_MEMBER`](../../../symbols/01.md#sym-017e5ccddcd0bf44a7e968931de2aa6f8f631883)
- [L873–877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L873-L877) `bool GLCLUB::ISCONFT_MEMBER ( DWORD dwID )` → [`ISCONFT_MEMBER`](../../../symbols/93.md#sym-93ef782d55222d1f82be2cd97f2c9ea776b6e36e)
- [L879–882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L879-L882) `bool GLCLUB::ISCONFTING ()` → [`ISCONFTING`](../../../symbols/9e.md#sym-9ef5532e29a5433e23f768dd18821c37422acbc4)
- [L884–887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L884-L887) `bool GLCLUB::ISCONFT_LOSS ()` → [`ISCONFT_LOSS`](../../../symbols/d2.md#sym-d28bde29ccaf043dc3b8ce8e3e86147233cff982)
- [L889–912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L889-L912) `void GLCLUB::SAVESTORAGE2DB ()` → [`SAVESTORAGE2DB`](../../../symbols/4e.md#sym-4efabbe42ee8c9647d8e3bba933bf67c5bc13f79)
- [L914–917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L914-L917) `void GLCLUB::ADDBATTLECLUB( const GLCLUBBATTLE& sBattleClub )` → [`ADDBATTLECLUB`](../../../symbols/ce.md#sym-cebf7220a5b8c1e7a5510319d215bdcb6a9fc291)
- [L919–924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L919-L924) `void GLCLUB::DELBATTLECLUB( DWORD dwClubID )` → [`DELBATTLECLUB`](../../../symbols/9e.md#sym-9e405caa4b14108e3373316a620186bfab80aeb3)
- [L926–929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L926-L929) `void GLCLUB::ADDBATTLE_READY_CLUB( const GLCLUBBATTLE& sBattleClub )` → [`ADDBATTLE_READY_CLUB`](../../../symbols/60.md#sym-60d8353a56e348f2626b38cfb24d9ad3a91e6ff1)
- [L931–936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L931-L936) `void GLCLUB::DELBATTLE_READY_CLUB( DWORD dwClubID )` → [`DELBATTLE_READY_CLUB`](../../../symbols/54.md#sym-54741169661b363fb6eefe6cc7015d7851af0c7b)
- [L938–944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L938-L944) `GLCLUBBATTLE* GLCLUB::GetClubBattle( DWORD dwClubID )` → [`GetClubBattle`](../../../symbols/be.md#sym-be372d6d643bbef779f3942a8ef51cf64b1c0ab1)
- [L946–952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L946-L952) `GLCLUBBATTLE* GLCLUB::GetClubBattleReady( DWORD dwClubID )` → [`GetClubBattleReady`](../../../symbols/47.md#sym-47b42222d1d389e64d50007766395a8cb39b6b02)
- [L954–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L954-L960) `GLCLUBBATTLE_DEL* GLCLUB::GetClubBattleDel( DWORD dwClubID )` → [`GetClubBattleDel`](../../../symbols/53.md#sym-53cbff07ef7cd7dc055321915d5116dbe7ebe2b7)
- [L962–975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L962-L975) `bool GLCLUB::IsBattleStop( DWORD dwClubID )` → [`IsBattleStop`](../../../symbols/dc.md#sym-dcc32e483b86a2ef0a478d9335447351c459c719)
- [L977–987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L977-L987) `bool GLCLUB::IsGuidBattle()` → [`IsGuidBattle`](../../../symbols/9c.md#sym-9c8d8ceba0540ed33c611aa231f18acf17c904c8)
- [L989–997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L989-L997) `bool GLCLUB::IsBattle( DWORD dwClubID )` → [`IsBattle`](../../../symbols/b8.md#sym-b8798cc205c2358e4b92929190b2a68c8801ac6e)
- [L999–1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L999-L1007) `bool GLCLUB::IsBattleAlliance( DWORD dwClubID )` → [`IsBattleAlliance`](../../../symbols/76.md#sym-76c05500accd0c08911fbaa2d0e7091e327d306a)
- [L1009–1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1009-L1015) `bool GLCLUB::IsBattleReady( DWORD dwClubID )` → [`IsBattleReady`](../../../symbols/45.md#sym-45ddcc3a25aa5eb2d4713abc113666db43fea00a)
- [L1017–1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1017-L1023) `void GLCLUB::KillBattleClubMem( DWORD dwClubID, WORD nKill )` → [`KillBattleClubMem`](../../../symbols/d9.md#sym-d94d123b5076df76c33b15364c4d66f11fd23ea0)
- [L1024–1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1024-L1030) `void GLCLUB::DeathBattleClubMem( DWORD dwClubID, WORD nDeath )` → [`DeathBattleClubMem`](../../../symbols/a9.md#sym-a9c1eedc9173ea3b0c2e4ae89aa6e5d50ae91f59)
- [L1032–1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1032-L1045) `void GLCLUB::SetLastBattlePoint( DWORD dwClubID, WORD wKillPoint, WORD wDeathPoint )` → [`SetLastBattlePoint`](../../../symbols/a8.md#sym-a80cca8038400cdb975794cf9157b5dcb35c638e)
- [L1048–1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1048-L1053) `void GLCLUB::ReSetAllianceBattle()` → [`ReSetAllianceBattle`](../../../symbols/14.md#sym-142c8cd679107f420c29c69a89791819f0438390)
- [L1055–1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1055-L1061) `DWORD GLClubMan::FindClub ( std::string strName )` → [`FindClub`](../../../symbols/d4.md#sym-d413d962554206e61108169a353848983f2c106c)
- [L1063–1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1063-L1069) `GLCLUB* GLClubMan::GetClub ( DWORD dwID )` → [`GetClub`](../../../symbols/52.md#sym-5242643aa7853239814626a9c04fa26d8f0bd1a4)
- [L1071–1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1071-L1079) `void GLClubMan::AddClub ( GLCLUB &cCLUB )` → [`AddClub`](../../../symbols/04.md#sym-040fcff4d5f06e6df33b752ddfbec5fa7bcb55c7)
- [L1081–1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1081-L1093) `bool GLClubMan::DelClub ( DWORD dwID )` → [`DelClub`](../../../symbols/0e.md#sym-0e814f7cd4d008326a1b904f017dc7da270583a2)
- [L1095–1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1095-L1199) `bool GLClubMan::LoadFromDB ( GLDBMan *pDBMan, bool bFieldServer )` → [`LoadFromDB`](../../../symbols/c6.md#sym-c6e2d72a1525b3d6882163b2b8c51a857e8e56e9)
- [L1202–1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1202-L1245) `bool GLClubMan::InitClubBattle( bool bFieldServer )` → [`InitClubBattle`](../../../symbols/e6.md#sym-e617edef8dd2931925b3dd32e4cc050a137a1349)
- [L1247–1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1247-L1646) `HRESULT GLClubMan::FrameMoveAgent( float fTime, float fElapsedTime )` → [`FrameMoveAgent`](../../../symbols/61.md#sym-6140b29ce317bfa8d98fd2225cd31309065f360f)
- [L1648–1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1648-L1759) `HRESULT GLClubMan::FrameMoveField( float fTime, float fElapsedTime )` → [`FrameMoveField`](../../../symbols/82.md#sym-82505f5c48663d8b9bd1296210dc3336b6bb3f6d)
- [L1761–1902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1761-L1902) `HRESULT GLClubMan::EndClubBattle( DWORD dwClubID_P, DWORD dwClubID_S )` → [`EndClubBattle`](../../../symbols/8c.md#sym-8c63ebc0f1d5e04ce4e57f04a7189b2aa38b38bd)
- [L1904–2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1904-L2073) `HRESULT GLClubMan::EndAllianceBattle ( DWORD dwClubID_P, DWORD dwClubID_S )` → [`EndAllianceBattle`](../../../symbols/b7.md#sym-b72dd602f8cacd8b1b47c1370ee1df8f12c33d0b)
- [L2075–2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L2075-L2161) `HRESULT GLClubMan::EndClubBattleAgent( DWORD dwClubID_P, DWORD dwClubID_S )` → [`EndClubBattleAgent`](../../../symbols/d0.md#sym-d04ad86bda26ca3b60c05ade7704c10c64407181)
- [L2164–2213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L2164-L2213) `HRESULT GLClubMan::EndClubBattleField( DWORD dwClubID_P, DWORD dwClubID_S )` → [`EndClubBattleField`](../../../symbols/a0.md#sym-a0cad9465ae3655bbb4cd362c54dc5887375f319)
- [L2215–2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L2215-L2243) `void GLClubMan::DelAllianceBattle( DWORD dwClub_P, DWORD dwClub_S )` → [`DelAllianceBattle`](../../../symbols/3f.md#sym-3f83a2df3be3c44c5f45f8a507b96e352e9aa443)
- [L2245–2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L2245-L2278) `void GLClubMan::InitAllianceBattle ()` → [`InitAllianceBattle`](../../../symbols/2b.md#sym-2b377bb4e4a49c6036e0ab1d8b5b6278fd336227)


### GLCLUBMEMBER::operator = — [L13–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L13-L27)

`GLCLUBMEMBER& GLCLUBMEMBER::operator = ( const GLCLUBMEMBER& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L15) **binary_expression** `this == &value`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L15) **if_statement** `if( this == &value )`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L16) **return_statement** `return *this;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L18) **assignment_expression** `dwID = value.dwID`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L19) **assignment_expression** `bONLINE = value.bONLINE`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L20) **assignment_expression** `nCHANNEL = value.nCHANNEL`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L21) **assignment_expression** `nidMAP = value.nidMAP`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L22) **assignment_expression** `vecPOS = value.vecPOS`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L23) **call_expression** `StringCchCopy ( m_szName, CHAR_SZNAME, value.m_szName )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L24) **assignment_expression** `m_dwFlags = value.m_dwFlags`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L26) **return_statement** `return *this;`


### GLCLUBINFO::operator = — [L29–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L29-L68)

`GLCLUBINFO& GLCLUBINFO::operator = ( const GLCLUBINFO& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L31) **binary_expression** `this == &value`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L31) **if_statement** `if( this == &value )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L32) **return_statement** `return *this;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L34) **assignment_expression** `m_dwID = value.m_dwID`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L35) **call_expression** `StringCchCopy ( m_szName, CHAR_SZNAME, value.m_szName )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L37) **assignment_expression** `m_dwMasterID = value.m_dwMasterID`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L38) **call_expression** `StringCchCopy ( m_szMasterName, CHAR_SZNAME, value.m_szMasterName )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L39) **assignment_expression** `m_dwCDCertifior = value.m_dwCDCertifior`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L41) **assignment_expression** `m_dwRank = value.m_dwRank`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L43) **assignment_expression** `m_dwMarkVER = value.m_dwMarkVER`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L44) **binary_expression** `sizeof(DWORD)*EMCLUB_MARK_SX`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L44) **binary_expression** `sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L44) **call_expression** `memcpy ( m_aryMark, value.m_aryMark, sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L44) **sizeof_expression** `sizeof(DWORD)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L46) **assignment_expression** `m_tOrganize = value.m_tOrganize`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L47) **assignment_expression** `m_tDissolution = value.m_tDissolution`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L48) **assignment_expression** `m_tAuthority = value.m_tAuthority`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L50) **assignment_expression** `m_tAllianceSec = value.m_tAllianceSec`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L51) **assignment_expression** `m_tAllianceDis = value.m_tAllianceDis`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L53) **assignment_expression** `m_lnIncomeMoney = value.m_lnIncomeMoney`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L54) **assignment_expression** `m_lnStorageMoney = value.m_lnStorageMoney`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L56) **assignment_expression** `m_dwBattleWin = value.m_dwBattleWin`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L57) **assignment_expression** `m_dwBattleLose = value.m_dwBattleLose`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L58) **assignment_expression** `m_dwBattleDraw = value.m_dwBattleDraw`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L59) **assignment_expression** `m_tLastBattle = value.m_tLastBattle`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L61) **assignment_expression** `m_dwAllianceBattleWin = value.m_dwAllianceBattleWin`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L62) **assignment_expression** `m_dwAllianceBattleLose = value.m_dwAllianceBattleLose`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L63) **assignment_expression** `m_dwAllianceBattleDraw = value.m_dwAllianceBattleDraw`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L65) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L65) **call_expression** `StringCchCopy ( m_szNotice, EMCLUB_NOTICE_LEN+1, value.m_szNotice )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L67) **return_statement** `return *this;`


### GLCLUBBATTLE::operator = — [L70–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L70-L92)

`GLCLUBBATTLE& GLCLUBBATTLE::operator = ( const GLCLUBBATTLE& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L73) **binary_expression** `this == &value`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L73) **if_statement** `if( this == &value )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L74) **return_statement** `return *this;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L76) **assignment_expression** `m_dwCLUBID = value.m_dwCLUBID`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L77) **assignment_expression** `m_tStartTime = value.m_tStartTime`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L78) **assignment_expression** `m_tEndTime = value.m_tEndTime`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L79) **assignment_expression** `m_wKillPointDB = value.m_wKillPointDB`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L80) **assignment_expression** `m_wDeathPointDB = value.m_wDeathPointDB`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L81) **assignment_expression** `m_wKillPoint = value.m_wKillPoint`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L82) **assignment_expression** `m_wDeathPoint = value.m_wDeathPoint`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L83) **assignment_expression** `m_wKillPointTemp = value.m_wKillPointTemp`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L84) **assignment_expression** `m_wDeathPointTemp = value.m_wDeathPointTemp`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L85) **assignment_expression** `m_bKillUpdate = value.m_bKillUpdate`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L86) **assignment_expression** `m_nBattleFlag = value.m_nBattleFlag`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L87) **assignment_expression** `m_bAlliance = value.m_bAlliance`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L89) **call_expression** `StringCchCopy ( m_szClubName, CHAR_SZNAME, value.m_szClubName )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L91) **return_statement** `return *this;`


### GLCLUBBATTLE::operator = — [L94–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L94-L106)

`GLCLUBBATTLE& GLCLUBBATTLE::operator = ( const GLCLUBBATTLE_LOBY& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L96) **assignment_expression** `m_dwCLUBID = value.m_dwCLUBID`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L97) **assignment_expression** `m_tStartTime = value.m_tStartTime`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L98) **assignment_expression** `m_tEndTime = value.m_tEndTime`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L99) **assignment_expression** `m_wKillPoint = value.m_wKillPoint`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L100) **assignment_expression** `m_wDeathPoint = value.m_wDeathPoint`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L101) **assignment_expression** `m_bAlliance = value.m_bAlliance`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L103) **call_expression** `StringCchCopy ( m_szClubName, CHAR_SZNAME, value.m_szClubName )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L105) **return_statement** `return *this;`


### GLCLUBBATTLE_LOBY::operator = — [L108–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L108-L120)

`GLCLUBBATTLE_LOBY& GLCLUBBATTLE_LOBY::operator = ( const GLCLUBBATTLE_LOBY& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L110) **assignment_expression** `m_dwCLUBID = value.m_dwCLUBID`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L111) **assignment_expression** `m_tStartTime = value.m_tStartTime`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L112) **assignment_expression** `m_tEndTime = value.m_tEndTime`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L113) **assignment_expression** `m_wKillPoint = value.m_wKillPoint`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L114) **assignment_expression** `m_wDeathPoint = value.m_wDeathPoint`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L115) **assignment_expression** `m_bAlliance = value.m_bAlliance`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L117) **call_expression** `StringCchCopy( m_szClubName, CHAR_SZNAME, value.m_szClubName )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L119) **return_statement** `return *this;`


### GLCLUBBATTLE_LOBY::operator = — [L122–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L122-L134)

`GLCLUBBATTLE_LOBY& GLCLUBBATTLE_LOBY::operator = ( const GLCLUBBATTLE& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L124) **assignment_expression** `m_dwCLUBID = value.m_dwCLUBID`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L125) **assignment_expression** `m_tStartTime = value.m_tStartTime`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L126) **assignment_expression** `m_tEndTime = value.m_tEndTime`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L127) **assignment_expression** `m_wKillPoint = value.m_wKillPoint + value.m_wKillPointTemp`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L127) **binary_expression** `value.m_wKillPoint + value.m_wKillPointTemp`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L128) **assignment_expression** `m_wDeathPoint = value.m_wDeathPoint + value.m_wDeathPointTemp`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L128) **binary_expression** `value.m_wDeathPoint + value.m_wDeathPointTemp`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L129) **assignment_expression** `m_bAlliance = value.m_bAlliance`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L131) **call_expression** `StringCchCopy( m_szClubName, CHAR_SZNAME, value.m_szClubName )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L133) **return_statement** `return *this;`


### GLCLUB::GLCLUB — [L136–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L136-L178)

`GLCLUB::GLCLUB () : m_dwID(0) , m_dwMasterID(0) , m_dwRank(0) , m_dwCDCertifior(0) , m_dwMarkVER(0) , m_dwconftCLUB(CLUB_NULL) , m_fconftTIMER(0) , m_fTIMER_MONEY(0) , m_fTIMER_POS(0) , m_fTIMER_BATTLE(0) , m_bVALID_STORAGE(FALSE) , m_lnIncomeMoney(0) , m_lnStorageMoney(0) , m_dwAlliance(CLUB_NULL) , m_dwReqClubID(CLUB_NULL) , m_dwBattleArmisticeReq(0) , m_dwBattleWin(0) , m_dwBattleLose(0) , m_dwBattleDraw(0) , m_dwAllianceBattleWin(0) , m_dwAllianceBattleLose(0) , m_dwAllianceBattleDraw(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L160) **call_expression** `SecureZeroMemory(m_szName, sizeof(m_szName))`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L160) **sizeof_expression** `sizeof(m_szName)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L161) **call_expression** `SecureZeroMemory(m_szMasterName, sizeof(m_szMasterName))`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L161) **sizeof_expression** `sizeof(m_szMasterName)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L162) **call_expression** `SecureZeroMemory(m_szNotice, sizeof(m_szNotice))`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L162) **sizeof_expression** `sizeof(m_szNotice)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L163) **call_expression** `SecureZeroMemory(m_aryMark, sizeof(m_aryMark))`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L163) **sizeof_expression** `sizeof(m_aryMark)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L165) **init_declarator** `tDisTime(1970,2,1,1,1,1)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L167) **assignment_expression** `m_tOrganize = tDisTime.GetTime()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L167) **call_expression** `tDisTime.GetTime()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L168) **assignment_expression** `m_tDissolution = tDisTime.GetTime()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L168) **call_expression** `tDisTime.GetTime()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L169) **assignment_expression** `m_tAuthority = tDisTime.GetTime()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L169) **call_expression** `tDisTime.GetTime()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L170) **assignment_expression** `m_tAllianceSec = tDisTime.GetTime()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L170) **call_expression** `tDisTime.GetTime()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L171) **assignment_expression** `m_tAllianceDis = tDisTime.GetTime()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L171) **call_expression** `tDisTime.GetTime()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L172) **assignment_expression** `m_tLastBattle = tDisTime.GetTime()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L172) **call_expression** `tDisTime.GetTime()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L174) **binary_expression** `i<MAX_CLUBSTORAGE`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L174) **for_statement** `for ( int i=0; i<MAX_CLUBSTORAGE; ++i )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L174) **init_declarator** `i=0`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L174) **update_expression** `++i`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L176) **call_expression** `m_cStorage[i].SetState ( STORAGE_INVEN_X, STORAGE_INVEN_Y )`


### GLCLUB::~GLCLUB — [L180–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L180-L182)

`GLCLUB::~GLCLUB ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### GLCLUB::operator = — [L184–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L184-L249)

`GLCLUB& GLCLUB::operator = ( const GLCLUB& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L186) **binary_expression** `this == &value`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L186) **if_statement** `if( this == &value )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L187) **return_statement** `return *this;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L189) **assignment_expression** `m_dwID = value.m_dwID`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L190) **call_expression** `StringCchCopy ( m_szName, CHAR_SZNAME, value.m_szName )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L192) **assignment_expression** `m_dwMasterID = value.m_dwMasterID`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L193) **call_expression** `StringCchCopy ( m_szMasterName, CHAR_SZNAME, value.m_szMasterName )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L195) **assignment_expression** `m_dwCDCertifior = value.m_dwCDCertifior`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L197) **assignment_expression** `m_dwRank = value.m_dwRank`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L199) **assignment_expression** `m_dwMarkVER = value.m_dwMarkVER`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L200) **binary_expression** `sizeof(DWORD)*EMCLUB_MARK_SX`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L200) **binary_expression** `sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L200) **call_expression** `memcpy ( m_aryMark, value.m_aryMark, sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L200) **sizeof_expression** `sizeof(DWORD)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L202) **assignment_expression** `m_tOrganize = value.m_tOrganize`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L203) **assignment_expression** `m_tDissolution = value.m_tDissolution`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L204) **assignment_expression** `m_tAuthority = value.m_tAuthority`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L206) **assignment_expression** `m_tAllianceSec = value.m_tAllianceSec`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L207) **assignment_expression** `m_tAllianceDis = value.m_tAllianceDis`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L209) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L209) **call_expression** `StringCchCopy ( m_szNotice, EMCLUB_NOTICE_LEN+1, value.m_szNotice )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L211) **assignment_expression** `m_mapMembers = value.m_mapMembers`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L212) **assignment_expression** `m_listCDMMembers = value.m_listCDMMembers`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L214) **assignment_expression** `m_dwAlliance = value.m_dwAlliance`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L215) **assignment_expression** `m_setAlliance = value.m_setAlliance`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L217) **assignment_expression** `m_dwconftCLUB = value.m_dwconftCLUB`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L218) **assignment_expression** `m_fconftTIMER = value.m_fconftTIMER`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L219) **assignment_expression** `m_setConftSTART = value.m_setConftSTART`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L220) **assignment_expression** `m_setConftCURRENT = value.m_setConftCURRENT`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L221) **assignment_expression** `m_conftOPT = value.m_conftOPT`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L223) **assignment_expression** `m_fTIMER_MONEY = value.m_fTIMER_MONEY`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L224) **assignment_expression** `m_fTIMER_POS = value.m_fTIMER_POS`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L225) **assignment_expression** `m_fTIMER_BATTLE = value.m_fTIMER_POS`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L227) **assignment_expression** `m_bVALID_STORAGE = value.m_bVALID_STORAGE`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L228) **assignment_expression** `m_lnIncomeMoney = value.m_lnIncomeMoney`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L229) **assignment_expression** `m_lnStorageMoney = value.m_lnStorageMoney`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L231) **binary_expression** `i<MAX_CLUBSTORAGE`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L231) **for_statement** `for ( int i=0; i<MAX_CLUBSTORAGE; ++i )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L231) **init_declarator** `i=0`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L231) **update_expression** `++i`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L233) **call_expression** `m_cStorage[i].Assign ( value.m_cStorage[i] )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L236) **assignment_expression** `m_mapBattle = value.m_mapBattle`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L237) **assignment_expression** `m_mapBattle = value.m_mapBattle`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L238) **assignment_expression** `m_dwReqClubID = value.m_dwReqClubID`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L239) **assignment_expression** `m_dwBattleWin = value.m_dwBattleWin`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L240) **assignment_expression** `m_dwBattleLose = value.m_dwBattleLose`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L241) **assignment_expression** `m_dwBattleDraw = value.m_dwBattleDraw`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L242) **assignment_expression** `m_tLastBattle = value.m_tLastBattle`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L244) **assignment_expression** `m_dwAllianceBattleWin = value.m_dwAllianceBattleWin`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L245) **assignment_expression** `m_dwAllianceBattleLose = value.m_dwAllianceBattleLose`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L246) **assignment_expression** `m_dwAllianceBattleDraw = value.m_dwAllianceBattleDraw`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L248) **return_statement** `return *this;`


### GLCLUB::SetInfo — [L251–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L251-L285)

`void GLCLUB::SetInfo ( GLCLUBINFO& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L253) **assignment_expression** `m_dwID = value.m_dwID`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L254) **call_expression** `StringCchCopy ( m_szName, CHAR_SZNAME, value.m_szName )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L256) **assignment_expression** `m_dwMasterID = value.m_dwMasterID`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L257) **call_expression** `StringCchCopy ( m_szMasterName, CHAR_SZNAME, value.m_szMasterName )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L258) **assignment_expression** `m_dwCDCertifior = value.m_dwCDCertifior`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L260) **call_expression** `StringCchCopy ( m_szName, CHAR_SZNAME, value.m_szName )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L261) **assignment_expression** `m_dwRank = value.m_dwRank`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L263) **assignment_expression** `m_dwMarkVER = value.m_dwMarkVER`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L264) **binary_expression** `sizeof(DWORD)*EMCLUB_MARK_SX`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L264) **binary_expression** `sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L264) **call_expression** `memcpy ( m_aryMark, value.m_aryMark, sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L264) **sizeof_expression** `sizeof(DWORD)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L266) **assignment_expression** `m_tOrganize = value.m_tOrganize`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L267) **assignment_expression** `m_tDissolution = value.m_tDissolution`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L268) **assignment_expression** `m_tAuthority = value.m_tAuthority`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L270) **assignment_expression** `m_tAllianceSec = value.m_tAllianceSec`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L271) **assignment_expression** `m_tAllianceDis = value.m_tAllianceDis`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L273) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L273) **call_expression** `StringCchCopy ( m_szNotice, EMCLUB_NOTICE_LEN+1, value.m_szNotice )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L275) **assignment_expression** `m_lnIncomeMoney = value.m_lnIncomeMoney`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L276) **assignment_expression** `m_lnStorageMoney = value.m_lnStorageMoney`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L278) **assignment_expression** `m_dwBattleWin = value.m_dwBattleWin`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L279) **assignment_expression** `m_dwBattleLose = value.m_dwBattleLose`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L280) **assignment_expression** `m_dwBattleDraw = value.m_dwBattleDraw`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L282) **assignment_expression** `m_dwAllianceBattleWin = value.m_dwAllianceBattleWin`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L283) **assignment_expression** `m_dwAllianceBattleLose = value.m_dwAllianceBattleLose`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L284) **assignment_expression** `m_dwAllianceBattleDraw = value.m_dwAllianceBattleDraw`


### GLCLUB::SETSTORAGE_BYBUF — [L287–302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L287-L302)

`BOOL GLCLUB::SETSTORAGE_BYBUF ( CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L289) **call_expression** `ByteStream.IsEmpty()`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L289) **if_statement** `if ( ByteStream.IsEmpty() )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L289) **return_statement** `return TRUE;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L291) **init_declarator** `dwChannel = 0`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L292) **binary_expression** `ByteStream >> dwChannel`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L293) **assignment_expression** `dwChannel = MAX_CLUBSTORAGE`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L293) **binary_expression** `dwChannel > MAX_CLUBSTORAGE`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L293) **if_statement** `if ( dwChannel > MAX_CLUBSTORAGE )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L295) **binary_expression** `i<dwChannel`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L295) **for_statement** `for ( DWORD i=0; i<dwChannel; ++i )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L295) **init_declarator** `i=0`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L295) **update_expression** `++i`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L297) **call_expression** `m_cStorage[i].SETITEM_BYBUFFER ( ByteStream )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L297) **init_declarator** `bOk = m_cStorage[i].SETITEM_BYBUFFER ( ByteStream )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L298) **if_statement** `if ( !bOk )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L298) **return_statement** `return TRUE;`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L298) **unary_expression** `!bOk`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L301) **return_statement** `return TRUE;`


### GLCLUB::GETSTORAGE_BYBUF — [L304–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L304-L312)

`BOOL GLCLUB::GETSTORAGE_BYBUF ( CByteStream &ByteStream ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L306) **call_expression** `ByteStream.ClearBuffer ()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L308) **binary_expression** `ByteStream << DWORD(MAX_CLUBSTORAGE)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L308) **call_expression** `DWORD(MAX_CLUBSTORAGE)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L309) **binary_expression** `i<MAX_CLUBSTORAGE`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L309) **call_expression** `m_cStorage[i].GETITEM_BYBUFFER_FORSTORAGE ( ByteStream )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L309) **for_statement** `for ( DWORD i=0; i<MAX_CLUBSTORAGE; ++i )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L309) **init_declarator** `i=0`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L309) **update_expression** `++i`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L311) **return_statement** `return TRUE;`


### GLCLUB::DoDissolution — [L314–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L314-L318)

`bool GLCLUB::DoDissolution ( __time64_t tDISSOLUTION )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L316) **assignment_expression** `m_tDissolution = tDISSOLUTION`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L317) **return_statement** `return true;`


### GLCLUB::DoDissolutionCancel — [L320–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L320-L325)

`bool GLCLUB::DoDissolutionCancel ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L322) **init_declarator** `tDisTime(1970,2,1,1,1,1)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L323) **assignment_expression** `m_tDissolution = tDisTime.GetTime()`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L323) **call_expression** `tDisTime.GetTime()`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L324) **return_statement** `return true;`


### GLCLUB::IsRegDissolution — [L327–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L327-L331)

`bool GLCLUB::IsRegDissolution ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L330) **binary_expression** `tDisTime.GetYear()!=1970`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L330) **call_expression** `tDisTime.GetYear()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L330) **return_statement** `return tDisTime.GetYear()!=1970;`


### GLCLUB::CheckDissolution — [L333–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L333-L339)

`bool GLCLUB::CheckDissolution ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L335) **call_expression** `IsRegDissolution()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L335) **if_statement** `if ( !IsRegDissolution() )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L335) **return_statement** `return false;`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L335) **unary_expression** `!IsRegDissolution()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L337) **call_expression** `CTime::GetCurrentTime()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L337) **init_declarator** `tCurTime = CTime::GetCurrentTime()`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L338) **binary_expression** `tCurTime>=m_tDissolution`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L338) **return_statement** `return tCurTime>=m_tDissolution;`


### GLCLUB::RESET — [L341–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L341-L394)

`void GLCLUB::RESET ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L343) **assignment_expression** `m_dwID = 0`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L344) **assignment_expression** `m_dwMasterID = 0`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L345) **assignment_expression** `m_dwRank = 0`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L346) **assignment_expression** `m_dwCDCertifior = 0`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L348) **assignment_expression** `m_dwMarkVER = 0`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L349) **assignment_expression** `m_tOrganize = 0`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L350) **assignment_expression** `m_tDissolution = 0`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L352) **binary_expression** `sizeof(char) * CHAR_SZNAME`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L352) **call_expression** `memset (m_szName, 0, sizeof(char) * CHAR_SZNAME)`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L352) **sizeof_expression** `sizeof(char)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L353) **binary_expression** `sizeof(char) * CHAR_SZNAME`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L353) **call_expression** `memset (m_szMasterName, 0, sizeof(char) * CHAR_SZNAME)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L353) **sizeof_expression** `sizeof(char)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L354) **binary_expression** `sizeof(char) * EMCLUB_NOTICE_LEN`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L354) **binary_expression** `sizeof(char) * EMCLUB_NOTICE_LEN+1`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L354) **call_expression** `memset (m_szNotice, 0, sizeof(char) * EMCLUB_NOTICE_LEN+1)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L354) **sizeof_expression** `sizeof(char)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L356) **init_declarator** `tDisTime(1970,2,1,1,1,1)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L357) **assignment_expression** `m_tDissolution = tDisTime.GetTime()`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L357) **call_expression** `tDisTime.GetTime()`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L359) **call_expression** `m_mapMembers.clear()`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L360) **call_expression** `m_listCDMMembers.clear()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L362) **assignment_expression** `m_dwAlliance = CLUB_NULL`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L363) **call_expression** `m_setAlliance.clear()`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L365) **call_expression** `m_setConftSTART.clear()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L366) **call_expression** `m_setConftCURRENT.clear()`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L367) **call_expression** `m_conftOPT.RESET ()`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L369) **assignment_expression** `m_fTIMER_POS = 0`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L370) **assignment_expression** `m_fTIMER_MONEY = 0`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L371) **assignment_expression** `m_fTIMER_BATTLE = 0`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L373) **assignment_expression** `m_bVALID_STORAGE = FALSE`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L374) **assignment_expression** `m_lnIncomeMoney = 0`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L375) **assignment_expression** `m_lnStorageMoney = 0`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L376) **binary_expression** `i<MAX_CLUBSTORAGE`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L376) **for_statement** `for ( int i=0; i<MAX_CLUBSTORAGE; ++i )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L376) **init_declarator** `i=0`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L376) **update_expression** `++i`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L378) **call_expression** `m_cStorage[i].DeleteItemAll()`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L381) **assignment_expression** `m_dwReqClubID = CLUB_NULL`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L382) **assignment_expression** `m_dwBattleArmisticeReq = 0`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L383) **call_expression** `m_mapBattle.clear()`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L384) **call_expression** `m_mapBattleDel.clear()`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L386) **assignment_expression** `m_dwBattleWin = 0`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L387) **assignment_expression** `m_dwBattleLose = 0`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L388) **assignment_expression** `m_dwBattleDraw = 0`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L389) **assignment_expression** `m_tLastBattle = tDisTime.GetTime()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L389) **call_expression** `tDisTime.GetTime()`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L391) **assignment_expression** `m_dwAllianceBattleWin = 0`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L392) **assignment_expression** `m_dwAllianceBattleLose = 0`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L393) **assignment_expression** `m_dwAllianceBattleDraw = 0`


### GLCLUB::RESET_STORAGE — [L396–403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L396-L403)

`void GLCLUB::RESET_STORAGE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L398) **assignment_expression** `m_bVALID_STORAGE = FALSE`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L399) **assignment_expression** `m_lnIncomeMoney = 0`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L400) **assignment_expression** `m_lnStorageMoney = 0`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L401) **binary_expression** `i<MAX_CLUBSTORAGE`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L401) **for_statement** `for ( int i=0; i<MAX_CLUBSTORAGE; ++i )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L401) **init_declarator** `i=0`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L401) **update_expression** `++i`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L402) **call_expression** `m_cStorage[i].DeleteItemAll()`


### GLCLUB::AddMember — [L405–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L405-L415)

`bool GLCLUB::AddMember ( DWORD dwCharID, const char *szCharName, DWORD dwFlags )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L408) **assignment_expression** `cMEMBER.dwID = dwCharID`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L409) **call_expression** `StringCchCopy ( cMEMBER.m_szName, CHAR_SZNAME, szCharName )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L410) **assignment_expression** `cMEMBER.m_dwFlags = dwFlags`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L412) **assignment_expression** `m_mapMembers[dwCharID] = cMEMBER`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L414) **return_statement** `return true;`


### GLCLUB::DelMember — [L417–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L417-L427)

`bool GLCLUB::DelMember ( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L419) **call_expression** `m_mapMembers.find(dwCharID)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L419) **init_declarator** `pos = m_mapMembers.find(dwCharID)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L420) **binary_expression** `pos==m_mapMembers.end()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L420) **call_expression** `m_mapMembers.end()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L420) **if_statement** `if ( pos==m_mapMembers.end() )`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L420) **return_statement** `return false;`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L422) **assignment_expression** `m_dwCDCertifior = 0`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L422) **binary_expression** `m_dwCDCertifior==dwCharID`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L422) **if_statement** `if ( m_dwCDCertifior==dwCharID )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L424) **call_expression** `m_mapMembers.erase(pos)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L426) **return_statement** `return true;`


### GLCLUB::IsMember — [L429–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L429-L433)

`bool GLCLUB::IsMember ( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L431) **call_expression** `m_mapMembers.find(dwCharID)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L431) **init_declarator** `pos = m_mapMembers.find(dwCharID)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L432) **binary_expression** `pos!=m_mapMembers.end()`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L432) **call_expression** `m_mapMembers.end()`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L432) **return_statement** `return pos!=m_mapMembers.end();`


### GLCLUB::GetMember — [L435–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L435-L441)

`inline GLCLUBMEMBER* GLCLUB::GetMember ( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L437) **call_expression** `m_mapMembers.find(dwCharID)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L437) **init_declarator** `pos = m_mapMembers.find(dwCharID)`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L438) **binary_expression** `pos==m_mapMembers.end()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L438) **call_expression** `m_mapMembers.end()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L438) **if_statement** `if ( pos==m_mapMembers.end() )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L438) **return_statement** `return NULL;`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L440) **return_statement** `return &(*pos).second;`


### GLCLUB::SetMemberState — [L443–451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L443-L451)

`void GLCLUB::SetMemberState ( DWORD dwCharID, bool bONLINE, int nCHANNEL, SNATIVEID nidMAP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L445) **call_expression** `GetMember ( dwCharID )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L445) **init_declarator** `* pMember = GetMember ( dwCharID )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L446) **if_statement** `if ( !pMember )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L446) **return_statement** `return;`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L446) **unary_expression** `!pMember`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L448) **assignment_expression** `pMember->bONLINE = bONLINE`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L449) **assignment_expression** `pMember->nCHANNEL = nCHANNEL`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L450) **assignment_expression** `pMember->nidMAP = nidMAP`


### GLCLUB::SetMemberPos — [L453–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L453-L459)

`void GLCLUB::SetMemberPos ( DWORD dwCharID, D3DXVECTOR3 vecPOS )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L455) **call_expression** `GetMember ( dwCharID )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L455) **init_declarator** `* pMember = GetMember ( dwCharID )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L456) **if_statement** `if ( !pMember )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L456) **return_statement** `return;`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L456) **unary_expression** `!pMember`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L458) **assignment_expression** `pMember->vecPOS = vecPOS`


### GLCLUB::SetMemberFlag — [L461–499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L461-L499)

`bool GLCLUB::SetMemberFlag ( DWORD dwCharID, DWORD dwFlags )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L464) **assignment_expression** `dwFlags = (dwFlags&EMCLUB_SUBMASTER_ALL)`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L464) **binary_expression** `dwFlags&EMCLUB_SUBMASTER_ALL`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L466) **call_expression** `GetMember ( dwCharID )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L466) **init_declarator** `* pMember = GetMember ( dwCharID )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L467) **if_statement** `if ( !pMember )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L467) **return_statement** `return false;`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L467) **unary_expression** `!pMember`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L470) **binary_expression** `dwFlags & EMCLUB_SUBMASTER_CDM`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L470) **call_expression** `SetMemberCDMFlag( dwCharID, (dwFlags & EMCLUB_SUBMASTER_CDM) )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L470) **if_statement** `if ( !SetMemberCDMFlag( dwCharID, (dwFlags & EMCLUB_SUBMASTER_CDM) ) )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L470) **return_statement** `return false;`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L470) **unary_expression** `!SetMemberCDMFlag( dwCharID, (dwFlags & EMCLUB_SUBMASTER_CDM) )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L473) **binary_expression** `dwFlags&EMCLUB_SUBMASTER_CD`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L473) **if_statement** `if ( dwFlags&EMCLUB_SUBMASTER_CD )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L476) **binary_expression** `m_dwCDCertifior != 0`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L476) **binary_expression** `m_dwCDCertifior != 0 && m_dwCDCertifior != dwCharID`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L476) **binary_expression** `m_dwCDCertifior != dwCharID`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L476) **if_statement** `if ( m_dwCDCertifior != 0 && m_dwCDCertifior != dwCharID )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L479) **call_expression** `GetMember ( m_dwCDCertifior )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L479) **init_declarator** `* pOldMember = GetMember ( m_dwCDCertifior )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L480) **if_statement** `if ( pOldMember )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L482) **assignment_expression** `pOldMember->m_dwFlags &= ~EMCLUB_SUBMASTER_CD`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L482) **unary_expression** `~EMCLUB_SUBMASTER_CD`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L487) **assignment_expression** `m_dwCDCertifior = dwCharID`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L489) **binary_expression** `m_dwCDCertifior == dwCharID`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L489) **if_statement** `if ( m_dwCDCertifior == dwCharID )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L492) **assignment_expression** `m_dwCDCertifior = 0`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L493) **assignment_expression** `pMember->m_dwFlags &= ~EMCLUB_SUBMASTER_CD`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L493) **unary_expression** `~EMCLUB_SUBMASTER_CD`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L496) **assignment_expression** `pMember->m_dwFlags = dwFlags`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L498) **return_statement** `return true;`


### GLCLUB::GetMemberFlag — [L501–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L501-L507)

`DWORD GLCLUB::GetMemberFlag ( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L503) **call_expression** `GetMember ( dwCharID )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L503) **init_declarator** `* pMember = GetMember ( dwCharID )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L504) **if_statement** `if ( !pMember )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L504) **return_statement** `return NULL;`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L504) **unary_expression** `!pMember`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L506) **return_statement** `return pMember->m_dwFlags;`


### GLCLUB::SetMemberCDMFlag — [L509–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L509-L531)

`bool GLCLUB::SetMemberCDMFlag ( DWORD dwCharID, BOOL bSet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L511) **if_statement** `if ( bSet )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L513) **call_expression** `EnableCDMFlag( dwCharID )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L513) **if_statement** `if ( !EnableCDMFlag( dwCharID ) )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L513) **return_statement** `return false;`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L513) **unary_expression** `!EnableCDMFlag( dwCharID )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L515) **call_expression** `IsMemberFlgCDM( dwCharID )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L515) **if_statement** `if ( !IsMemberFlgCDM( dwCharID ) )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L515) **unary_expression** `!IsMemberFlgCDM( dwCharID )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L517) **call_expression** `m_listCDMMembers.push_back( dwCharID )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L523) **call_expression** `IsMemberFlgCDM( dwCharID )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L523) **if_statement** `if ( IsMemberFlgCDM( dwCharID ) )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L525) **call_expression** `m_listCDMMembers.begin()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L525) **call_expression** `m_listCDMMembers.end()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L525) **call_expression** `std::find(m_listCDMMembers.begin(),m_listCDMMembers.end(),dwCharID )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L525) **init_declarator** `pos = std::find(m_listCDMMembers.begin(),m_listCDMMembers.end(),dwCharID )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L526) **binary_expression** `pos != m_listCDMMembers.end()`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L526) **call_expression** `m_listCDMMembers.end()`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L526) **call_expression** `m_listCDMMembers.erase( pos )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L526) **if_statement** `if ( pos != m_listCDMMembers.end() )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L530) **return_statement** `return true;`


### GLCLUB::AddAlliance — [L533–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L533-L544)

`bool GLCLUB::AddAlliance ( DWORD dwAlliance, const char *szClubName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L535) **call_expression** `GLCLUBALLIANCE(dwAlliance,szClubName)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L535) **call_expression** `m_setAlliance.insert ( GLCLUBALLIANCE(dwAlliance,szClubName) )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L535) **init_declarator** `status = m_setAlliance.insert ( GLCLUBALLIANCE(dwAlliance,szClubName) )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L536) **if_statement** `if (status.second)`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L538) **return_statement** `return true;`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L542) **return_statement** `return false;`


### GLCLUB::DelAlliance — [L546–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L546-L552)

`bool GLCLUB::DelAlliance ( DWORD dwAlliance )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L548) **call_expression** `GLCLUBALLIANCE(dwAlliance,"<string>")`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L548) **call_expression** `m_setAlliance.find ( GLCLUBALLIANCE(dwAlliance,"<string>") )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L548) **init_declarator** `pos = m_setAlliance.find ( GLCLUBALLIANCE(dwAlliance,"<string>") )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L549) **binary_expression** `pos!=m_setAlliance.end()`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L549) **call_expression** `m_setAlliance.end()`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L549) **call_expression** `m_setAlliance.erase ( pos )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L549) **if_statement** `if ( pos!=m_setAlliance.end() )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L551) **return_statement** `return true;`


### GLCLUB::ClearAlliance — [L554–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L554-L562)

`bool GLCLUB::ClearAlliance ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L556) **assignment_expression** `m_dwAlliance = CLUB_NULL`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L557) **call_expression** `m_setAlliance.clear()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L559) **call_expression** `ReSetAllianceBattle()`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L561) **return_statement** `return true;`


### GLCLUB::SetAllianceDis — [L564–572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L564-L572)

`void GLCLUB::SetAllianceDis ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L567) **call_expression** `CTime::GetCurrentTime()`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L567) **init_declarator** `tCurTime = CTime::GetCurrentTime()`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L568) **init_declarator** `tSpan ( 0, GLCONST_CHAR::dwCLUB_ALLIANCE_DIS, 0, 0 )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L569) **assignment_expression** `tCurTime += tSpan`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L571) **assignment_expression** `m_tAllianceDis = tCurTime.GetTime()`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L571) **call_expression** `tCurTime.GetTime()`


### GLCLUB::SetAllianceSec — [L574–582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L574-L582)

`void GLCLUB::SetAllianceSec ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L577) **call_expression** `CTime::GetCurrentTime()`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L577) **init_declarator** `tCurTime = CTime::GetCurrentTime()`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L578) **init_declarator** `tSpan ( 0, GLCONST_CHAR::dwCLUB_ALLIANCE_SEC, 0, 0 )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L579) **assignment_expression** `tCurTime += tSpan`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L581) **assignment_expression** `m_tAllianceSec = tCurTime.GetTime()`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L581) **call_expression** `tCurTime.GetTime()`


### GLCLUB::SetAuthority — [L584–592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L584-L592)

`void GLCLUB::SetAuthority ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L587) **call_expression** `CTime::GetCurrentTime()`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L587) **init_declarator** `tCurTime = CTime::GetCurrentTime()`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L588) **init_declarator** `tSpan ( 0, GLCONST_CHAR::dwCLUB_AUTHORITY, 0, 0 )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L589) **assignment_expression** `tCurTime += tSpan`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L591) **assignment_expression** `m_tAuthority = tCurTime.GetTime()`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L591) **call_expression** `tCurTime.GetTime()`


### GLCLUB::IsMaster — [L595–598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L595-L598)

`bool GLCLUB::IsMaster ( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L597) **binary_expression** `m_dwMasterID==dwCharID`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L597) **return_statement** `return (m_dwMasterID==dwCharID);`


### GLCLUB::IsSubMaster — [L600–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L600-L606)

`bool GLCLUB::IsSubMaster ( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L602) **call_expression** `GetMember ( dwCharID )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L602) **init_declarator** `* pMember = GetMember ( dwCharID )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L603) **if_statement** `if ( !pMember )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L603) **return_statement** `return false;`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L603) **unary_expression** `!pMember`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L605) **binary_expression** `( pMember->m_dwFlags&EMCLUB_SUBMASTER_ALL ) != NULL`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L605) **binary_expression** `pMember->m_dwFlags&EMCLUB_SUBMASTER_ALL`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L605) **return_statement** `return ( pMember->m_dwFlags&EMCLUB_SUBMASTER_ALL ) != NULL;`


### GLCLUB::IsAlliance — [L608–611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L608-L611)

`bool GLCLUB::IsAlliance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L610) **binary_expression** `m_dwAlliance!=CLUB_NULL`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L610) **return_statement** `return (m_dwAlliance!=CLUB_NULL);`


### GLCLUB::IsAllianceGuild — [L613–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L613-L621)

`bool GLCLUB::IsAllianceGuild ( DWORD dwGuildID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L615) **binary_expression** `dwGuildID == 0`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L615) **binary_expression** `m_dwID == 0`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L615) **binary_expression** `m_dwID == 0 \|\| dwGuildID == 0`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L615) **if_statement** `if ( m_dwID == 0 \|\| dwGuildID == 0 )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L615) **return_statement** `return false;`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L617) **binary_expression** `m_dwID==dwGuildID`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L617) **if_statement** `if ( m_dwID==dwGuildID )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L617) **return_statement** `return true;`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L619) **call_expression** `GLCLUBALLIANCE(dwGuildID,"<string>")`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L619) **call_expression** `m_setAlliance.find ( GLCLUBALLIANCE(dwGuildID,"<string>") )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L619) **init_declarator** `pos = m_setAlliance.find ( GLCLUBALLIANCE(dwGuildID,"<string>") )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L620) **binary_expression** `pos!=m_setAlliance.end()`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L620) **call_expression** `m_setAlliance.end()`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L620) **return_statement** `return pos!=m_setAlliance.end();`


### GLCLUB::IsChief — [L623–626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L623-L626)

`bool GLCLUB::IsChief ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L625) **binary_expression** `m_dwAlliance==m_dwID`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L625) **return_statement** `return (m_dwAlliance==m_dwID);`


### GLCLUB::IsAllianceDis — [L631–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L631-L654)

`bool GLCLUB::IsAllianceDis ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L634) **call_expression** `CTime::GetCurrentTime()`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L634) **init_declarator** `tCur = CTime::GetCurrentTime()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L641) **call_expression** `tDis.GetYear()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L641) **init_declarator** `nYear = tDis.GetYear()`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L642) **binary_expression** `nYear <= 1970`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L642) **binary_expression** `nYear <= 1970 \|\| nYear > 2038`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L642) **binary_expression** `nYear > 2038`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L642) **if_statement** `if ( nYear <= 1970 \|\| nYear > 2038 )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L643) **return_statement** `return false;`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L646) **binary_expression** `tDis <= tCur`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L646) **if_statement** `if ( tDis <= tCur )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L648) **init_declarator** `tTime(1970,2,1,1,1,1)`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L649) **assignment_expression** `m_tAllianceDis = tTime.GetTime()`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L649) **call_expression** `tTime.GetTime()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L650) **return_statement** `return false;`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L653) **return_statement** `return true;`


### GLCLUB::IsAllianceSec — [L659–677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L659-L677)

`bool GLCLUB::IsAllianceSec ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L662) **call_expression** `CTime::GetCurrentTime()`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L662) **init_declarator** `tCur = CTime::GetCurrentTime()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L664) **call_expression** `tSec.GetYear()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L664) **init_declarator** `nYear = tSec.GetYear()`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L665) **binary_expression** `nYear <= 1970`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L665) **binary_expression** `nYear <= 1970 \|\| nYear > 2038`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L665) **binary_expression** `nYear > 2038`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L665) **if_statement** `if ( nYear <= 1970 \|\| nYear > 2038 )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L666) **return_statement** `return false;`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L669) **binary_expression** `tSec <= tCur`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L669) **if_statement** `if ( tSec <= tCur )`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L671) **init_declarator** `tTime(1970,2,1,1,1,1)`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L672) **assignment_expression** `m_tAllianceSec = tTime.GetTime()`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L672) **call_expression** `tTime.GetTime()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L673) **return_statement** `return false;`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L676) **return_statement** `return true;`


### GLCLUB::IsAuthority — [L679–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L679-L697)

`bool GLCLUB::IsAuthority ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L682) **call_expression** `CTime::GetCurrentTime()`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L682) **init_declarator** `tCur = CTime::GetCurrentTime()`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L684) **call_expression** `tSec.GetYear()`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L684) **init_declarator** `nYear = tSec.GetYear()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L685) **binary_expression** `nYear <= 1970`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L685) **binary_expression** `nYear <= 1970 \|\| nYear > 2038`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L685) **binary_expression** `nYear > 2038`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L685) **if_statement** `if ( nYear <= 1970 \|\| nYear > 2038 )`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L686) **return_statement** `return false;`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L689) **binary_expression** `tSec <= tCur`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L689) **if_statement** `if ( tSec <= tCur )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L691) **init_declarator** `tTime(1970,2,1,1,1,1)`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L692) **assignment_expression** `m_tAuthority = tTime.GetTime()`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L692) **call_expression** `tTime.GetTime()`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L693) **return_statement** `return false;`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L696) **return_statement** `return true;`


### GLCLUB::SetAuthorityMaster — [L699–742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L699-L742)

`bool GLCLUB::SetAuthorityMaster( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L702) **call_expression** `GetMember ( dwCharID )`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L702) **init_declarator** `* pMember = GetMember ( dwCharID )`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L703) **if_statement** `if ( !pMember )`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L703) **return_statement** `return false;`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L703) **unary_expression** `!pMember`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L705) **assignment_expression** `m_dwMasterID = dwCharID`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L706) **call_expression** `StringCchCopy( m_szMasterName, CHAR_SZNAME, pMember->m_szName )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L709) **call_expression** `SetMemberCDMFlag( dwCharID, FALSE )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L711) **assignment_expression** `pMember->m_dwFlags = 0`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L713) **call_expression** `GLAgentServer::GetInstance()`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L713) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L713) **init_declarator** `* pDBMan = GLAgentServer::GetInstance().GetDBMan()`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L714) **if_statement** `if ( !pDBMan )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L714) **return_statement** `return false;`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L714) **unary_expression** `!pDBMan`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L717) **init_declarator** `*pDbAction = new CSetClubMasterFlags(m_dwID,dwCharID,pMember->m_dwFlags)`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L717) **new_expression** `new CSetClubMasterFlags(m_dwID,dwCharID,pMember->m_dwFlags)`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L718) **call_expression** `pDBMan->AddJob ( pDbAction )`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L720) **binary_expression** `m_dwCDCertifior == dwCharID`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L720) **if_statement** `if ( m_dwCDCertifior == dwCharID )`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L722) **assignment_expression** `m_dwCDCertifior = 0`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L724) **init_declarator** `*pNewDbAction = new CSetClubDeputy ( m_dwID, m_dwCDCertifior )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L724) **new_expression** `new CSetClubDeputy ( m_dwID, m_dwCDCertifior )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L725) **call_expression** `pDBMan->AddJob ( pNewDbAction )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L728) **call_expression** `GLITEMLMT::GetInstance()`
- [L728–737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L728-L737) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( m_dwMasterID, // 당사자. EMLOGACT_CLUB_CLUBDEPUTY_MEMBER, // 행위. ID_CHAR, m_dwCDCertifior, // 상대방. 0, // exp 0, // bright 0, // life 0 // money )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L740) **return_statement** `return true;`


### GLCLUB::IsMemberFlgJoin — [L744–752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L744-L752)

`bool GLCLUB::IsMemberFlgJoin ( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L746) **call_expression** `IsMaster(dwCharID)`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L746) **if_statement** `if ( IsMaster(dwCharID) )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L746) **return_statement** `return true;`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L748) **call_expression** `GetMember ( dwCharID )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L748) **init_declarator** `* pMember = GetMember ( dwCharID )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L749) **if_statement** `if ( !pMember )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L749) **return_statement** `return false;`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L749) **unary_expression** `!pMember`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L751) **binary_expression** `(pMember->m_dwFlags&EMCLUB_SUBMASTER_JOIN)!=NULL`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L751) **binary_expression** `pMember->m_dwFlags&EMCLUB_SUBMASTER_JOIN`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L751) **return_statement** `return (pMember->m_dwFlags&EMCLUB_SUBMASTER_JOIN)!=NULL;`


### GLCLUB::IsMemberFlgKick — [L754–762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L754-L762)

`bool GLCLUB::IsMemberFlgKick ( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L756) **call_expression** `IsMaster(dwCharID)`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L756) **if_statement** `if ( IsMaster(dwCharID) )`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L756) **return_statement** `return true;`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L758) **call_expression** `GetMember ( dwCharID )`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L758) **init_declarator** `* pMember = GetMember ( dwCharID )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L759) **if_statement** `if ( !pMember )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L759) **return_statement** `return false;`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L759) **unary_expression** `!pMember`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L761) **binary_expression** `(pMember->m_dwFlags&EMCLUB_SUBMASTER_KICK)!=NULL`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L761) **binary_expression** `pMember->m_dwFlags&EMCLUB_SUBMASTER_KICK`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L761) **return_statement** `return (pMember->m_dwFlags&EMCLUB_SUBMASTER_KICK)!=NULL;`


### GLCLUB::IsMemberFlgNotice — [L764–772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L764-L772)

`bool GLCLUB::IsMemberFlgNotice ( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L766) **call_expression** `IsMaster(dwCharID)`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L766) **if_statement** `if ( IsMaster(dwCharID) )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L766) **return_statement** `return true;`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L768) **call_expression** `GetMember ( dwCharID )`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L768) **init_declarator** `* pMember = GetMember ( dwCharID )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L769) **if_statement** `if ( !pMember )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L769) **return_statement** `return false;`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L769) **unary_expression** `!pMember`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L771) **binary_expression** `(pMember->m_dwFlags&EMCLUB_SUBMASTER_NOTICE)!=NULL`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L771) **binary_expression** `pMember->m_dwFlags&EMCLUB_SUBMASTER_NOTICE`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L771) **return_statement** `return (pMember->m_dwFlags&EMCLUB_SUBMASTER_NOTICE)!=NULL;`


### GLCLUB::IsMemberFlgCDCertify — [L774–811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L774-L811)

`bool GLCLUB::IsMemberFlgCDCertify ( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L777) **call_expression** `GetMember ( dwCharID )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L777) **init_declarator** `* pMember = GetMember ( dwCharID )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L778) **if_statement** `if ( !pMember )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L778) **return_statement** `return false;`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L778) **unary_expression** `!pMember`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L781) **call_expression** `IsAlliance()`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L781) **if_statement** `if ( IsAlliance() )`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L784) **call_expression** `IsChief()`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L784) **if_statement** `if ( IsChief() )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L786) **binary_expression** `m_dwCDCertifior==0`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L786) **binary_expression** `m_dwCDCertifior==0 && IsMaster(dwCharID)`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L786) **call_expression** `IsMaster(dwCharID)`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L786) **if_statement** `if ( m_dwCDCertifior==0 && IsMaster(dwCharID) )`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L788) **return_statement** `return true;`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L792) **binary_expression** `m_dwCDCertifior==dwCharID`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L792) **return_statement** `return m_dwCDCertifior==dwCharID;`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L799) **binary_expression** `m_dwCDCertifior==0`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L799) **binary_expression** `m_dwCDCertifior==0 && IsMaster(dwCharID)`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L799) **call_expression** `IsMaster(dwCharID)`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L799) **if_statement** `if ( m_dwCDCertifior==0 && IsMaster(dwCharID) )`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L801) **return_statement** `return true;`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L806) **binary_expression** `m_dwCDCertifior==dwCharID`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L806) **return_statement** `return m_dwCDCertifior==dwCharID;`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L810) **return_statement** `return false;`


### GLCLUB::IsMemberFlgMarkChange — [L813–821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L813-L821)

`bool GLCLUB::IsMemberFlgMarkChange ( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L815) **call_expression** `IsMaster(dwCharID)`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L815) **if_statement** `if ( IsMaster(dwCharID) )`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L815) **return_statement** `return true;`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L817) **call_expression** `GetMember ( dwCharID )`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L817) **init_declarator** `* pMember = GetMember ( dwCharID )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L818) **if_statement** `if ( !pMember )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L818) **return_statement** `return false;`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L818) **unary_expression** `!pMember`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L820) **binary_expression** `(pMember->m_dwFlags&EMCLUB_SUBMASTER_MARK)!=NULL`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L820) **binary_expression** `pMember->m_dwFlags&EMCLUB_SUBMASTER_MARK`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L820) **return_statement** `return (pMember->m_dwFlags&EMCLUB_SUBMASTER_MARK)!=NULL;`


### GLCLUB::IsMemberFlgCDM — [L823–831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L823-L831)

`bool GLCLUB::IsMemberFlgCDM ( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L825) **call_expression** `IsMaster(dwCharID)`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L825) **if_statement** `if ( IsMaster(dwCharID) )`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L825) **return_statement** `return true;`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L827) **call_expression** `GetMember ( dwCharID )`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L827) **init_declarator** `* pMember = GetMember ( dwCharID )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L828) **if_statement** `if ( !pMember )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L828) **return_statement** `return false;`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L828) **unary_expression** `!pMember`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L830) **binary_expression** `(pMember->m_dwFlags&EMCLUB_SUBMASTER_CDM)!=NULL`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L830) **binary_expression** `pMember->m_dwFlags&EMCLUB_SUBMASTER_CDM`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L830) **return_statement** `return (pMember->m_dwFlags&EMCLUB_SUBMASTER_CDM)!=NULL;`


### GLCLUB::EnableCDMFlag — [L833–840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L833-L840)

`bool GLCLUB::EnableCDMFlag( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L835) **call_expression** `IsMemberFlgCDM ( dwCharID )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L835) **if_statement** `if ( IsMemberFlgCDM ( dwCharID ) )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L835) **return_statement** `return true;`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L837) **binary_expression** `m_listCDMMembers.size() < GLCONST_CHAR::dwCLUB_DEATHMATCH_MEM`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L837) **call_expression** `m_listCDMMembers.size()`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L837) **if_statement** `if ( m_listCDMMembers.size() < GLCONST_CHAR::dwCLUB_DEATHMATCH_MEM )`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L837) **return_statement** `return true;`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L839) **return_statement** `return false;`


### GLCLUB::CLEARCONFT — [L842–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L842-L850)

`void GLCLUB::CLEARCONFT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L844) **assignment_expression** `m_dwconftCLUB = CLUB_NULL`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L845) **assignment_expression** `m_fconftTIMER = 0`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L846) **call_expression** `m_conftOPT.RESET()`
