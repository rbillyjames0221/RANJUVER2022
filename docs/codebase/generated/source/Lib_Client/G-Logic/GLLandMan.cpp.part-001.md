# RanSource/Lib_Client/G-Logic/GLLandMan.cpp — part 1

[Back to file index](GLLandMan.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2) `process.h` — external/unresolved
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3) `./GLLandMan.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L4) `./GLItemMan.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L5) `./GLItemLMT.h` — relative-casefold: [RanSource/Lib_Client/G-Logic/GLITEMLMT.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L6) `./GLChar.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L7) `./GLGaeaServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L8) `./stl_Func.h` — relative-exact: [RanSource/Lib_Client/G-Logic/stl_Func.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/stl_Func.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L9) `../DBActionLogic.h` — relative-casefold: [RanSource/Lib_Client/DbActionLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L11) `../../Lib_ClientUI/Interface/GameTextControl.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/GameTextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GameTextControl.h)


## Types, fields, declarations, enumerators and macros
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L14-L15) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L13) `#ifdef _DEBUG`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L14) `#define new DEBUG_NEW`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L15) `#endif`


## Function list
- [L17–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L17-L70) `GLLandMan::GLLandMan (void) : m_bInit(NULL), m_vMax(0,0,0), m_vMin(0,0,0), m_dwClubMapID(0), m_pGuidance(NULL), m_bGuidBattleMap(false), m_bGuidBattleMapHall(false), m_dwGuidClubID(CLUB_NULL), m_fCommissionRate(0.0f), m_bClubDeathMatchMap(false), m_bClubDeathMatchMapHall(false), m_bServerStop(false), m_dwOldWeather(NULL), m_pNaviMesh(NULL), m_pd3dDevice(NULL), m_fInstantMapDeleteTime(0.0f), m_fElapsedLimitTime(0.0f), m_nLastSendRemainTime(0), m_bEmulator(false), m_bClubWarLock(false), /*clubwar map lock, Juver, 2017/06/27 */ m_bPVPTyrannyMap(false), /*pvp tyranny, Juver, 2017/08/25 */ m_bPVPSchoolWarsMap(false), /*school wars, Juver, 2018/01/19 */ m_bPVPCaptureTheFlagMap(false) /*pvp capture the flag, Juver, 2018/01/24 */` → [`GLLandMan`](../../../symbols/39.md#sym-39becaf90855595cecb8b44f8fd7a92280bd45ef)
- [L72–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L72-L75) `GLLandMan::~GLLandMan (void)` → [`~GLLandMan`](../../../symbols/da.md#sym-da9780a0f7ab1a0fc9e3a1353a4f7750249153e7)
- [L77–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L77-L127) `void GLLandMan::ResetLandMan()` → [`ResetLandMan`](../../../symbols/13.md#sym-1360ed9fefc8652497d935f5ccb21bea741e1755)
- [L129–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L129-L133) `void GLLandMan::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L172–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L172-L193) `HRESULT GLLandMan::ReSetMap ()` → [`ReSetMap`](../../../symbols/d2.md#sym-d28478db50aad57944994563400913f606afdba6)
- [L195–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L195-L212) `HRESULT GLLandMan::SetMap ()` → [`SetMap`](../../../symbols/a2.md#sym-a20f025eb9fd67c48dced2dcd111fa619e7ca176)
- [L214–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L214-L239) `HRESULT GLLandMan::CreateLandTree ()` → [`CreateLandTree`](../../../symbols/88.md#sym-88ac3186426c86a01a2c08abb2875406815f61ca)
- [L241–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L241-L284) `BOOL GLLandMan::RequestGenItemFieldFB ( GLMSG::SNET_REQ_GENITEM_FLD_FB * pNetMsg )` → [`RequestGenItemFieldFB`](../../../symbols/21.md#sym-21b495c29d995f266b78e90ef8845384ba0860fa)
- [L286–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L286-L292) `void GLLandMan::ADD_GROUPMEMBER ( const std::string strGroupName, const DWORD dwGlobID )` → [`ADD_GROUPMEMBER`](../../../symbols/14.md#sym-143a063ad029bb8c424a605186b375ec72d5e6be)
- [L294–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L294-L300) `void GLLandMan::DEL_GROUPMEMBER ( const std::string strGroupName, const DWORD dwGlobID )` → [`DEL_GROUPMEMBER`](../../../symbols/23.md#sym-23c610692156d9953a9b267aa9ea94ec87802afd)
- [L302–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L302-L305) `SETGROUPMEM GLLandMan::GET_GROUPMEMBER ( const std::string strGroupName )` → [`GET_GROUPMEMBER`](../../../symbols/10.md#sym-10323f311a2937dde94707bb1e7be6c135661524)
- [L307–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L307-L310) `BOOL GLLandMan::IS_GROUPMEMBER ( const std::string strGroupName, const DWORD dwGlobID )` → [`IS_GROUPMEMBER`](../../../symbols/70.md#sym-70793c3dbc074f90f11a6827c5a4ab6c76c2df8e)
- [L312–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L312-L315) `void GLLandMan::ADD_GROUPLEADER ( const std::string strGroupName, const DWORD dwGlobID )` → [`ADD_GROUPLEADER`](../../../symbols/f3.md#sym-f3c536b06d7d9bd1d70a98cf64004c156a144553)
- [L318–321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L318-L321) `void GLLandMan::DEL_GROUPLEADER ( const std::string strGroupName )` → [`DEL_GROUPLEADER`](../../../symbols/ae.md#sym-ae41605cebcc3c51ea9ff2e3318cadb5748813b2)
- [L324–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L324-L333) `PGLCROW GLLandMan::GET_GROUPLEADER( const std::string strGroupName )` → [`GET_GROUPLEADER`](../../../symbols/60.md#sym-60de6cd7730265b294f78564e3b42ccb6813f9ca)
- [L335–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L335-L341) `STARGETID GLLandMan::GET_GROUPTARGET ( const std::string strGroupName )` → [`GET_GROUPTARGET`](../../../symbols/ae.md#sym-ae4ec5a3cc51032fbd38404365ee8cae03f8adb6)
- [L342–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L342-L349) `void GLLandMan::SET_GROUPTARGET ( const std::string strGroupName, const STARGETID sTargetID )` → [`SET_GROUPTARGET`](../../../symbols/88.md#sym-8830a585452c8be0bf6a72a032c68522d5de862d)
- [L351–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L351-L408) `BOOL GLLandMan::DropGenItem ( D3DXVECTOR3 &vPos, const SNATIVEID &sNID, EMITEMGEN emGENTYPE, EMGROUP emGroup, DWORD dwHoldGID )` → [`DropGenItem`](../../../symbols/3e.md#sym-3e6846905627ae4ac123607dd6cced72790841bc)
- [L410–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L410-L456) `BOOL GLLandMan::DropItem ( D3DXVECTOR3 &vPos, SITEMCUSTOM *pItemCustom, EMGROUP emGroup, DWORD dwHoldGID, BOOL bMobGen )` → [`DropItem`](../../../symbols/06.md#sym-064fba9964dc509761edc40dfa22125dd30f94cc)
- [L458–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L458-L501) `BOOL GLLandMan::DropMoney(D3DXVECTOR3 &vPos, LONGLONG lnAmount, bool bDropMonster /* = FALSE */, EMGROUP emGroup/* =EMGROUP_ONE */, DWORD dwHoldGID/* =GAEAID_NULL */)` → [`DropMoney`](../../../symbols/53.md#sym-5380b0ede73e59f2b4ab410f8f056329ce4085c4)
- [L503–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L503-L621) `DWORD GLLandMan::DropCrow ( GLMobSchedule *pMobSch )` → [`DropCrow`](../../../symbols/6d.md#sym-6d97c900471506bdc559369f1c2ec612dcf265a0)
- [L623–735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L623-L735) `DWORD GLLandMan::DropCrow ( GLMobSchedule *pMobSch, SNATIVEID sNID, FLOAT fPosX, FLOAT fPosY, FLOAT fScale )` → [`DropCrow`](../../../symbols/6d.md#sym-6d97c900471506bdc559369f1c2ec612dcf265a0)
- [L737–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L737-L860) `DWORD GLLandMan::DropCrow ( SNATIVEID sNID, float fPosX, float fPosY )` → [`DropCrow`](../../../symbols/6d.md#sym-6d97c900471506bdc559369f1c2ec612dcf265a0)
- [L862–868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L862-L868) `DWORD GLLandMan::DropCrow ( SNATIVEID sNID, WORD wPosX, WORD wPosY )` → [`DropCrow`](../../../symbols/6d.md#sym-6d97c900471506bdc559369f1c2ec612dcf265a0)
- [L870–924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L870-L924) `DWORD GLLandMan::DropMaterial ( GLMobSchedule *pMobSch )` → [`DropMaterial`](../../../symbols/98.md#sym-9871ce6e3b3f2291378c003d899ece03b8132707)
- [L926–986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L926-L986) `DWORD GLLandMan::DropMaterial ( SNATIVEID sNID, float fPosX, float fPosY )` → [`DropMaterial`](../../../symbols/98.md#sym-9871ce6e3b3f2291378c003d899ece03b8132707)
- [L988–994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L988-L994) `DWORD GLLandMan::DropMaterial ( SNATIVEID sNID, WORD wPosX, WORD wPosY )` → [`DropMaterial`](../../../symbols/98.md#sym-9871ce6e3b3f2291378c003d899ece03b8132707)
- [L996–1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L996-L1043) `BOOL GLLandMan::DropOutItem ( DWORD dwGlobID )` → [`DropOutItem`](../../../symbols/26.md#sym-26824d3f9d4ba140144164934f378b51bffd6fae)
- [L1045–1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1045-L1073) `BOOL GLLandMan::DropOutMoney ( DWORD dwGlobID )` → [`DropOutMoney`](../../../symbols/73.md#sym-735da7648df3a5b77796208fa9be052ea407ca30)
- [L1075–1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1075-L1160) `BOOL GLLandMan::DropOutCrow ( DWORD dwGlobID )` → [`DropOutCrow`](../../../symbols/b4.md#sym-b48daedc1cc45a85589c2e78d6e7ce69eb3e504c)
- [L1162–1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1162-L1224) `BOOL GLLandMan::DropOutMaterial ( DWORD dwGlobID )` → [`DropOutMaterial`](../../../symbols/f5.md#sym-f5deadf0324cc307c7e96d173174eebbec3f5b61)
- [L1226–1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1226-L1263) `BOOL GLLandMan::MoveCrow ( DWORD dwGlobID, const D3DXVECTOR3 &vPos )` → [`MoveCrow`](../../../symbols/93.md#sym-93d7251fc44e32e626b959af353c7bdc7fe768ba)
- [L1265–1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1265-L1277) `BOOL GLLandMan::RegistPet ( PGLPETFIELD pPet )` → [`RegistPet`](../../../symbols/64.md#sym-649f403b83094bff7ce4830d7d0ee355eac7e58f)
- [L1279–1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1279-L1303) `BOOL GLLandMan::RemovePet ( PGLPETFIELD pPet )` → [`RemovePet`](../../../symbols/ae.md#sym-ae293b5a3e0f97be14acf5cff7b8655a3fcbe478)
- [L1306–1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1306-L1318) `BOOL GLLandMan::RegistSummon ( PGLSUMMONFIELD pSummon )` → [`RegistSummon`](../../../symbols/73.md#sym-732b09b65cabb03d005d336aefb6d29ec2eeecbc)
- [L1320–1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1320-L1344) `BOOL GLLandMan::RemoveSummon ( PGLSUMMONFIELD pSummon )` → [`RemoveSummon`](../../../symbols/c1.md#sym-c1266c3153c9bd69412c1c0787f683eec5f0aacb)
- [L1346–1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1346-L1358) `BOOL GLLandMan::RegistChar ( PGLCHAR pChar )` → [`RegistChar`](../../../symbols/72.md#sym-725e48bff2b75f199fdcfabcaf8d1bc8eeb8cf84)
- [L1360–1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1360-L1383) `BOOL GLLandMan::RemoveChar ( PGLCHAR pChar )` → [`RemoveChar`](../../../symbols/72.md#sym-72c8227f7f82dd96539ada6c94e7c4d9980ae699)
- [L1385–1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1385-L1415) `BOOL GLLandMan::MovePet ( DWORD dwGUID, const D3DXVECTOR3 &vPos )` → [`MovePet`](../../../symbols/63.md#sym-6336e5f69bb886154ef9a1e75889c32d6b555f5e)
- [L1417–1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1417-L1447) `BOOL GLLandMan::MoveSummon ( DWORD dwGUID, const D3DXVECTOR3 &vPos )` → [`MoveSummon`](../../../symbols/12.md#sym-12d3a2af85334a478e8d7e8d2f21fddfd146b87e)
- [L1449–1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1449-L1482) `BOOL GLLandMan::MoveChar ( DWORD dwGaeaID, const D3DXVECTOR3 &vPos )` → [`MoveChar`](../../../symbols/09.md#sym-0958bcd94eb69a9e47dab6260a6dd1cc3f47d00f)
- [L1484–1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1484-L1511) `HRESULT GLLandMan::ClearDropObj ()` → [`ClearDropObj`](../../../symbols/fa.md#sym-fa5601b6fff5b0032fa07624611fb2d98986fc1c)
- [L1513–1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1513-L1525) `HRESULT GLLandMan::ClearExptChaObj ()` → [`ClearExptChaObj`](../../../symbols/08.md#sym-08d0a883e9e630bb583d370d0088254917082c24)
- [L1527–1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1527-L1656) `PGLCHAR GLLandMan::FindEnemyChar ( const PGLCROW pFinder )` → [`FindEnemyChar`](../../../symbols/d0.md#sym-d06a8dfd347fdcfd8dd862c8b6cda630e2bfb54d)
- [L1658–1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1658-L1737) `ARRAY_CHAR* GLLandMan::DetectPC ( const D3DXVECTOR3 &vDetectPosA, const D3DXVECTOR3 &vDetectPosB, const DWORD dwMaxFind )` → [`DetectPC`](../../../symbols/73.md#sym-73759ae28a7bc543ef05eb119d0345cae4f07e1c)
- [L1739–1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1739-L1804) `ARRAY_CHAR* GLLandMan::DetectPC ( const D3DXVECTOR3 &vDetectPos, const int nRange, const DWORD dwMaxFind )` → [`DetectPC`](../../../symbols/73.md#sym-73759ae28a7bc543ef05eb119d0345cae4f07e1c)
- [L1806–1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1806-L1870) `ARRAY_CROW* GLLandMan::DetectCROW ( const D3DXVECTOR3 &vDetectPos, const int nRange, const DWORD dwMaxFind )` → [`DetectCROW`](../../../symbols/e9.md#sym-e967fd00dd751753e7719ae342373b391e626bc3)
- [L1872–1875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1872-L1875) `LANDQUADNODE* GLLandMan::FindCellNode ( int nx, int nz )` → [`FindCellNode`](../../../symbols/da.md#sym-da01684ca99128098c0a8484cca1324375819815)
- [L1877–1906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1877-L1906) `HRESULT GLLandMan::SendMsgPCViewAround ( int nX, int nZ, DWORD dwReqClientID, const LPNET_MSG_GENERIC &nmg )` → [`SendMsgPCViewAround`](../../../symbols/9d.md#sym-9d008eae57422c2adf47744dd320ac28f347d8ff)
- [L1908–1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1908-L1922) `HRESULT GLLandMan::SendMsgPC ( const LPNET_MSG_GENERIC &nmg )` → [`SendMsgPC`](../../../symbols/55.md#sym-552dd81466e8a7fc1d01a4459a81638400912ec7)
- [L1924–1965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1924-L1965) `HRESULT GLLandMan::UpdateItem ( float fTime, float fElapsedTime )` → [`UpdateItem`](../../../symbols/f7.md#sym-f7657caf39e925173e32c1693cc19774317eb575)
- [L1967–1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1967-L1985) `BOOL GLLandMan::DropSaveCommission()` → [`DropSaveCommission`](../../../symbols/5c.md#sym-5c5efe66f8d069241f47a3af251e0c5166316f26)
- [L1987–2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L1987-L2089) `HRESULT GLLandMan::UpdateCrow ( float fTime, float fElapsedTime )` → [`UpdateCrow`](../../../symbols/35.md#sym-35283eb7ec17e88b8270c740dc71d138a47f1181)
- [L2091–2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2091-L2103) `BOOL GLLandMan::IsDeleteInstantMap ( float fElapsedTime )` → [`IsDeleteInstantMap`](../../../symbols/da.md#sym-dae2c28344b3feda30e15d00a184b5a9416fcedc)
- [L2105–2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2105-L2120) `BOOL GLLandMan::IsExcessiveLimitTime()` → [`IsExcessiveLimitTime`](../../../symbols/06.md#sym-062009cfb7a250a5a96cbc14defd2011a982b2fa)
- [L2122–2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2122-L2257) `BOOL GLLandMan::MoveOutInstantMap( PGLCHAR pChar )` → [`MoveOutInstantMap`](../../../symbols/27.md#sym-2776f3c6e60255b9728dcdada92b6d0fa6c49786)
- [L2259–2384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2259-L2384) `void GLLandMan::FrameMoveInstantMap( float fElapsedTime )` → [`FrameMoveInstantMap`](../../../symbols/ea.md#sym-eae5ddabc6ac96e5b86e664baf0631267554fbbf)
- [L2386–2545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2386-L2545) `HRESULT GLLandMan::FrameMove ( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L2547–2675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2547-L2675) `void GLLandMan::UpdateWeather()` → [`UpdateWeather`](../../../symbols/c9.md#sym-c9837c36cf20c94b039632c4a7a3ac2d72c2e513)
- [L2677–2702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2677-L2702) `HRESULT GLLandMan::RendQuad ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RendQuad`](../../../symbols/86.md#sym-86e19ab5b5241b71ce97cae240bcb2a94f9661c8)
- [L2704–2752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2704-L2752) `HRESULT GLLandMan::Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L2755–2759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2755-L2759) `HRESULT GLLandMan::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L2761–2764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2761-L2764) `HRESULT GLLandMan::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L2766–2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2766-L2769) `HRESULT GLLandMan::InvalidateDeviceObjects()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L2771–2775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2771-L2775) `HRESULT GLLandMan::DeleteDeviceObjects()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L2777–2784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2777-L2784) `BOOL GLLandMan::IsCollisionNavi ( D3DXVECTOR3 &vPoint1, D3DXVECTOR3 &vPoint2, D3DXVECTOR3 &vCollision )` → [`IsCollisionNavi`](../../../symbols/a2.md#sym-a2720098c4c2cbc2d691190893bf54e5d02777a9)
- [L2786–2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2786-L2959) `void GLLandMan::DoSkillAct ( const SSKILLACT &sACT )` → [`DoSkillAct`](../../../symbols/43.md#sym-43cc2f54d09cf8402435807df29dcb11f986c825)
- [L2961–3073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L2961-L3073) `void GLLandMan::DoSkillActEx ( const SSKILLACTEX &sACTEX )` → [`DoSkillActEx`](../../../symbols/f3.md#sym-f355754c88466405d69dfad413fee6771f3925ca)
- [L3075–3140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3075-L3140) `void GLLandMan::PushPullAct( const STARGETID dwActorID, const STARGETID dwReActorID, const float fPUSH_PULL )` → [`PushPullAct`](../../../symbols/31.md#sym-318338f4a41a5e52094aec01b038669b40fc367c)
- [L3143–3199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3143-L3199) `void GLLandMan::PushAct( const STARGETID _dwActorID, const STARGETID _dwTargetID, const float _fDISTANCE )` → [`PushAct`](../../../symbols/6a.md#sym-6a8bd929f8f247b6106288d48b29a3aa9a09ead2)
- [L3202–3255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3202-L3255) `void GLLandMan::PullAct( const STARGETID _dwActorID, const STARGETID _dwTargetID, const float _fSPEED )` → [`PullAct`](../../../symbols/57.md#sym-5726478a8d80539ed143889ecccd6ecf0d59b356)
- [L3258–3311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3258-L3311) `void GLLandMan::DashAct( const STARGETID _dwActorID, const STARGETID _dwTargetID, const float _fSPEED, const WORD _wActionAnim )` → [`DashAct`](../../../symbols/4a.md#sym-4a0c9f4f8141ce008060ce12b45f9e2fa477c8fe)
- [L3313–3319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3313-L3319) `void GLLandMan::RegSkillAct ( const SSKILLACT &sACT )` → [`RegSkillAct`](../../../symbols/a5.md#sym-a5b0778cb49b242c06b344609989ffc974619ae0)
- [L3321–3327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3321-L3327) `void GLLandMan::RegSkillActEx ( const SSKILLACTEX &sACTEX )` → [`RegSkillActEx`](../../../symbols/cd.md#sym-cde3b35c5d1ca7718967f1a94725b2b58e66e570)
- [L3329–3368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3329-L3368) `void GLLandMan::UpdateSkillAct ( float fElapsedTime )` → [`UpdateSkillAct`](../../../symbols/05.md#sym-053584e63e2a3acebf10c4b607e8ed67eed55b55)
- [L3370–3392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3370-L3392) `BOOL GLLandMan::LoadMobSchManEx( const char *szFile ) // by 경대` → [`LoadMobSchManEx`](../../../symbols/aa.md#sym-aa894ac6c262aab0c4327a820d31a539271263ba)
- [L3394–3446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3394-L3446) `BOOL GLLandMan::ClearMobSchManEx() // by 경대` → [`ClearMobSchManEx`](../../../symbols/80.md#sym-807fd322d29dba7d3456cdc80f9085806c65baba)
- [L3451–3520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3451-L3520) `BOOL GLLandMan::DoGateOutPCAll ( DWORD dwExceptClubID, DWORD dwGateID )` → [`DoGateOutPCAll`](../../../symbols/c8.md#sym-c858bcc6f1fa7c21c9e8abddb4df6cf34280b72d)
- [L3522–3535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3522-L3535) `BOOL GLLandMan::DoGateOutPCAll ( DWORD dwGateID )` → [`DoGateOutPCAll`](../../../symbols/c8.md#sym-c858bcc6f1fa7c21c9e8abddb4df6cf34280b72d)
- [L3538–3552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L3538-L3552) `void GLLandMan::ResetTyrannyTower()` → [`ResetTyrannyTower`](../../../symbols/47.md#sym-47affda1ec278411daa4655debe4c386f30507e9)


### GLLandMan::GLLandMan — [L17–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L17-L70)

`GLLandMan::GLLandMan (void) : m_bInit(NULL), m_vMax(0,0,0), m_vMin(0,0,0), m_dwClubMapID(0), m_pGuidance(NULL), m_bGuidBattleMap(false), m_bGuidBattleMapHall(false), m_dwGuidClubID(CLUB_NULL), m_fCommissionRate(0.0f), m_bClubDeathMatchMap(false), m_bClubDeathMatchMapHall(false), m_bServerStop(false), m_dwOldWeather(NULL), m_pNaviMesh(NULL), m_pd3dDevice(NULL), m_fInstantMapDeleteTime(0.0f), m_fElapsedLimitTime(0.0f), m_nLastSendRemainTime(0), m_bEmulator(false), m_bClubWarLock(false), /*clubwar map lock, Juver, 2017/06/27 */ m_bPVPTyrannyMap(false), /*pvp tyranny, Juver, 2017/08/25 */ m_bPVPSchoolWarsMap(false), /*school wars, Juver, 2018/01/19 */ m_bPVPCaptureTheFlagMap(false) /*pvp capture the flag, Juver, 2018/01/24 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L51) **binary_expression** `sizeof(PITEMDROP)*MAXITEM`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L51) **call_expression** `SecureZeroMemory ( m_ItemArray, sizeof(PITEMDROP)*MAXITEM )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L51) **sizeof_expression** `sizeof(PITEMDROP)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L52) **binary_expression** `sizeof(PMONEYDROP)*MAXMONEY`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L52) **call_expression** `SecureZeroMemory ( m_MoneyArray, sizeof(PMONEYDROP)*MAXMONEY )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L52) **sizeof_expression** `sizeof(PMONEYDROP)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L53) **binary_expression** `sizeof(PGLCROW)*MAXCROW`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L53) **call_expression** `SecureZeroMemory ( m_CROWArray, sizeof(PGLCROW)*MAXCROW )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L53) **sizeof_expression** `sizeof(PGLCROW)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L54) **binary_expression** `sizeof(PGLMATERIAL)*MAXCROW`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L54) **call_expression** `SecureZeroMemory ( m_MaterialArray, sizeof(PGLMATERIAL)*MAXCROW )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L54) **sizeof_expression** `sizeof(PGLMATERIAL)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L56) **call_expression** `m_MobSchMan.SetLandMan ( this )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L58) **call_expression** `m_vTempPC.reserve(160)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L59) **call_expression** `m_vDetectPC.reserve(160)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L61) **call_expression** `m_vTempCROW.reserve(160)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L62) **call_expression** `m_vDetectCROW.reserve(160)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L67) **call_expression** `m_vecMapOldWeather.clear()`


### GLLandMan::~GLLandMan — [L72–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L72-L75)

`GLLandMan::~GLLandMan (void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L74) **call_expression** `CleanUp()`


### GLLandMan::ResetLandMan — [L77–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L77-L127)

`void GLLandMan::ResetLandMan()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L79) **assignment_expression** `m_bInit = NULL`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L81) **assignment_expression** `m_vMax = D3DXVECTOR3( 0,0,0 )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L81) **call_expression** `D3DXVECTOR3( 0,0,0 )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L82) **assignment_expression** `m_vMin = D3DXVECTOR3( 0,0,0 )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L82) **call_expression** `D3DXVECTOR3( 0,0,0 )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L84) **assignment_expression** `m_dwClubMapID = 0`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L85) **assignment_expression** `m_pGuidance = NULL`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L86) **assignment_expression** `m_bGuidBattleMap = false`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L87) **assignment_expression** `m_bGuidBattleMapHall = false`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L88) **assignment_expression** `m_dwGuidClubID = CLUB_NULL`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L89) **assignment_expression** `m_fCommissionRate = 0.0f`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L91) **assignment_expression** `m_bClubDeathMatchMap = false`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L92) **assignment_expression** `m_bClubDeathMatchMapHall = false`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L94) **assignment_expression** `m_bServerStop = false`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L96) **assignment_expression** `m_dwOldWeather = NULL`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L98) **assignment_expression** `m_pNaviMesh = NULL`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L99) **assignment_expression** `m_pd3dDevice = NULL`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L101) **assignment_expression** `m_fInstantMapDeleteTime = 0.0f`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L103) **assignment_expression** `m_fElapsedLimitTime = 0.0f`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L104) **assignment_expression** `m_nLastSendRemainTime = 0`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L106) **binary_expression** `sizeof(PITEMDROP)*MAXITEM`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L106) **call_expression** `SecureZeroMemory ( m_ItemArray, sizeof(PITEMDROP)*MAXITEM )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L106) **sizeof_expression** `sizeof(PITEMDROP)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L107) **binary_expression** `sizeof(PMONEYDROP)*MAXMONEY`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L107) **call_expression** `SecureZeroMemory ( m_MoneyArray, sizeof(PMONEYDROP)*MAXMONEY )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L107) **sizeof_expression** `sizeof(PMONEYDROP)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L108) **binary_expression** `sizeof(PGLCROW)*MAXCROW`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L108) **call_expression** `SecureZeroMemory ( m_CROWArray, sizeof(PGLCROW)*MAXCROW )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L108) **sizeof_expression** `sizeof(PGLCROW)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L109) **binary_expression** `sizeof(PGLMATERIAL)*MAXCROW`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L109) **call_expression** `SecureZeroMemory ( m_MaterialArray, sizeof(PGLMATERIAL)*MAXCROW )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L109) **sizeof_expression** `sizeof(PGLMATERIAL)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L111) **call_expression** `m_MobSchMan.SetLandMan ( this )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L113) **call_expression** `m_vTempPC.reserve(160)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L114) **call_expression** `m_vDetectPC.reserve(160)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L116) **call_expression** `m_vTempCROW.reserve(160)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L117) **call_expression** `m_vDetectCROW.reserve(160)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L118) **assignment_expression** `m_bEmulator = false`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L120) **assignment_expression** `m_bClubWarLock = false`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L121) **assignment_expression** `m_bPVPTyrannyMap = false`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L122) **assignment_expression** `m_bPVPSchoolWarsMap = false`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L123) **assignment_expression** `m_bPVPCaptureTheFlagMap = false`


### GLLandMan::CleanUp — [L129–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L129-L133)

`void GLLandMan::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L132) **call_expression** `ReSetMap ()`


### GLLandMan::ReSetMap — [L172–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L172-L193)

`HRESULT GLLandMan::ReSetMap ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L174) **assignment_expression** `m_bInit = FALSE`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L176) **call_expression** `ClearDropObj ()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L178) **call_expression** `SAFE_DELETE(m_pNaviMesh)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L179) **call_expression** `m_cLandGateMan.CleanUp ()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L180) **call_expression** `m_MobSchMan.CleanUp ()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L181) **call_expression** `m_CollisionMap.CleanUp ()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L182) **call_expression** `m_listDelGlobIDEx.clear()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L183) **call_expression** `m_listDelGlobID.clear()`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L184) **call_expression** `m_listDelGlobIDExMat.clear()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L185) **call_expression** `m_listDelGlobIDMat.clear()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L187) **call_expression** `m_FreeItemGIDs.RemoveAll()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L188) **call_expression** `m_FreeMoneyGIDs.RemoveAll()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L189) **call_expression** `m_FreeCROWGIDs.RemoveAll()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L190) **call_expression** `m_FreeMaterialGIDs.RemoveAll()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L192) **return_statement** `return S_OK;`


### GLLandMan::SetMap — [L195–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L195-L212)

`HRESULT GLLandMan::SetMap ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L199) **call_expression** `ClearDropObj ()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L201) **call_expression** `m_MobSchMan.SetLandMan ( this )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L203) **assignment_expression** `hr = CreateLandTree ()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L203) **call_expression** `CreateLandTree ()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L204) **call_expression** `FAILED(hr)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L204) **if_statement** `if ( FAILED(hr) )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L204) **return_statement** `return hr;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L208) **call_expression** `m_MobSchMan.FrameMove ( 0.0f, 0.0f )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L210) **assignment_expression** `m_bInit = TRUE`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L211) **return_statement** `return S_OK;`


### GLLandMan::CreateLandTree — [L214–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L214-L239)

`HRESULT GLLandMan::CreateLandTree ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L217) **if_statement** `if ( !m_pNaviMesh )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L217) **return_statement** `return E_FAIL;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L217) **unary_expression** `!m_pNaviMesh`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L219) **call_expression** `m_pNaviMesh->GetAABB ( m_vMax, m_vMin )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L221) **assignment_expression** `hr = m_LandTree.SetState ( m_vMax.x, m_vMax.z, m_vMin.x, m_vMin.z, m_sLevelHead.m_eDivision )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L221) **call_expression** `m_LandTree.SetState ( m_vMax.x, m_vMax.z, m_vMin.x, m_vMin.z, m_sLevelHead.m_eDivision )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L222) **call_expression** `FAILED(hr)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L222) **if_statement** `if ( FAILED(hr) )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L222) **return_statement** `return hr;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L224) **assignment_expression** `hr = m_LandTree.MakeTree ()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L224) **call_expression** `m_LandTree.MakeTree ()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L225) **call_expression** `FAILED(hr)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L225) **if_statement** `if ( FAILED(hr) )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L225) **return_statement** `return hr;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L227) **binary_expression** `sizeof(PITEMDROP)*MAXITEM`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L227) **call_expression** `SecureZeroMemory ( m_ItemArray, sizeof(PITEMDROP)*MAXITEM )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L227) **sizeof_expression** `sizeof(PITEMDROP)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L228) **binary_expression** `sizeof(PMONEYDROP)*MAXMONEY`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L228) **call_expression** `SecureZeroMemory ( m_MoneyArray, sizeof(PMONEYDROP)*MAXMONEY )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L228) **sizeof_expression** `sizeof(PMONEYDROP)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L229) **binary_expression** `sizeof(PGLCROW)*MAXCROW`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L229) **call_expression** `SecureZeroMemory ( m_CROWArray, sizeof(PGLCROW)*MAXCROW )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L229) **sizeof_expression** `sizeof(PGLCROW)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L230) **binary_expression** `sizeof(PGLMATERIAL)*MAXCROW`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L230) **call_expression** `SecureZeroMemory ( m_MaterialArray, sizeof(PGLMATERIAL)*MAXCROW )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L230) **sizeof_expression** `sizeof(PGLMATERIAL)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L233) **assignment_expression** `i=0`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L233) **binary_expression** `i<MAXITEM`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L233) **call_expression** `m_FreeItemGIDs.AddTail ( i )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L233) **for_statement** `for ( i=0; i<MAXITEM; i++ )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L233) **update_expression** `i++`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L234) **assignment_expression** `i=0`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L234) **binary_expression** `i<MAXMONEY`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L234) **call_expression** `m_FreeMoneyGIDs.AddTail ( i )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L234) **for_statement** `for ( i=0; i<MAXMONEY; i++ )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L234) **update_expression** `i++`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L235) **assignment_expression** `i=0`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L235) **binary_expression** `i<MAXCROW`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L235) **call_expression** `m_FreeCROWGIDs.AddTail ( i )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L235) **for_statement** `for ( i=0; i<MAXCROW; i++ )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L235) **update_expression** `i++`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L236) **assignment_expression** `i=0`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L236) **binary_expression** `i<MAXCROW`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L236) **call_expression** `m_FreeMaterialGIDs.AddTail ( i )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L236) **for_statement** `for ( i=0; i<MAXCROW; i++ )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L236) **update_expression** `i++`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L238) **return_statement** `return S_OK;`


### GLLandMan::RequestGenItemFieldFB — [L241–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L241-L284)

`BOOL GLLandMan::RequestGenItemFieldFB ( GLMSG::SNET_REQ_GENITEM_FLD_FB * pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L243) **init_declarator** `&sNID = pNetMsg->sNID`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L245) **call_expression** `GLItemMan::GetInstance()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L245) **call_expression** `GLItemMan::GetInstance().GetItem ( sNID )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L245) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sNID )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L246) **if_statement** `if ( !pITEM )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L246) **return_statement** `return FALSE;`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L246) **unary_expression** `!pITEM`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L250) **assignment_expression** `sITEM_NEW.sNativeID = sNID`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L251) **call_expression** `CTime::GetCurrentTime()`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L251) **init_declarator** `cTIME = CTime::GetCurrentTime()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L252) **assignment_expression** `sITEM_NEW.tBORNTIME = cTIME.GetTime()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L252) **call_expression** `cTIME.GetTime()`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L255) **assignment_expression** `sITEM_NEW.wTurnNum = pITEM->GETAPPLYNUM()`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L255) **call_expression** `pITEM->GETAPPLYNUM()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L258) **assignment_expression** `sITEM_NEW.cGenType = pNetMsg->emGENTYPE`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L259) **assignment_expression** `sITEM_NEW.cChnID = (BYTE)GLGaeaServer::GetInstance().GetServerChannel()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L259) **call_expression** `GLGaeaServer::GetInstance()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L259) **call_expression** `GLGaeaServer::GetInstance().GetServerChannel()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L259) **cast_expression** `(BYTE)GLGaeaServer::GetInstance().GetServerChannel()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L260) **assignment_expression** `sITEM_NEW.cFieldID = (BYTE)GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L260) **call_expression** `GLGaeaServer::GetInstance()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L260) **call_expression** `GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L260) **cast_expression** `(BYTE)GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L261) **assignment_expression** `sITEM_NEW.lnGenNum = pNetMsg->lnGENCOUNT`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L264) **call_expression** `GLItemMan::GetInstance()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L264) **call_expression** `GLItemMan::GetInstance().GetItem( sITEM_NEW.sNativeID )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L264) **init_declarator** `* pitem_data_check = GLItemMan::GetInstance().GetItem( sITEM_NEW.sNativeID )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L265) **binary_expression** `pitem_data_check && pitem_data_check->sBasicOp.bItemColor`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L265) **if_statement** `if ( pitem_data_check && pitem_data_check->sBasicOp.bItemColor )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L267) **assignment_expression** `sITEM_NEW.wColor1 = pitem_data_check->sBasicOp.wItemColor1`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L268) **assignment_expression** `sITEM_NEW.wColor2 = pitem_data_check->sBasicOp.wItemColor2`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L276) **call_expression** `sITEM_NEW.GENERATE_RANDOM_OPT()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L276) **if_statement** `if( sITEM_NEW.GENERATE_RANDOM_OPT() )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L278) **call_expression** `GLITEMLMT::GetInstance()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L278) **call_expression** `GLITEMLMT::GetInstance().ReqRandomItem( sITEM_NEW )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L281) **call_expression** `DropItem ( pNetMsg->vPos, &sITEM_NEW, pNetMsg->emHoldGroup, pNetMsg->dwHoldGID )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L283) **return_statement** `return TRUE;`


### GLLandMan::ADD_GROUPMEMBER — [L286–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L286-L292)

`void GLLandMan::ADD_GROUPMEMBER ( const std::string strGroupName, const DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L289) **assignment_expression** `setGroupMem = m_mapMobGroup[strGroupName]`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L290) **call_expression** `setGroupMem.insert( dwGlobID )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L291) **assignment_expression** `m_mapMobGroup[strGroupName] = setGroupMem`


### GLLandMan::DEL_GROUPMEMBER — [L294–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L294-L300)

`void GLLandMan::DEL_GROUPMEMBER ( const std::string strGroupName, const DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L297) **assignment_expression** `setGroupMem = m_mapMobGroup[strGroupName]`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L298) **call_expression** `setGroupMem.erase( setGroupMem.find(dwGlobID) )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L298) **call_expression** `setGroupMem.find(dwGlobID)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L299) **assignment_expression** `m_mapMobGroup[strGroupName] = setGroupMem`


### GLLandMan::GET_GROUPMEMBER — [L302–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L302-L305)

`SETGROUPMEM GLLandMan::GET_GROUPMEMBER ( const std::string strGroupName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L304) **return_statement** `return m_mapMobGroup[strGroupName];`


### GLLandMan::IS_GROUPMEMBER — [L307–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L307-L310)

`BOOL GLLandMan::IS_GROUPMEMBER ( const std::string strGroupName, const DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L309) **binary_expression** `m_mapMobGroup[strGroupName].find(dwGlobID) == m_mapMobGroup[strGroupName].end()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L309) **call_expression** `m_mapMobGroup[strGroupName].end()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L309) **call_expression** `m_mapMobGroup[strGroupName].find(dwGlobID)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L309) **conditional_expression** `( m_mapMobGroup[strGroupName].find(dwGlobID) == m_mapMobGroup[strGroupName].end() ) ? FALSE : TRUE`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L309) **return_statement** `return ( m_mapMobGroup[strGroupName].find(dwGlobID) == m_mapMobGroup[strGroupName].end() ) ? FALSE : TRUE;`


### GLLandMan::ADD_GROUPLEADER — [L312–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L312-L315)

`void GLLandMan::ADD_GROUPLEADER ( const std::string strGroupName, const DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L314) **assignment_expression** `m_mapGroupInfo[strGroupName].dwLeaderID = dwGlobID`


### GLLandMan::DEL_GROUPLEADER — [L318–321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L318-L321)

`void GLLandMan::DEL_GROUPLEADER ( const std::string strGroupName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L320) **assignment_expression** `m_mapGroupInfo[strGroupName].dwLeaderID = 0`


### GLLandMan::GET_GROUPLEADER — [L324–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L324-L333)

`PGLCROW GLLandMan::GET_GROUPLEADER( const std::string strGroupName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L326) **init_declarator** `dwLeaderID = m_mapGroupInfo[strGroupName].dwLeaderID`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L328) **call_expression** `IS_GROUPMEMBER( strGroupName, dwLeaderID )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L328) **if_statement** `if( !IS_GROUPMEMBER( strGroupName, dwLeaderID ) )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L328) **return_statement** `return NULL;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L328) **unary_expression** `!IS_GROUPMEMBER( strGroupName, dwLeaderID )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L329) **call_expression** `GetCrow ( dwLeaderID )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L329) **init_declarator** `pGLCrow = GetCrow ( dwLeaderID )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L330) **binary_expression** `!pGLCrow \|\| !pGLCrow->IsGroupMember()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L330) **binary_expression** `!pGLCrow \|\| !pGLCrow->IsGroupMember() \|\| !pGLCrow->IsGroupLeader()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L330) **call_expression** `pGLCrow->IsGroupLeader()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L330) **call_expression** `pGLCrow->IsGroupMember()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L330) **if_statement** `if( !pGLCrow \|\| !pGLCrow->IsGroupMember() \|\| !pGLCrow->IsGroupLeader() )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L330) **return_statement** `return NULL;`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L330) **unary_expression** `!pGLCrow`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L330) **unary_expression** `!pGLCrow->IsGroupLeader()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L330) **unary_expression** `!pGLCrow->IsGroupMember()`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L332) **return_statement** `return pGLCrow;`


### GLLandMan::GET_GROUPTARGET — [L335–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L335-L341)

`STARGETID GLLandMan::GET_GROUPTARGET ( const std::string strGroupName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L337) **call_expression** `GLGaeaServer::GetInstance()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L337) **call_expression** `GLGaeaServer::GetInstance().GetTarget ( this, m_mapGroupInfo[strGroupName].sTargetID )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L337) **init_declarator** `* pTarget = GLGaeaServer::GetInstance().GetTarget ( this, m_mapGroupInfo[strGroupName].sTargetID )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L338) **binary_expression** `!pTarget \|\| pTarget->IsAction(GLAT_FALLING)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L338) **binary_expression** `!pTarget \|\| pTarget->IsAction(GLAT_FALLING) \|\| pTarget->IsAction(GLAT_DIE)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L338) **call_expression** `m_mapGroupInfo[strGroupName].sTargetID.RESET()`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L338) **call_expression** `pTarget->IsAction(GLAT_DIE)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L338) **call_expression** `pTarget->IsAction(GLAT_FALLING)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L338) **if_statement** `if ( !pTarget \|\| pTarget->IsAction(GLAT_FALLING) \|\| pTarget->IsAction(GLAT_DIE) )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L338) **unary_expression** `!pTarget`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L340) **return_statement** `return m_mapGroupInfo[strGroupName].sTargetID;`


### GLLandMan::SET_GROUPTARGET — [L342–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L342-L349)

`void GLLandMan::SET_GROUPTARGET ( const std::string strGroupName, const STARGETID sTargetID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L344) **call_expression** `GLGaeaServer::GetInstance()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L344) **call_expression** `GLGaeaServer::GetInstance().GetTarget ( this, sTargetID )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L344) **init_declarator** `* pTarget = GLGaeaServer::GetInstance().GetTarget ( this, sTargetID )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L345) **if_statement** `if( !pTarget )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L345) **return_statement** `return;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L345) **unary_expression** `!pTarget`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L347) **assignment_expression** `m_mapGroupInfo[strGroupName].sTargetID = sTargetID`


### GLLandMan::DropGenItem — [L351–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L351-L408)

`BOOL GLLandMan::DropGenItem ( D3DXVECTOR3 &vPos, const SNATIVEID &sNID, EMITEMGEN emGENTYPE, EMGROUP emGroup, DWORD dwHoldGID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L353) **call_expression** `GLItemMan::GetInstance()`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L353) **call_expression** `GLItemMan::GetInstance().GetItem ( sNID )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L353) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sNID )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L354) **if_statement** `if ( !pITEM )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L354) **return_statement** `return FALSE;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L354) **unary_expression** `!pITEM`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L357) **call_expression** `pITEM->sBasicOp.IsEVENT()`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L357) **if_statement** `if ( pITEM->sBasicOp.IsEVENT() )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L360) **assignment_expression** `NetMsg.nCHANNEL = GLGaeaServer::GetInstance().GetServerChannel()`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L360) **call_expression** `GLGaeaServer::GetInstance()`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L360) **call_expression** `GLGaeaServer::GetInstance().GetServerChannel()`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L361) **assignment_expression** `NetMsg.sNID = sNID`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L362) **assignment_expression** `NetMsg.sMAPID = m_sMapID`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L363) **assignment_expression** `NetMsg.emGENTYPE = emGENTYPE`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L364) **assignment_expression** `NetMsg.emHoldGroup = emGroup`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L365) **assignment_expression** `NetMsg.dwHoldGID = dwHoldGID`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L366) **assignment_expression** `NetMsg.vPos = vPos`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L368) **call_expression** `GLGaeaServer::GetInstance()`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L368) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( &NetMsg )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L369) **return_statement** `return TRUE;`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L374) **assignment_expression** `sITEM_NEW.sNativeID = sNID`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L375) **call_expression** `CTime::GetCurrentTime()`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L375) **init_declarator** `cTIME = CTime::GetCurrentTime()`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L376) **assignment_expression** `sITEM_NEW.tBORNTIME = cTIME.GetTime()`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L376) **call_expression** `cTIME.GetTime()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L379) **assignment_expression** `sITEM_NEW.wTurnNum = pITEM->GETAPPLYNUM()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L379) **call_expression** `pITEM->GETAPPLYNUM()`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L382) **assignment_expression** `sITEM_NEW.cGenType = emGENTYPE`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L383) **assignment_expression** `sITEM_NEW.cChnID = (BYTE)GLGaeaServer::GetInstance().GetServerChannel()`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L383) **call_expression** `GLGaeaServer::GetInstance()`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L383) **call_expression** `GLGaeaServer::GetInstance().GetServerChannel()`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L383) **cast_expression** `(BYTE)GLGaeaServer::GetInstance().GetServerChannel()`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L384) **assignment_expression** `sITEM_NEW.cFieldID = (BYTE)GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L384) **call_expression** `GLGaeaServer::GetInstance()`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L384) **call_expression** `GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L384) **cast_expression** `(BYTE)GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L385) **assignment_expression** `sITEM_NEW.lnGenNum = GLITEMLMT::GetInstance().RegItemGen ( sNID, emGENTYPE )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L385) **call_expression** `GLITEMLMT::GetInstance()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L385) **call_expression** `GLITEMLMT::GetInstance().RegItemGen ( sNID, emGENTYPE )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L388) **call_expression** `GLItemMan::GetInstance()`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L388) **call_expression** `GLItemMan::GetInstance().GetItem( sITEM_NEW.sNativeID )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L388) **init_declarator** `* pitem_data_check = GLItemMan::GetInstance().GetItem( sITEM_NEW.sNativeID )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L389) **binary_expression** `pitem_data_check && pitem_data_check->sBasicOp.bItemColor`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L389) **if_statement** `if ( pitem_data_check && pitem_data_check->sBasicOp.bItemColor )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L391) **assignment_expression** `sITEM_NEW.wColor1 = pitem_data_check->sBasicOp.wItemColor1`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L392) **assignment_expression** `sITEM_NEW.wColor2 = pitem_data_check->sBasicOp.wItemColor2`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L400) **call_expression** `sITEM_NEW.GENERATE_RANDOM_OPT()`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L400) **if_statement** `if( sITEM_NEW.GENERATE_RANDOM_OPT() )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L402) **call_expression** `GLITEMLMT::GetInstance()`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L402) **call_expression** `GLITEMLMT::GetInstance().ReqRandomItem( sITEM_NEW )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L405) **call_expression** `DropItem ( vPos, &sITEM_NEW, emGroup, dwHoldGID, TRUE )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L407) **return_statement** `return TRUE;`


### GLLandMan::DropItem — [L410–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L410-L456)

`BOOL GLLandMan::DropItem ( D3DXVECTOR3 &vPos, SITEMCUSTOM *pItemCustom, EMGROUP emGroup, DWORD dwHoldGID, BOOL bMobGen )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L414) **call_expression** `m_LandTree.FindNode ( (int)vPos.x, (int)vPos.z )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L414) **cast_expression** `(int)vPos.x`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L414) **cast_expression** `(int)vPos.z`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L414) **init_declarator** `* pLandNode = m_LandTree.FindNode ( (int)vPos.x, (int)vPos.z )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L415) **if_statement** `if ( !pLandNode )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L415) **return_statement** `return FALSE;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L415) **unary_expression** `!pLandNode`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L417) **call_expression** `GLItemMan::GetInstance()`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L417) **call_expression** `GLItemMan::GetInstance().GetItem(pItemCustom->sNativeID)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L417) **init_declarator** `*pItem = GLItemMan::GetInstance().GetItem(pItemCustom->sNativeID)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L418) **if_statement** `if ( !pItem )`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L418) **return_statement** `return false;`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L418) **unary_expression** `!pItem`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L422) **init_declarator** `dwGlobID = -1`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L423) **call_expression** `m_FreeItemGIDs.GetHead ( dwGlobID )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L423) **if_statement** `if ( !m_FreeItemGIDs.GetHead ( dwGlobID ) )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L423) **return_statement** `return FALSE;`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L423) **unary_expression** `!m_FreeItemGIDs.GetHead ( dwGlobID )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L424) **call_expression** `m_FreeItemGIDs.DelHead ()`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L428) **call_expression** `m_ItemMemPool.New()`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L428) **init_declarator** `*pNewItem = m_ItemMemPool.New()`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L432) **assignment_expression** `pNewItem->sItemCustom = *pItemCustom`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L433) **assignment_expression** `pNewItem->vPos = vPos`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L435) **assignment_expression** `pNewItem->fAge = 0.0f`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L436) **assignment_expression** `pNewItem->emGroup = emGroup`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L437) **assignment_expression** `pNewItem->dwHoldGID = dwHoldGID`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L441) **assignment_expression** `pNewItem->sMapID = m_sMapID`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L442) **assignment_expression** `pNewItem->dwGlobID = dwGlobID`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L443) **assignment_expression** `pNewItem->dwCeID = pLandNode->dwCID`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L447) **assignment_expression** `m_ItemArray[dwGlobID] = pNewItem`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L448) **assignment_expression** `pNewItem->pGlobList = m_GlobItemList.ADDHEAD ( pNewItem )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L448) **call_expression** `m_GlobItemList.ADDHEAD ( pNewItem )`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L450) **assignment_expression** `pNewItem->pQuadNode = pLandNode`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L451) **assignment_expression** `pNewItem->pCellList = pLandNode->pData->m_ItemList.ADDHEAD ( pNewItem )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L451) **call_expression** `pLandNode->pData->m_ItemList.ADDHEAD ( pNewItem )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L453) **assignment_expression** `pNewItem->bMobGen = bMobGen`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L455) **return_statement** `return TRUE;`


### GLLandMan::DropMoney — [L458–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L458-L501)

`BOOL GLLandMan::DropMoney(D3DXVECTOR3 &vPos, LONGLONG lnAmount, bool bDropMonster /* = FALSE */, EMGROUP emGroup/* =EMGROUP_ONE */, DWORD dwHoldGID/* =GAEAID_NULL */)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L463) **call_expression** `m_LandTree.FindNode ( (int)vPos.x, (int)vPos.z )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L463) **cast_expression** `(int)vPos.x`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L463) **cast_expression** `(int)vPos.z`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L463) **init_declarator** `* pLandNode = m_LandTree.FindNode ( (int)vPos.x, (int)vPos.z )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L464) **if_statement** `if ( !pLandNode )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L464) **return_statement** `return FALSE;`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L464) **unary_expression** `!pLandNode`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L468) **init_declarator** `dwGlobID = -1`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L469) **call_expression** `m_FreeMoneyGIDs.GetHead ( dwGlobID )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L469) **if_statement** `if ( !m_FreeMoneyGIDs.GetHead ( dwGlobID ) )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L469) **return_statement** `return FALSE;`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L469) **unary_expression** `!m_FreeMoneyGIDs.GetHead ( dwGlobID )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L470) **call_expression** `m_FreeMoneyGIDs.DelHead ()`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L474) **call_expression** `m_MoneyMemPool.New()`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L474) **init_declarator** `*pNewMoney = m_MoneyMemPool.New()`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L478) **assignment_expression** `pNewMoney->fAge = 0.0f`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L479) **assignment_expression** `pNewMoney->vPos = vPos`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L480) **assignment_expression** `pNewMoney->lnAmount = lnAmount`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L481) **assignment_expression** `pNewMoney->emGroup = emGroup`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L482) **assignment_expression** `pNewMoney->dwHoldGID = dwHoldGID`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L486) **assignment_expression** `pNewMoney->sMapID = m_sMapID`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L487) **assignment_expression** `pNewMoney->dwGlobID = dwGlobID`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L488) **assignment_expression** `pNewMoney->dwCeID = pLandNode->dwCID`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L490) **assignment_expression** `pNewMoney->bDropMonster = bDropMonster`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L494) **assignment_expression** `m_MoneyArray[dwGlobID] = pNewMoney`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L495) **assignment_expression** `pNewMoney->pGlobList = m_GlobMoneyList.ADDHEAD ( pNewMoney )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L495) **call_expression** `m_GlobMoneyList.ADDHEAD ( pNewMoney )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L497) **assignment_expression** `pNewMoney->pQuadNode = pLandNode`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L498) **assignment_expression** `pNewMoney->pCellList = pLandNode->pData->m_MoneyList.ADDHEAD ( pNewMoney )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L498) **call_expression** `pLandNode->pData->m_MoneyList.ADDHEAD ( pNewMoney )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L500) **return_statement** `return TRUE;`


### GLLandMan::DropCrow — [L503–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L503-L621)

`DWORD GLLandMan::DropCrow ( GLMobSchedule *pMobSch )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L507) **init_declarator** `vPos = pMobSch->m_pAffineParts->vTrans`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L508) **if_statement** `if ( pMobSch->m_bRendGenPos )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L510) **assignment_expression** `vPos = pMobSch->GetRendGenPos()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L510) **call_expression** `pMobSch->GetRendGenPos()`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L513) **init_declarator** `sNativeID = pMobSch->m_CrowID`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L517) **call_expression** `m_LandTree.FindNode ( (int)vPos.x, (int)vPos.z )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L517) **cast_expression** `(int)vPos.x`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L517) **cast_expression** `(int)vPos.z`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L517) **init_declarator** `* pLandNode = m_LandTree.FindNode ( (int)vPos.x, (int)vPos.z )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L518) **if_statement** `if ( !pLandNode )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L518) **return_statement** `return UINT_MAX;`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L518) **unary_expression** `!pLandNode`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L522) **init_declarator** `dwGlobID = -1`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L523) **call_expression** `m_FreeCROWGIDs.GetHead ( dwGlobID )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L523) **if_statement** `if ( !m_FreeCROWGIDs.GetHead ( dwGlobID ) )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L523) **return_statement** `return UINT_MAX;`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L523) **unary_expression** `!m_FreeCROWGIDs.GetHead ( dwGlobID )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L524) **call_expression** `m_FreeCROWGIDs.DelHead ()`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L528) **call_expression** `GLGaeaServer::GetInstance()`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L528) **call_expression** `GLGaeaServer::GetInstance().NEW_CROW()`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L528) **init_declarator** `pNewCrow = GLGaeaServer::GetInstance().NEW_CROW()`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L531) **assignment_expression** `hr = pNewCrow->CreateCrow ( pMobSch, this, sNativeID, m_pd3dDevice, &vPos )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L531) **call_expression** `pNewCrow->CreateCrow ( pMobSch, this, sNativeID, m_pd3dDevice, &vPos )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L532) **call_expression** `FAILED(hr)`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L532) **if_statement** `if ( FAILED(hr) )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L534) **call_expression** `m_FreeCROWGIDs.AddTail ( dwGlobID )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L535) **call_expression** `GLGaeaServer::GetInstance()`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L535) **call_expression** `GLGaeaServer::GetInstance().RELEASE_CROW ( pNewCrow )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L538) **return_statement** `return UINT_MAX;`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L543) **assignment_expression** `pNewCrow->m_sMapID = m_sMapID`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L544) **assignment_expression** `pNewCrow->m_dwGlobID = dwGlobID`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L545) **assignment_expression** `pNewCrow->m_dwCeID = pLandNode->dwCID`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L549) **assignment_expression** `m_CROWArray[dwGlobID] = pNewCrow`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L552) **binary_expression** `pNewCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_BOSS`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L552) **if_statement** `if ( pNewCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_BOSS )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L554) **assignment_expression** `pNewCrow->m_pGlobNode = m_GlobBOSSCROWList.ADDHEAD ( pNewCrow )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L554) **call_expression** `m_GlobBOSSCROWList.ADDHEAD ( pNewCrow )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L558) **assignment_expression** `pNewCrow->m_pGlobNode = m_GlobCROWList.ADDHEAD ( pNewCrow )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L558) **call_expression** `m_GlobCROWList.ADDHEAD ( pNewCrow )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L561) **assignment_expression** `pNewCrow->m_pQuadNode = pLandNode`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L562) **assignment_expression** `pNewCrow->m_pCellNode = pLandNode->pData->m_CROWList.ADDHEAD ( pNewCrow )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L562) **call_expression** `pLandNode->pData->m_CROWList.ADDHEAD ( pNewCrow )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L566) **binary_expression** `pNewCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_KNOCK`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L566) **if_statement** `if ( pNewCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_KNOCK )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L568) **call_expression** `GLGaeaServer::GetInstance()`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L568) **call_expression** `GLGaeaServer::GetInstance().GetMapName ( m_sMapID )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L568) **init_declarator** `*szMAP_NAME = GLGaeaServer::GetInstance().GetMapName ( m_sMapID )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L569) **if_statement** `if ( szMAP_NAME )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L580) **assignment_expression** `NetMsgCrowKnock.nidBossID = sNativeID`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L581) **assignment_expression** `NetMsgCrowKnock.nidMapID = m_sMapID`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L584) **call_expression** `GLGaeaServer::GetInstance()`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L584) **call_expression** `GLGaeaServer::GetInstance().SENDTOALLCLIENT ( &NetMsgCrowKnock )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L589) **binary_expression** `pNewCrow->m_pCrowData->m_dwNotice& EMCROW_NOTICE_RESPAWN`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L589) **if_statement** `if ( pNewCrow->m_pCrowData->m_dwNotice& EMCROW_NOTICE_RESPAWN \|\| pNewCrow->m_pCrowData->m_dwNotice&EMCROW_NOTICE_RESPAWN2 )`
- [L589–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L589-L590) **binary_expression** `pNewCrow->m_pCrowData->m_dwNotice& EMCROW_NOTICE_RESPAWN \|\| pNewCrow->m_pCrowData->m_dwNotice&EMCROW_NOTICE_RESPAWN2`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L590) **binary_expression** `pNewCrow->m_pCrowData->m_dwNotice&EMCROW_NOTICE_RESPAWN2`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L592) **call_expression** `GLGaeaServer::GetInstance()`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L592) **call_expression** `GLGaeaServer::GetInstance().GetMapName ( m_sMapID )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L592) **init_declarator** `*szMAP_NAME = GLGaeaServer::GetInstance().GetMapName ( m_sMapID )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L593) **if_statement** `if ( szMAP_NAME )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L597) **call_expression** `strKey.Format ( "<string>", pNewCrow->m_pCrowData->sNativeID.wMainID, pNewCrow->m_pCrowData->sNativeID.wSubID )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L598) **call_expression** `ID2SERVERTEXT(strKey.GetString())`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L598) **call_expression** `pNewCrow->m_pCrowData->GetName()`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L598) **call_expression** `strKey.GetString()`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L598) **call_expression** `strTEXT.Format ( ID2SERVERTEXT(strKey.GetString()), pNewCrow->m_pCrowData->GetName(), szMAP_NAME )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L601) **call_expression** `NetMsg.SETTEXT ( strTEXT.GetString() )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L601) **call_expression** `strTEXT.GetString()`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L604) **call_expression** `GLGaeaServer::GetInstance()`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L604) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( &NetMsg )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L610) **call_expression** `pNewCrow->IsGroupMember()`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L610) **if_statement** `if ( pNewCrow->IsGroupMember() )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L612) **call_expression** `ADD_GROUPMEMBER( pNewCrow->GetGroupName(), dwGlobID )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L612) **call_expression** `pNewCrow->GetGroupName()`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L613) **call_expression** `pNewCrow->IsGroupLeader()`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L613) **if_statement** `if( pNewCrow->IsGroupLeader() )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L615) **call_expression** `ADD_GROUPLEADER( pNewCrow->GetGroupName(), dwGlobID )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L615) **call_expression** `pNewCrow->GetGroupName()`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L620) **return_statement** `return dwGlobID;`


### GLLandMan::DropCrow — [L623–735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L623-L735)

`DWORD GLLandMan::DropCrow ( GLMobSchedule *pMobSch, SNATIVEID sNID, FLOAT fPosX, FLOAT fPosY, FLOAT fScale )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L628) **assignment_expression** `vPos.x = fPosX`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L629) **assignment_expression** `vPos.z = fPosY`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L633) **call_expression** `m_LandTree.FindNode ( vPos.x, vPos.z )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L633) **init_declarator** `* pLandNode = m_LandTree.FindNode ( vPos.x, vPos.z )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L634) **if_statement** `if ( !pLandNode )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L634) **return_statement** `return UINT_MAX;`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L634) **unary_expression** `!pLandNode`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L638) **init_declarator** `dwGlobID = -1`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L639) **call_expression** `m_FreeCROWGIDs.GetHead ( dwGlobID )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L639) **if_statement** `if ( !m_FreeCROWGIDs.GetHead ( dwGlobID ) )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L639) **return_statement** `return UINT_MAX;`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L639) **unary_expression** `!m_FreeCROWGIDs.GetHead ( dwGlobID )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L640) **call_expression** `m_FreeCROWGIDs.DelHead ()`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L644) **call_expression** `GLGaeaServer::GetInstance()`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L644) **call_expression** `GLGaeaServer::GetInstance().NEW_CROW()`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L644) **init_declarator** `pNewCrow = GLGaeaServer::GetInstance().NEW_CROW()`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L647) **assignment_expression** `hr = pNewCrow->CreateCrow ( pMobSch, this, sNID, m_pd3dDevice, &vPos, fScale )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L647) **call_expression** `pNewCrow->CreateCrow ( pMobSch, this, sNID, m_pd3dDevice, &vPos, fScale )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L648) **call_expression** `FAILED(hr)`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L648) **if_statement** `if ( FAILED(hr) )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L650) **call_expression** `m_FreeCROWGIDs.AddTail ( dwGlobID )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L651) **call_expression** `GLGaeaServer::GetInstance()`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L651) **call_expression** `GLGaeaServer::GetInstance().RELEASE_CROW ( pNewCrow )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L654) **return_statement** `return UINT_MAX;`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L659) **assignment_expression** `pNewCrow->m_sMapID = m_sMapID`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L660) **assignment_expression** `pNewCrow->m_dwGlobID = dwGlobID`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L661) **assignment_expression** `pNewCrow->m_dwCeID = pLandNode->dwCID`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L665) **assignment_expression** `m_CROWArray[dwGlobID] = pNewCrow`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L668) **binary_expression** `pNewCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_BOSS`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L668) **if_statement** `if ( pNewCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_BOSS )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L670) **assignment_expression** `pNewCrow->m_pGlobNode = m_GlobBOSSCROWList.ADDHEAD ( pNewCrow )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L670) **call_expression** `m_GlobBOSSCROWList.ADDHEAD ( pNewCrow )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L674) **assignment_expression** `pNewCrow->m_pGlobNode = m_GlobCROWList.ADDHEAD ( pNewCrow )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L674) **call_expression** `m_GlobCROWList.ADDHEAD ( pNewCrow )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L677) **assignment_expression** `pNewCrow->m_pQuadNode = pLandNode`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L678) **assignment_expression** `pNewCrow->m_pCellNode = pLandNode->pData->m_CROWList.ADDHEAD ( pNewCrow )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L678) **call_expression** `pLandNode->pData->m_CROWList.ADDHEAD ( pNewCrow )`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L682) **binary_expression** `pNewCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_KNOCK`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L682) **if_statement** `if ( pNewCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_KNOCK )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L684) **call_expression** `GLGaeaServer::GetInstance()`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L684) **call_expression** `GLGaeaServer::GetInstance().GetMapName ( m_sMapID )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L684) **init_declarator** `*szMAP_NAME = GLGaeaServer::GetInstance().GetMapName ( m_sMapID )`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L685) **if_statement** `if ( szMAP_NAME )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L696) **assignment_expression** `NetMsgCrowKnock.nidBossID = sNID`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L697) **assignment_expression** `NetMsgCrowKnock.nidMapID = m_sMapID`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L700) **call_expression** `GLGaeaServer::GetInstance()`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L700) **call_expression** `GLGaeaServer::GetInstance().SENDTOALLCLIENT ( &NetMsgCrowKnock )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L705) **binary_expression** `pNewCrow->m_pCrowData->m_dwNotice& EMCROW_NOTICE_RESPAWN`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L705) **if_statement** `if ( pNewCrow->m_pCrowData->m_dwNotice& EMCROW_NOTICE_RESPAWN \|\| pNewCrow->m_pCrowData->m_dwNotice&EMCROW_NOTICE_RESPAWN2 )`
- [L705–706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L705-L706) **binary_expression** `pNewCrow->m_pCrowData->m_dwNotice& EMCROW_NOTICE_RESPAWN \|\| pNewCrow->m_pCrowData->m_dwNotice&EMCROW_NOTICE_RESPAWN2`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L706) **binary_expression** `pNewCrow->m_pCrowData->m_dwNotice&EMCROW_NOTICE_RESPAWN2`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L708) **call_expression** `GLGaeaServer::GetInstance()`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L708) **call_expression** `GLGaeaServer::GetInstance().GetMapName ( m_sMapID )`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L708) **init_declarator** `*szMAP_NAME = GLGaeaServer::GetInstance().GetMapName ( m_sMapID )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L709) **if_statement** `if ( szMAP_NAME )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L713) **call_expression** `strKey.Format ( "<string>", pNewCrow->m_pCrowData->sNativeID.wMainID, pNewCrow->m_pCrowData->sNativeID.wSubID )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L714) **call_expression** `ID2SERVERTEXT(strKey.GetString())`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L714) **call_expression** `pNewCrow->m_pCrowData->GetName()`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L714) **call_expression** `strKey.GetString()`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L714) **call_expression** `strTEXT.Format ( ID2SERVERTEXT(strKey.GetString()), pNewCrow->m_pCrowData->GetName(), szMAP_NAME )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L717) **call_expression** `NetMsg.SETTEXT ( strTEXT.GetString() )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L717) **call_expression** `strTEXT.GetString()`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L720) **call_expression** `GLGaeaServer::GetInstance()`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L720) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( &NetMsg )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L725) **call_expression** `pNewCrow->IsGroupMember()`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L725) **if_statement** `if ( pNewCrow->IsGroupMember() )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L727) **call_expression** `ADD_GROUPMEMBER( pNewCrow->GetGroupName(), dwGlobID )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L727) **call_expression** `pNewCrow->GetGroupName()`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L728) **call_expression** `pNewCrow->IsGroupLeader()`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L728) **if_statement** `if( pNewCrow->IsGroupLeader() )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L730) **call_expression** `ADD_GROUPLEADER( pNewCrow->GetGroupName(), dwGlobID )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L730) **call_expression** `pNewCrow->GetGroupName()`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L734) **return_statement** `return dwGlobID;`


### GLLandMan::DropCrow — [L737–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L737-L860)

`DWORD GLLandMan::DropCrow ( SNATIVEID sNID, float fPosX, float fPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L741) **init_declarator** `vPos(fPosX,0,fPosY)`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L755) **call_expression** `m_LandTree.FindNode ( (int)fPosX, (int)fPosY )`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L755) **cast_expression** `(int)fPosX`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L755) **cast_expression** `(int)fPosY`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L755) **init_declarator** `* pLandNode = m_LandTree.FindNode ( (int)fPosX, (int)fPosY )`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L756) **if_statement** `if ( !pLandNode )`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L756) **return_statement** `return UINT_MAX;`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L756) **unary_expression** `!pLandNode`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L760) **init_declarator** `dwGlobID = -1`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L761) **call_expression** `m_FreeCROWGIDs.GetHead ( dwGlobID )`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L761) **if_statement** `if ( !m_FreeCROWGIDs.GetHead ( dwGlobID ) )`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L761) **return_statement** `return UINT_MAX;`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L761) **unary_expression** `!m_FreeCROWGIDs.GetHead ( dwGlobID )`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L762) **call_expression** `m_FreeCROWGIDs.DelHead ()`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L766) **call_expression** `GLGaeaServer::GetInstance()`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L766) **call_expression** `GLGaeaServer::GetInstance().NEW_CROW()`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L766) **init_declarator** `pNewCrow = GLGaeaServer::GetInstance().NEW_CROW()`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L769) **assignment_expression** `hr = pNewCrow->CreateCrow ( NULL, this, sNID, m_pd3dDevice, &vPos )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L769) **call_expression** `pNewCrow->CreateCrow ( NULL, this, sNID, m_pd3dDevice, &vPos )`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L770) **call_expression** `FAILED(hr)`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L770) **if_statement** `if ( FAILED(hr) )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L772) **call_expression** `m_FreeCROWGIDs.AddTail ( dwGlobID )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L773) **call_expression** `GLGaeaServer::GetInstance()`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L773) **call_expression** `GLGaeaServer::GetInstance().RELEASE_CROW ( pNewCrow )`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L776) **return_statement** `return UINT_MAX;`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L781) **assignment_expression** `pNewCrow->m_sMapID = m_sMapID`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L782) **assignment_expression** `pNewCrow->m_dwGlobID = dwGlobID`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L783) **assignment_expression** `pNewCrow->m_dwCeID = pLandNode->dwCID`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L787) **assignment_expression** `m_CROWArray[dwGlobID] = pNewCrow`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L790) **binary_expression** `pNewCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_BOSS`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L790) **if_statement** `if ( pNewCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_BOSS )`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L792) **assignment_expression** `pNewCrow->m_pGlobNode = m_GlobBOSSCROWList.ADDHEAD ( pNewCrow )`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L792) **call_expression** `m_GlobBOSSCROWList.ADDHEAD ( pNewCrow )`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L796) **assignment_expression** `pNewCrow->m_pGlobNode = m_GlobCROWList.ADDHEAD ( pNewCrow )`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L796) **call_expression** `m_GlobCROWList.ADDHEAD ( pNewCrow )`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L799) **assignment_expression** `pNewCrow->m_pQuadNode = pLandNode`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L800) **assignment_expression** `pNewCrow->m_pCellNode = pLandNode->pData->m_CROWList.ADDHEAD ( pNewCrow )`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L800) **call_expression** `pLandNode->pData->m_CROWList.ADDHEAD ( pNewCrow )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L804) **binary_expression** `pNewCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_KNOCK`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L804) **if_statement** `if ( pNewCrow->m_pCrowData->m_sAction.m_dwActFlag&EMCROWACT_KNOCK )`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L806) **call_expression** `GLGaeaServer::GetInstance()`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L806) **call_expression** `GLGaeaServer::GetInstance().GetMapName ( m_sMapID )`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L806) **init_declarator** `*szMAP_NAME = GLGaeaServer::GetInstance().GetMapName ( m_sMapID )`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L807) **if_statement** `if ( szMAP_NAME )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L818) **assignment_expression** `NetMsgCrowKnock.nidBossID = sNID`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L819) **assignment_expression** `NetMsgCrowKnock.nidMapID = m_sMapID`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L822) **call_expression** `GLGaeaServer::GetInstance()`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L822) **call_expression** `GLGaeaServer::GetInstance().SENDTOALLCLIENT ( &NetMsgCrowKnock )`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L827) **binary_expression** `pNewCrow->m_pCrowData->m_dwNotice& EMCROW_NOTICE_RESPAWN`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L827) **if_statement** `if ( pNewCrow->m_pCrowData->m_dwNotice& EMCROW_NOTICE_RESPAWN \|\| pNewCrow->m_pCrowData->m_dwNotice&EMCROW_NOTICE_RESPAWN2 )`
- [L827–828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L827-L828) **binary_expression** `pNewCrow->m_pCrowData->m_dwNotice& EMCROW_NOTICE_RESPAWN \|\| pNewCrow->m_pCrowData->m_dwNotice&EMCROW_NOTICE_RESPAWN2`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L828) **binary_expression** `pNewCrow->m_pCrowData->m_dwNotice&EMCROW_NOTICE_RESPAWN2`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L830) **call_expression** `GLGaeaServer::GetInstance()`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L830) **call_expression** `GLGaeaServer::GetInstance().GetMapName ( m_sMapID )`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L830) **init_declarator** `*szMAP_NAME = GLGaeaServer::GetInstance().GetMapName ( m_sMapID )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L831) **if_statement** `if ( szMAP_NAME )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L835) **call_expression** `strKey.Format ( "<string>", pNewCrow->m_pCrowData->sNativeID.wMainID, pNewCrow->m_pCrowData->sNativeID.wSubID )`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L836) **call_expression** `ID2SERVERTEXT(strKey.GetString())`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L836) **call_expression** `pNewCrow->m_pCrowData->GetName()`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L836) **call_expression** `strKey.GetString()`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L836) **call_expression** `strTEXT.Format ( ID2SERVERTEXT(strKey.GetString()), pNewCrow->m_pCrowData->GetName(), szMAP_NAME )`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L839) **call_expression** `NetMsg.SETTEXT ( strTEXT.GetString() )`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L839) **call_expression** `strTEXT.GetString()`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L842) **call_expression** `GLGaeaServer::GetInstance()`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L842) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( &NetMsg )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L847) **call_expression** `m_listDelGlobID.push_back( dwGlobID )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L850) **call_expression** `pNewCrow->IsGroupMember()`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L850) **if_statement** `if ( pNewCrow->IsGroupMember() )`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L852) **call_expression** `ADD_GROUPMEMBER( pNewCrow->GetGroupName(), dwGlobID )`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L852) **call_expression** `pNewCrow->GetGroupName()`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L853) **call_expression** `pNewCrow->IsGroupLeader()`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L853) **if_statement** `if( pNewCrow->IsGroupLeader() )`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L855) **call_expression** `ADD_GROUPLEADER( pNewCrow->GetGroupName(), dwGlobID )`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L855) **call_expression** `pNewCrow->GetGroupName()`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L859) **return_statement** `return dwGlobID;`


### GLLandMan::DropCrow — [L862–868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L862-L868)

`DWORD GLLandMan::DropCrow ( SNATIVEID sNID, WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L864) **init_declarator** `vPos(0,0,0)`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L865) **call_expression** `m_sLevelAxisInfo.MapPos2MiniPos ( wPosX, wPosY, vPos.x, vPos.z )`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L867) **call_expression** `DropCrow ( sNID, vPos.x, vPos.z )`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L867) **return_statement** `return DropCrow ( sNID, vPos.x, vPos.z );`


### GLLandMan::DropMaterial — [L870–924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L870-L924)

`DWORD GLLandMan::DropMaterial ( GLMobSchedule *pMobSch )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L874) **init_declarator** `vPos = pMobSch->m_pAffineParts->vTrans`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L875) **if_statement** `if ( pMobSch->m_bRendGenPos )`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L877) **assignment_expression** `vPos = pMobSch->GetRendGenPos()`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L877) **call_expression** `pMobSch->GetRendGenPos()`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L880) **init_declarator** `sNativeID = pMobSch->m_CrowID`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L884) **call_expression** `m_LandTree.FindNode ( (int)vPos.x, (int)vPos.z )`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L884) **cast_expression** `(int)vPos.x`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L884) **cast_expression** `(int)vPos.z`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L884) **init_declarator** `* pLandNode = m_LandTree.FindNode ( (int)vPos.x, (int)vPos.z )`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L885) **if_statement** `if ( !pLandNode )`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L885) **return_statement** `return UINT_MAX;`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L885) **unary_expression** `!pLandNode`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L889) **init_declarator** `dwGlobID = -1`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L890) **call_expression** `m_FreeMaterialGIDs.GetHead ( dwGlobID )`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L890) **if_statement** `if ( !m_FreeMaterialGIDs.GetHead ( dwGlobID ) )`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L890) **return_statement** `return UINT_MAX;`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L890) **unary_expression** `!m_FreeMaterialGIDs.GetHead ( dwGlobID )`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L891) **call_expression** `m_FreeMaterialGIDs.DelHead ()`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L895) **call_expression** `GLGaeaServer::GetInstance()`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L895) **call_expression** `GLGaeaServer::GetInstance().NEW_MATERIAL()`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L895) **init_declarator** `pNewMaterial = GLGaeaServer::GetInstance().NEW_MATERIAL()`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L898) **assignment_expression** `hr = pNewMaterial->CreateMaterial ( pMobSch, this, sNativeID, m_pd3dDevice, &vPos )`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L898) **call_expression** `pNewMaterial->CreateMaterial ( pMobSch, this, sNativeID, m_pd3dDevice, &vPos )`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L899) **call_expression** `FAILED(hr)`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L899) **if_statement** `if ( FAILED(hr) )`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L901) **call_expression** `m_FreeMaterialGIDs.AddTail ( dwGlobID )`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L902) **call_expression** `GLGaeaServer::GetInstance()`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L902) **call_expression** `GLGaeaServer::GetInstance().RELEASE_MATERIAL ( pNewMaterial )`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L905) **return_statement** `return UINT_MAX;`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L910) **assignment_expression** `pNewMaterial->m_sMapID = m_sMapID`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L911) **assignment_expression** `pNewMaterial->m_dwGlobID = dwGlobID`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L912) **assignment_expression** `pNewMaterial->m_dwCeID = pLandNode->dwCID`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L916) **assignment_expression** `m_MaterialArray[dwGlobID] = pNewMaterial`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L918) **assignment_expression** `pNewMaterial->m_pGlobNode = m_GlobMaterialList.ADDHEAD ( pNewMaterial )`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L918) **call_expression** `m_GlobMaterialList.ADDHEAD ( pNewMaterial )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L920) **assignment_expression** `pNewMaterial->m_pQuadNode = pLandNode`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L921) **assignment_expression** `pNewMaterial->m_pCellNode = pLandNode->pData->m_MaterialList.ADDHEAD ( pNewMaterial )`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L921) **call_expression** `pLandNode->pData->m_MaterialList.ADDHEAD ( pNewMaterial )`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L923) **return_statement** `return dwGlobID;`


### GLLandMan::DropMaterial — [L926–986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L926-L986)

`DWORD GLLandMan::DropMaterial ( SNATIVEID sNID, float fPosX, float fPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L930) **init_declarator** `vPos(fPosX,0,fPosY)`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L944) **call_expression** `m_LandTree.FindNode ( (int)fPosX, (int)fPosY )`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L944) **cast_expression** `(int)fPosX`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L944) **cast_expression** `(int)fPosY`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L944) **init_declarator** `* pLandNode = m_LandTree.FindNode ( (int)fPosX, (int)fPosY )`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L945) **if_statement** `if ( !pLandNode )`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L945) **return_statement** `return UINT_MAX;`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L945) **unary_expression** `!pLandNode`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L949) **init_declarator** `dwGlobID = -1`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L950) **call_expression** `m_FreeMaterialGIDs.GetHead ( dwGlobID )`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L950) **if_statement** `if ( !m_FreeMaterialGIDs.GetHead ( dwGlobID ) )`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L950) **return_statement** `return UINT_MAX;`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L950) **unary_expression** `!m_FreeMaterialGIDs.GetHead ( dwGlobID )`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L951) **call_expression** `m_FreeMaterialGIDs.DelHead ()`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L955) **call_expression** `GLGaeaServer::GetInstance()`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L955) **call_expression** `GLGaeaServer::GetInstance().NEW_MATERIAL()`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L955) **init_declarator** `pNewMaterial = GLGaeaServer::GetInstance().NEW_MATERIAL()`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L958) **assignment_expression** `hr = pNewMaterial->CreateMaterial ( NULL, this, sNID, m_pd3dDevice, &vPos )`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L958) **call_expression** `pNewMaterial->CreateMaterial ( NULL, this, sNID, m_pd3dDevice, &vPos )`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L959) **call_expression** `FAILED(hr)`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L959) **if_statement** `if ( FAILED(hr) )`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.cpp#L961) **call_expression** `m_FreeMaterialGIDs.AddTail ( dwGlobID )`
