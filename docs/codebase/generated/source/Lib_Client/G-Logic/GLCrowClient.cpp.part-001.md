# RanSource/Lib_Client/G-Logic/GLCrowClient.cpp — part 1

[Back to file index](GLCrowClient.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L2) `./GLCrowClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCrowClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L3) `./GLFactEffect.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLFactEffect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L4) `./GLGaeaClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L5) `./GLStrikeM.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLStrikeM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L6) `../../Lib_ClientUI/Interface/DamageDisplay.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/DamageDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/DamageDisplay.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L8) `../../Lib_ClientUI/Interface/InnerInterface.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/InnerInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterface.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L9) `../../Lib_Engine/DxCommon/DxViewPort.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L11) `../../Lib_Engine/DxCommon/DxShadowMap.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxShadowMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxShadowMap.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L12) `../../Lib_Engine/DxEffect/Char/DxEffCharData.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L13) `../../Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L14) `GLStrikeSelector.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLStrikeSelector.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeSelector.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L17) `RANPARAM.h` — basename-candidate: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)


## Types, fields, declarations, enumerators and macros
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L21-L22) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L20) `#ifdef _DEBUG`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L21) `#define new DEBUG_NEW`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L22) `#endif`
- [L1601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1601) `#ifdef _SYNC_TEST`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1605) `#endif`


## Function list
- [L24–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L24-L71) `GLCrowClient::GLCrowClient(void) : m_pd3dDevice(NULL), m_pSkinChar(NULL), m_vDir(0,0,-1), m_vDirOrig(0,0,-1), m_vPos(0,0,0), m_fScale( 0.0f ), m_vServerPos(0,0,0), m_vMaxOrg(8,20,8), m_vMinOrg(-8,0,-8), m_vMax(8,20,8), m_vMin(-8,0,-8), m_fHeight(20.f), m_dwGlobID(0), m_dwCeID(0), m_pLandManClient(NULL), m_pGlobNode(NULL), m_pQuadNode(NULL), m_pCellNode(NULL), m_fAge(0.0f), m_Action(GLAT_IDLE), m_dwActState(0), m_wTARNUM(0), m_vTARPOS(0,0,0), m_pAttackProp(NULL), m_fattTIMER(0.0f), m_nattSTEP(0), m_fIdleTime(0.0f), m_fStayTimer(0.0f), m_fAttackTimer(0.0f), m_fTargetTimer(0.0f), m_fMoveDelay(0.0f), m_wActionAnim(AN_SUB_00_SIZE) /*dash skill logic, Juver, 2017/06/17 */` → [`GLCrowClient`](../../../symbols/0b.md#sym-0bbd14e1af31bf21cb87ce38f4cbd385fedc65c8)
- [L73–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L73-L91) `GLCrowClient::~GLCrowClient(void)` → [`~GLCrowClient`](../../../symbols/0a.md#sym-0a7860241e0762ba978c8d953d2395ecb5d76387)
- [L93–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L93-L290) `HRESULT GLCrowClient::CreateCrow ( GLLandManClient *pLandManClient, SDROP_CROW *pCrowDrop, LPDIRECT3DDEVICEQ pd3dDevice )` → [`CreateCrow`](../../../symbols/db.md#sym-db61c710325501daf4e2b2b6a697aea989e822c3)
- [L292–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L292-L295) `WORD GLCrowClient::GetBodyRadius ()` → [`GetBodyRadius`](../../../symbols/83.md#sym-833aa52bfdc0c1b6b5af7a5d901d055d8150368b)
- [L297–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L297-L301) `void GLCrowClient::GetSkinAABB( D3DXVECTOR3& vMin, D3DXVECTOR3& vMax )` → [`GetSkinAABB`](../../../symbols/2f.md#sym-2fa9959be96a8c54de7c9c6f52df5463be5bdfae)
- [L303–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L303-L307) `float GLCrowClient::GetSkinScale()` → [`GetSkinScale`](../../../symbols/a1.md#sym-a1ea0aa1f2696a5f369180765f05e982fd28b174)
- [L309–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L309-L313) `float GLCrowClient::GetSkinHeight()` → [`GetSkinHeight`](../../../symbols/69.md#sym-696404ad84a9f228c9d929e67842cb84d4c177a2)
- [L315–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L315-L322) `void GLCrowClient::SetPosition ( D3DXVECTOR3 &vPos )` → [`SetPosition`](../../../symbols/b4.md#sym-b4d50563d15bbabecc5a80b480ee8fd0952e3f83)
- [L324–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L324-L328) `float GLCrowClient::GetMoveVelo ()` → [`GetMoveVelo`](../../../symbols/9c.md#sym-9c924549c1ed5089da172e220fdebd6f82abd046)
- [L330–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L330-L333) `BOOL GLCrowClient::IsValidBody ()` → [`IsValidBody`](../../../symbols/96.md#sym-966de8e304e4a6f5d6b1b7f92ed2ca549b86da28)
- [L335–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L335-L340) `BOOL GLCrowClient::IsDie ()` → [`IsDie`](../../../symbols/9f.md#sym-9ffe557d9429a2598c54ae85f713a4ece6462732)
- [L342–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L342-L345) `BOOL GLCrowClient::IsHaveVisibleBody ()` → [`IsHaveVisibleBody`](../../../symbols/47.md#sym-47897200530c6368e8d9fa90b9449a9298d4bf07)
- [L347–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L347-L355) `BOOL GLCrowClient::IsVisibleDetect ()` → [`IsVisibleDetect`](../../../symbols/2f.md#sym-2f901d85c806489357fd258ab7c52b841c7d5e7b)
- [L357–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L357-L459) `void GLCrowClient::TurnAction ( EMACTIONTYPE toAction )` → [`TurnAction`](../../../symbols/52.md#sym-521f3997ca0a071dbff4fabb541aa3bc1d5a95dc)
- [L461–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L461-L465) `void GLCrowClient::StartAttackProc ()` → [`StartAttackProc`](../../../symbols/e1.md#sym-e1ffe309667ef2d7885ced3906870a0ca7d48b6a)
- [L467–541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L467-L541) `void GLCrowClient::AttackEffect ( const SANIMSTRIKE &sStrikeEff )` → [`AttackEffect`](../../../symbols/41.md#sym-41af2fce5a3ac7a47c3214abf21d659c572c7ef2)
- [L543–572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L543-L572) `BOOL GLCrowClient::AttackProc ( float fElapsedTime )` → [`AttackProc`](../../../symbols/e5.md#sym-e5eac142caff01728bc61b54df3f657144265491)
- [L574–641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L574-L641) `void GLCrowClient::StartSkillProc ()` → [`StartSkillProc`](../../../symbols/f5.md#sym-f5b9910ec9f7ec43db57fb9ab566f3ea97506a7b)
- [L643–690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L643-L690) `void GLCrowClient::SKT_EFF_HOLDOUT ( STARGETID sTarget , DWORD dwDamageFlag )` → [`SKT_EFF_HOLDOUT`](../../../symbols/54.md#sym-542f6bc51a5d50d9218b91b5ac8ab6382f714d60)
- [L693–728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L693-L728) `DxEffSingleGroup* GLCrowClient::SK_EFF_SELFZONE ( const SANIMSTRIKE &sStrikeEff, const SKILL::EMEFFECTPOS emPOS, const char* const szZONE_EFF, STARGETID *pTarget )` → [`SK_EFF_SELFZONE`](../../../symbols/dc.md#sym-dc4da5a6ebd67c773ddafd7f579ba3107cd072e0)
- [L731–766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L731-L766) `DxEffSingleGroup* GLCrowClient::SK_EFF_TARZONE ( const STARGETID &_sTarget, const SKILL::EMEFFECTPOS emPOS, const char* const szZONE_EFF )` → [`SK_EFF_TARZONE`](../../../symbols/65.md#sym-65a9419661e2fcb21ca015204d56725c5e457f6f)
- [L768–851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L768-L851) `void GLCrowClient::SK_EFF_TARG ( const PGLSKILL pSkill, const SANIMSTRIKE &sStrikeEff, const STARGETID &_sTarget )` → [`SK_EFF_TARG`](../../../symbols/54.md#sym-541c9564f011075ea889498d62fe89639bd79199)
- [L853–1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L853-L1181) `void GLCrowClient::SkillEffect ( const SANIMSTRIKE &sStrikeEff )` → [`SkillEffect`](../../../symbols/e3.md#sym-e3e90fd781b733ee05cdf4e61177fe1ac0483326)
- [L1183–1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1183-L1210) `BOOL GLCrowClient::SkillProc ( float fElapsedTime )` → [`SkillProc`](../../../symbols/dc.md#sym-dcafb3be3d87a5dbd5dc073e88b9a8d96f6aa101)
- [L1212–1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1212-L1409) `HRESULT GLCrowClient::UpateAnimation ( float fTime, float fElapsedTime )` → [`UpateAnimation`](../../../symbols/da.md#sym-da05dd2bee085d5cb6ebbd0b20787c65785df07e)
- [L1411–1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1411-L1417) `BOOL GLCrowClient::IsCollisionVolume ()` → [`IsCollisionVolume`](../../../symbols/93.md#sym-93859e0424ad4d01de0f2802a749b182408fa1cc)
- [L1419–1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1419-L1550) `HRESULT GLCrowClient::FrameMove ( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L1552–1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1552-L1555) `float GLCrowClient::GetDirection ()` → [`GetDirection`](../../../symbols/4c.md#sym-4c0ec15a33f6dc959c568b44e3c5c8445bc0748f)
- [L1557–1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1557-L1608) `HRESULT GLCrowClient::Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv, BOOL bRendAABB )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L1610–1624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1610-L1624) `HRESULT GLCrowClient::RenderShadow ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv )` → [`RenderShadow`](../../../symbols/db.md#sym-db506d1a66d0a71779d60b24885a4e9c7f0d7504)
- [L1626–1630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1626-L1630) `HRESULT GLCrowClient::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L1632–1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1632-L1636) `HRESULT GLCrowClient::InvalidateDeviceObjects ()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L1638–1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1638-L1669) `void GLCrowClient::ReceiveDamage ( WORD wDamage, DWORD dwDamageFlag, STARGETID sACTOR )` → [`ReceiveDamage`](../../../symbols/27.md#sym-27a2e97bb754b035827e02db5c50d7be0a03e58c)
- [L1671–1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1671-L1678) `void GLCrowClient::ReceiveAVoid ()` → [`ReceiveAVoid`](../../../symbols/f2.md#sym-f2e6a84cb6807f7a11e4282852f6d6b09b7f74ea)
- [L1680–1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1680-L1683) `void GLCrowClient::ReceiveSwing ()` → [`ReceiveSwing`](../../../symbols/c6.md#sym-c641e9e961468976109c98b743e5b5d7c38d9892)
- [L1685–2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L1685-L2001) `void GLCrowClient::MsgProcess ( NET_MSG_GENERIC* nmg )` → [`MsgProcess`](../../../symbols/68.md#sym-6844d119ecb933e271afac4f8aa7003cf541e4d8)
- [L2003–2098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L2003-L2098) `BOOL GLCrowClient::RECEIVE_SKILLFACT ( const SNATIVEID skill_id, const WORD wlevel, const DWORD dwSELECT, WORD _wCasterCrow, DWORD _dwCasterID, float fAge )` → [`RECEIVE_SKILLFACT`](../../../symbols/30.md#sym-30d9d7df2a941b682f0ec25eb9ec01985c411ac8)


### GLCrowClient::GLCrowClient — [L24–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L24-L71)

`GLCrowClient::GLCrowClient(void) : m_pd3dDevice(NULL), m_pSkinChar(NULL), m_vDir(0,0,-1), m_vDirOrig(0,0,-1), m_vPos(0,0,0), m_fScale( 0.0f ), m_vServerPos(0,0,0), m_vMaxOrg(8,20,8), m_vMinOrg(-8,0,-8), m_vMax(8,20,8), m_vMin(-8,0,-8), m_fHeight(20.f), m_dwGlobID(0), m_dwCeID(0), m_pLandManClient(NULL), m_pGlobNode(NULL), m_pQuadNode(NULL), m_pCellNode(NULL), m_fAge(0.0f), m_Action(GLAT_IDLE), m_dwActState(0), m_wTARNUM(0), m_vTARPOS(0,0,0), m_pAttackProp(NULL), m_fattTIMER(0.0f), m_nattSTEP(0), m_fIdleTime(0.0f), m_fStayTimer(0.0f), m_fAttackTimer(0.0f), m_fTargetTimer(0.0f), m_fMoveDelay(0.0f), m_wActionAnim(AN_SUB_00_SIZE) /*dash skill logic, Juver, 2017/06/17 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L70) **assignment_expression** `m_sTargetID.dwID = EMTARGET_NULL`


### GLCrowClient::~GLCrowClient — [L73–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L73-L91)

`GLCrowClient::~GLCrowClient(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L75) **call_expression** `FACTEFF::DeleteAllEffect ( STARGETID(CROW_MOB,m_dwGlobID,m_vPos), m_pSkinChar, m_sSKILLFACT, m_sSTATEBLOWS )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L75) **call_expression** `STARGETID(CROW_MOB,m_dwGlobID,m_vPos)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L77) **assignment_expression** `m_pd3dDevice = NULL`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L79) **call_expression** `m_actorMove.ResetMovedData()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L80) **call_expression** `m_actorMove.Stop()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L81) **call_expression** `m_actorMove.Release()`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L83) **assignment_expression** `m_pLandManClient = NULL`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L84) **assignment_expression** `m_pGlobNode = NULL`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L85) **assignment_expression** `m_pQuadNode = NULL`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L86) **assignment_expression** `m_pCellNode = NULL`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L88) **call_expression** `m_sTargetID.RESET()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L90) **call_expression** `SAFE_DELETE(m_pSkinChar)`


### GLCrowClient::CreateCrow — [L93–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L93-L290)

`HRESULT GLCrowClient::CreateCrow ( GLLandManClient *pLandManClient, SDROP_CROW *pCrowDrop, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L95) **call_expression** `GASSERT(pd3dDevice)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L96) **call_expression** `GASSERT(pLandManClient)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L98) **assignment_expression** `m_pLandManClient = pLandManClient`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L99) **assignment_expression** `m_pd3dDevice = pd3dDevice`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L102) **assignment_expression** `m_pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( pCrowDrop->sNativeID )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L102) **call_expression** `GLCrowDataMan::GetInstance()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L102) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( pCrowDrop->sNativeID )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L103) **if_statement** `if( !m_pCrowData )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L103) **unary_expression** `!m_pCrowData`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L105) **init_declarator** `sMobID = pCrowDrop->sNativeID`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L106) **call_expression** `CDebugSet::ToLogFile ( "<string>", sMobID.wMainID, sMobID.wSubID )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L107) **return_statement** `return E_FAIL;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L110) **call_expression** `GLCROWLOGIC::INIT_DATA ()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L113) **assignment_expression** `m_vPos = pCrowDrop->vPos`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L114) **assignment_expression** `m_vDir = pCrowDrop->vDir`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L115) **assignment_expression** `m_fScale = pCrowDrop->fScale`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L117) **call_expression** `m_actorMove.SetMaxSpeed ( m_pCrowData->m_sAction.m_fWalkVelo )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L118) **call_expression** `m_actorMove.Create ( m_pLandManClient->GetNaviMesh(), m_vPos, -1 )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L118) **call_expression** `m_pLandManClient->GetNaviMesh()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L120) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L120) **call_expression** `DxSkinCharDataContainer::GetInstance().LoadData( m_pCrowData->GetSkinObjFile(), m_pd3dDevice, TRUE )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L120) **call_expression** `m_pCrowData->GetSkinObjFile()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L120) **init_declarator** `* pCharData = DxSkinCharDataContainer::GetInstance().LoadData( m_pCrowData->GetSkinObjFile(), m_pd3dDevice, TRUE )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L121) **if_statement** `if ( !pCharData )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L121) **unary_expression** `!pCharData`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L123) **call_expression** `m_pCrowData->GetSkinObjFile()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L123) **call_expression** `strlen( m_pCrowData->GetSkinObjFile() )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L123) **if_statement** `if( strlen( m_pCrowData->GetSkinObjFile() ) )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L125) **call_expression** `CDebugSet::ToLogFile ( "<string>", m_pCrowData->GetSkinObjFile() )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L125) **call_expression** `m_pCrowData->GetSkinObjFile()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L127) **return_statement** `return E_FAIL;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L130) **call_expression** `SAFE_DELETE(m_pSkinChar)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L131) **assignment_expression** `m_pSkinChar = new DxSkinChar`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L131) **new_expression** `new DxSkinChar`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L133) **call_expression** `m_pSkinChar->SetCharData ( pCharData, pd3dDevice )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L136) **call_expression** `m_pSkinChar->GetAABBBox( m_vMaxOrg, m_vMinOrg )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L137) **assignment_expression** `m_fHeight = m_vMaxOrg.y - m_vMinOrg.y`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L137) **binary_expression** `m_vMaxOrg.y - m_vMinOrg.y`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L140) **assignment_expression** `m_dwGlobID = pCrowDrop->dwGlobID`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L141) **assignment_expression** `m_dwCeID = pCrowDrop->dwCeID`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L143) **assignment_expression** `m_dwNowHP = pCrowDrop->dwNowHP`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L144) **assignment_expression** `m_wNowMP = pCrowDrop->wNowMP`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L146) **binary_expression** `pCrowDrop->dwActState & EM_REQ_VISIBLENONE`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L146) **call_expression** `SetSTATE ( EM_REQ_VISIBLENONE )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L146) **if_statement** `if ( pCrowDrop->dwActState & EM_REQ_VISIBLENONE )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L147) **binary_expression** `pCrowDrop->dwActState & EM_REQ_VISIBLEOFF`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L147) **call_expression** `SetSTATE ( EM_REQ_VISIBLEOFF )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L147) **if_statement** `if ( pCrowDrop->dwActState & EM_REQ_VISIBLEOFF )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L150) **assignment_expression** `m_wTyrannyOwner = pCrowDrop->m_wTyrannyOwner`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L153) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L153) **for_statement** `for ( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L153) **init_declarator** `i=0`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L153) **update_expression** `++i`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L154) **assignment_expression** `m_fTyrannyDamage[i] = pCrowDrop->m_fTyrannyDamage[i]`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L157) **assignment_expression** `m_bCaptureTheFlagCrowHide = pCrowDrop->m_bCaptureTheFlagCrowHide`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L159) **switch_statement** `switch ( pCrowDrop->emAction )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L161) **case_statement** `case GLAT_MOVE`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L175) **binary_expression** `pCrowDrop->dwActState&EM_ACT_RUN`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L175) **call_expression** `SetSTATE ( EM_ACT_RUN )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L175) **if_statement** `if ( pCrowDrop->dwActState&EM_ACT_RUN )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L176) **call_expression** `ReSetSTATE ( EM_ACT_RUN )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L178) **assignment_expression** `m_sTargetID.vPos = pCrowDrop->TargetID.vPos`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L179) **call_expression** `TurnAction ( GLAT_MOVE )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L182) **call_expression** `m_actorMove.SetPosition ( pCrowDrop->vStartPos, -1 )`
- [L185–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L185-L189) **call_expression** `m_actorMove.GotoLocation ( m_sTargetID.vPos+D3DXVECTOR3(0,+10,0), m_sTargetID.vPos+D3DXVECTOR3(0,-10,0) )`
- [L185–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L185-L189) **init_declarator** `bSucceed = m_actorMove.GotoLocation ( m_sTargetID.vPos+D3DXVECTOR3(0,+10,0), m_sTargetID.vPos+D3DXVECTOR3(0,-10,0) )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L187) **binary_expression** `m_sTargetID.vPos+D3DXVECTOR3(0,+10,0)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L187) **call_expression** `D3DXVECTOR3(0,+10,0)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L188) **binary_expression** `m_sTargetID.vPos+D3DXVECTOR3(0,-10,0)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L188) **call_expression** `D3DXVECTOR3(0,-10,0)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L192) **call_expression** `m_actorMove.SetPosition ( m_vPos, -1 )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L194) **call_expression** `m_actorMove.SetNextWayPoint ( pCrowDrop->sNextWaypoint )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L197) **call_expression** `m_pCrowData->IsDirHold()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L197) **if_statement** `if ( !m_pCrowData->IsDirHold() )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L197) **unary_expression** `!m_pCrowData->IsDirHold()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L199) **call_expression** `m_actorMove.NextPosition()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L199) **init_declarator** `vMovement = m_actorMove.NextPosition()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L200) **binary_expression** `vMovement.x != FLT_MAX`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L200) **binary_expression** `vMovement.x != FLT_MAX && vMovement.y != FLT_MAX`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L200) **binary_expression** `vMovement.x != FLT_MAX && vMovement.y != FLT_MAX && vMovement.z != FLT_MAX`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L200) **binary_expression** `vMovement.y != FLT_MAX`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L200) **binary_expression** `vMovement.z != FLT_MAX`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L200) **if_statement** `if ( vMovement.x != FLT_MAX && vMovement.y != FLT_MAX && vMovement.z != FLT_MAX )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L202) **binary_expression** `vMovement - m_vPos`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L202) **init_declarator** `vDirection = vMovement - m_vPos`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L203) **call_expression** `DxIsMinVector(vDirection,0.2f)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L203) **if_statement** `if ( !DxIsMinVector(vDirection,0.2f) )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L203) **unary_expression** `!DxIsMinVector(vDirection,0.2f)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L205) **call_expression** `D3DXVec3Normalize ( &vDirection, &vDirection )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L206) **assignment_expression** `m_vDir = vDirection`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L211) **break_statement** `break;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L213) **case_statement** `case GLAT_FALLING`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L214) **call_expression** `TurnAction ( GLAT_FALLING )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L215) **break_statement** `break;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L217) **case_statement** `case GLAT_DIE`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L218) **call_expression** `TurnAction ( GLAT_DIE )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L219) **break_statement** `break;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L224) **binary_expression** `i<SKILLFACT_SIZE`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L224) **for_statement** `for ( int i=0; i<SKILLFACT_SIZE; ++i )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L224) **init_declarator** `i=0`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L224) **update_expression** `++i`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L226) **init_declarator** `&sDropFact = pCrowDrop->sSKILLFACT[i]`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L227) **binary_expression** `sDropFact.sNATIVEID==NATIVEID_NULL()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L227) **call_expression** `NATIVEID_NULL()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L227) **continue_statement** `continue;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L227) **if_statement** `if ( sDropFact.sNATIVEID==NATIVEID_NULL() )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L229) **call_expression** `RECEIVE_SKILLFACT ( sDropFact.sNATIVEID, sDropFact.wLEVEL, sDropFact.wSLOT, sDropFact._wCasterCrow, sDropFact._dwCasterID, sDropFact.fAGE )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L234) **binary_expression** `i<EMBLOW_MULTI`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L234) **for_statement** `for ( int i=0; i<EMBLOW_MULTI; ++i )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L234) **init_declarator** `i=0`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L234) **update_expression** `++i`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L236) **init_declarator** `&sDropBlow = pCrowDrop->sSTATEBLOWS[i]`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L237) **binary_expression** `sDropBlow.emBLOW==EMBLOW_NONE`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L237) **continue_statement** `continue;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L237) **if_statement** `if ( sDropBlow.emBLOW==EMBLOW_NONE )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L239) **init_declarator** `*pSTATEBLOW = NULL`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L240) **assignment_expression** `pSTATEBLOW = &m_sSTATEBLOWS[0]`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L240) **binary_expression** `sDropBlow.emBLOW <= EMBLOW_SINGLE`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L240) **if_statement** `if ( sDropBlow.emBLOW <= EMBLOW_SINGLE )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L241) **assignment_expression** `pSTATEBLOW = &m_sSTATEBLOWS[sDropBlow.emBLOW-EMBLOW_SINGLE]`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L241) **binary_expression** `sDropBlow.emBLOW-EMBLOW_SINGLE`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L243) **assignment_expression** `sDropBlow.emBLOW = sDropBlow.emBLOW`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L244) **assignment_expression** `sDropBlow.fAGE = sDropBlow.fAGE`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L245) **assignment_expression** `sDropBlow.fSTATE_VAR1 = sDropBlow.fSTATE_VAR1`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L246) **assignment_expression** `sDropBlow.fSTATE_VAR2 = sDropBlow.fSTATE_VAR2`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L250) **call_expression** `FACTEFF::ReNewEffect ( STARGETID(CROW_MOB,m_dwGlobID,m_vPos), m_pSkinChar, m_sSKILLFACT, m_sSTATEBLOWS, m_matTrans, m_vDir )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L250) **call_expression** `STARGETID(CROW_MOB,m_dwGlobID,m_vPos)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L254) **binary_expression** `pCrowDrop->dwFLAGS&SDROP_CROW::CROW_GEM`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L254) **if_statement** `if ( pCrowDrop->dwFLAGS&SDROP_CROW::CROW_GEM )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L257) **call_expression** `D3DXMatrixTranslation ( &matEffect, m_vPos.x, m_vPos.y, m_vPos.z )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L259) **call_expression** `GLCONST_CHAR::strMOB_GEM_EFFECT.c_str()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L259) **init_declarator** `strGEM_EFFECT = GLCONST_CHAR::strMOB_GEM_EFFECT.c_str()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L260) **assignment_expression** `strGEM_EFFECT = m_pCrowData->m_sAction.m_strBirthEffect`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L260) **call_expression** `m_pCrowData->m_sAction.m_strBirthEffect.empty()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L260) **if_statement** `if ( !m_pCrowData->m_sAction.m_strBirthEffect.empty() )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L260) **unary_expression** `!m_pCrowData->m_sAction.m_strBirthEffect.empty()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L262) **init_declarator** `sTargetID(m_pCrowData->m_emCrow,m_dwGlobID,m_vPos)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L263) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L263–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L263-L268) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( strGEM_EFFECT.c_str(), matEffect, &sTargetID )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L265) **call_expression** `strGEM_EFFECT.c_str()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L271) **call_expression** `m_pSkinChar->GETCURANIMNODE()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L271) **if_statement** `if ( !m_pSkinChar->GETCURANIMNODE() )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L271) **unary_expression** `!m_pSkinChar->GETCURANIMNODE()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L273) **call_expression** `CDebugSet::ToLogFile ( "<string>", m_pSkinChar->GetFileName(), m_pSkinChar->GETCURMTYPE(), m_pSkinChar->GETCURSTYPE() )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L273) **call_expression** `m_pSkinChar->GETCURMTYPE()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L273) **call_expression** `m_pSkinChar->GETCURSTYPE()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L273) **call_expression** `m_pSkinChar->GetFileName()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L274) **call_expression** `m_pSkinChar->DEFAULTANI ()`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L280) **call_expression** `D3DXMatrixTranslation ( &matEffect, m_vPos.x, m_vPos.y, m_vPos.z )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L282) **binary_expression** `i< TYRANNY_SCHOOL_SIZE`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L282) **for_statement** `for ( int i=0; i< TYRANNY_SCHOOL_SIZE; ++ i )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L282) **init_declarator** `i=0`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L282) **update_expression** `++ i`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L283) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L283) **call_expression** `DxEffGroupPlayer::GetInstance().DeletePassiveEffect( GLCONST_CHAR::strSchoolEffect[i].c_str(), STARGETID( m_pCrowData->m_emCrow, m_dwGlobID, m_vPos ) )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L283) **call_expression** `GLCONST_CHAR::strSchoolEffect[i].c_str()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L283) **call_expression** `STARGETID( m_pCrowData->m_emCrow, m_dwGlobID, m_vPos )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L285) **binary_expression** `m_wTyrannyOwner < TYRANNY_SCHOOL_SIZE`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L285) **if_statement** `if ( m_wTyrannyOwner < TYRANNY_SCHOOL_SIZE )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L286) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L286) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup( GLCONST_CHAR::strSchoolEffect[m_wTyrannyOwner].c_str(), matEffect, &STARGETID( m_pCrowData->m_emCrow, m_dwGlobID, m_vPos ) )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L286) **call_expression** `GLCONST_CHAR::strSchoolEffect[m_wTyrannyOwner].c_str()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L286) **call_expression** `STARGETID( m_pCrowData->m_emCrow, m_dwGlobID, m_vPos )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L289) **return_statement** `return S_OK;`


### GLCrowClient::GetBodyRadius — [L292–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L292-L295)

`WORD GLCrowClient::GetBodyRadius ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L294) **call_expression** `GETBODYRADIUS()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L294) **return_statement** `return GETBODYRADIUS();`


### GLCrowClient::GetSkinAABB — [L297–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L297-L301)

`void GLCrowClient::GetSkinAABB( D3DXVECTOR3& vMin, D3DXVECTOR3& vMax )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L299) **if_statement** `if( m_pSkinChar )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L300) **call_expression** `m_pSkinChar->GetAABBBox( vMax, vMin )`


### GLCrowClient::GetSkinScale — [L303–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L303-L307)

`float GLCrowClient::GetSkinScale()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L305) **if_statement** `if( !m_pSkinChar )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L305) **return_statement** `return 1.0f;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L305) **unary_expression** `!m_pSkinChar`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L306) **call_expression** `m_pSkinChar->GetScale()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L306) **return_statement** `return m_pSkinChar->GetScale();`


### GLCrowClient::GetSkinHeight — [L309–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L309-L313)

`float GLCrowClient::GetSkinHeight()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L311) **if_statement** `if( !m_pSkinChar )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L311) **return_statement** `return 20.0f;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L311) **unary_expression** `!m_pSkinChar`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L312) **return_statement** `return m_pSkinChar->m_fHeight;`


### GLCrowClient::SetPosition — [L315–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L315-L322)

`void GLCrowClient::SetPosition ( D3DXVECTOR3 &vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L317) **call_expression** `GASSERT(m_pCrowData)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L319) **assignment_expression** `m_vPos = vPos`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L320) **call_expression** `m_actorMove.SetPosition ( m_vPos, -1 )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L321) **call_expression** `m_actorMove.PathIsActive()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L321) **call_expression** `m_actorMove.Stop()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L321) **if_statement** `if ( m_actorMove.PathIsActive() )`


### GLCrowClient::GetMoveVelo — [L324–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L324-L328)

`float GLCrowClient::GetMoveVelo ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L326) **call_expression** `IsSTATE(EM_ACT_RUN)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L326) **conditional_expression** `IsSTATE(EM_ACT_RUN) ? m_pCrowData->m_sAction.m_fRunVelo : m_pCrowData->m_sAction.m_fWalkVelo`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L326) **init_declarator** `fVELO = IsSTATE(EM_ACT_RUN) ? m_pCrowData->m_sAction.m_fRunVelo : m_pCrowData->m_sAction.m_fWalkVelo`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L327) **binary_expression** `fVELO * GLCROWLOGIC::GETMOVEVELO()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L327) **call_expression** `GLCROWLOGIC::GETMOVEVELO()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L327) **return_statement** `return fVELO * GLCROWLOGIC::GETMOVEVELO();`


### GLCrowClient::IsValidBody — [L330–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L330-L333)

`BOOL GLCrowClient::IsValidBody ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L332) **binary_expression** `m_Action < GLAT_FALLING`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L332) **return_statement** `return ( m_Action < GLAT_FALLING );`


### GLCrowClient::IsDie — [L335–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L335-L340)

`BOOL GLCrowClient::IsDie ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L337) **call_expression** `IsACTION(GLAT_DIE)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L337) **if_statement** `if ( IsACTION(GLAT_DIE) )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L337) **return_statement** `return TRUE;`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L339) **return_statement** `return FALSE;`


### GLCrowClient::IsHaveVisibleBody — [L342–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L342-L345)

`BOOL GLCrowClient::IsHaveVisibleBody ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L344) **binary_expression** `m_pCrowData->GetSkinObjFile() && (strlen(m_pCrowData->GetSkinObjFile())!=0)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L344) **binary_expression** `strlen(m_pCrowData->GetSkinObjFile())!=0`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L344) **call_expression** `m_pCrowData->GetSkinObjFile()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L344) **call_expression** `strlen(m_pCrowData->GetSkinObjFile())`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L344) **return_statement** `return ( m_pCrowData->GetSkinObjFile() && (strlen(m_pCrowData->GetSkinObjFile())!=0) );`


### GLCrowClient::IsVisibleDetect — [L347–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L347-L355)

`BOOL GLCrowClient::IsVisibleDetect ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L349) **binary_expression** `IsSTATE(EM_REQ_VISIBLENONE) \|\| IsSTATE(EM_REQ_VISIBLEOFF)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L349) **call_expression** `IsSTATE(EM_REQ_VISIBLENONE)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L349) **call_expression** `IsSTATE(EM_REQ_VISIBLEOFF)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L349) **if_statement** `if ( IsSTATE(EM_REQ_VISIBLENONE) \|\| IsSTATE(EM_REQ_VISIBLEOFF) )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L349) **return_statement** `return FALSE;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L351) **call_expression** `GLGaeaClient::GetInstance()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L351) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L351) **init_declarator** `bRECVISIBLE = GLGaeaClient::GetInstance().GetCharacter()->m_bRECVISIBLE`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L352) **binary_expression** `m_bINVISIBLE && !bRECVISIBLE`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L352) **if_statement** `if ( m_bINVISIBLE && !bRECVISIBLE )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L352) **return_statement** `return FALSE;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L352) **unary_expression** `!bRECVISIBLE`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L354) **return_statement** `return TRUE;`


### GLCrowClient::TurnAction — [L357–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L357-L459)

`void GLCrowClient::TurnAction ( EMACTIONTYPE toAction )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L361) **switch_statement** `switch ( m_Action )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L363) **case_statement** `case GLAT_IDLE`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L364) **break_statement** `break;`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L366) **case_statement** `case GLAT_FALLING`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L367) **binary_expression** `toAction==GLAT_FALLING`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L367) **if_statement** `if ( toAction==GLAT_FALLING )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L367) **return_statement** `return;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L368) **break_statement** `break;`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L370) **case_statement** `case GLAT_DIE`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L371) **binary_expression** `toAction==GLAT_DIE`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L371) **binary_expression** `toAction==GLAT_FALLING`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L371) **binary_expression** `toAction==GLAT_FALLING \|\| toAction==GLAT_DIE`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L371) **if_statement** `if ( toAction==GLAT_FALLING \|\| toAction==GLAT_DIE )`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L371) **return_statement** `return;`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L372) **break_statement** `break;`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L374) **case_statement** `default`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L375) **break_statement** `break;`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L380) **assignment_expression** `m_Action = toAction`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L382) **switch_statement** `switch ( m_Action )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L384) **case_statement** `case GLAT_IDLE`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L386) **assignment_expression** `m_fIdleTime = 0.0f`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L389) **assignment_expression** `m_wActionAnim = AN_SUB_00_SIZE`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L390) **break_statement** `break;`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L392) **case_statement** `case GLAT_MOVE`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L393) **break_statement** `break;`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L395) **case_statement** `case GLAT_ATTACK`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L396) **call_expression** `StartAttackProc ()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L397) **break_statement** `break;`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L399) **case_statement** `case GLAT_SKILL`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L400) **call_expression** `StartSkillProc ()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L401) **break_statement** `break;`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L403) **case_statement** `case GLAT_FALLING`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L404) **call_expression** `FACTEFF::DeleteEffect ( STARGETID(CROW_MOB,m_dwGlobID,m_vPos), m_pSkinChar, m_sSKILLFACT, m_sSTATEBLOWS )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L404) **call_expression** `STARGETID(CROW_MOB,m_dwGlobID,m_vPos)`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L405) **break_statement** `break;`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L407) **case_statement** `case GLAT_DIE`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L409) **call_expression** `FACTEFF::DeleteEffect ( STARGETID(CROW_MOB,m_dwGlobID,m_vPos), m_pSkinChar, m_sSKILLFACT, m_sSTATEBLOWS )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L409) **call_expression** `STARGETID(CROW_MOB,m_dwGlobID,m_vPos)`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L414) **init_declarator** `bBLOOD_TRACE(false)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L415) **binary_expression** `i<PIECE_REV01`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L415) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L415) **init_declarator** `i=0`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L415) **update_expression** `++i`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L417) **call_expression** `m_pSkinChar->GetPiece(i)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L417) **init_declarator** `pCharPart = m_pSkinChar->GetPiece(i)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L418) **continue_statement** `continue;`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L418) **if_statement** `if ( !pCharPart )`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L418) **unary_expression** `!pCharPart`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L420) **call_expression** `pCharPart->GetTracePos(STRACE_BLOOD01)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L420) **if_statement** `if ( pCharPart->GetTracePos(STRACE_BLOOD01) )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L422) **assignment_expression** `bBLOOD_TRACE = true`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L423) **call_expression** `pCharPart->CalculateVertexInflu ( STRACE_BLOOD01, vSTRIKE, vNORMAL )`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L427) **assignment_expression** `vSTRIKE = m_vPos`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L427) **if_statement** `if ( !bBLOOD_TRACE )`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L427) **unary_expression** `!bBLOOD_TRACE`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L430) **call_expression** `D3DXMatrixTranslation ( &matEffect, vSTRIKE.x, vSTRIKE.y, vSTRIKE.z )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L432) **init_declarator** `sTargetID(m_pCrowData->m_emCrow,m_dwGlobID,m_vPos)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L433) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L433–438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L433-L438) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( GLCONST_CHAR::strMOB_DIE_BLOOD.c_str(), matEffect, &sTargetID )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L435) **call_expression** `GLCONST_CHAR::strMOB_DIE_BLOOD.c_str()`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L440) **call_expression** `DxEffcharDataMan::GetInstance()`
- [L440–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L440-L444) **call_expression** `DxEffcharDataMan::GetInstance().PutEffect ( m_pSkinChar, GLCONST_CHAR::strERASE_EFFECT.c_str(), &m_vDir )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L443) **call_expression** `GLCONST_CHAR::strERASE_EFFECT.c_str()`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L446) **break_statement** `break;`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L448) **case_statement** `default`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L449) **call_expression** `GASSERT("<string>")`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L450) **break_statement** `break;`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L453) **call_expression** `m_actorMove.PathIsActive()`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L453) **if_statement** `if ( m_actorMove.PathIsActive() )`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **binary_expression** `!IsACTION(GLAT_MOVE) && !IsACTION(GLAT_PUSHPULL)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **binary_expression** `!IsACTION(GLAT_MOVE) && !IsACTION(GLAT_PUSHPULL) && !IsACTION(GLAT_SKILLMOVE)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **binary_expression** `!IsACTION(GLAT_MOVE) && !IsACTION(GLAT_PUSHPULL) && !IsACTION(GLAT_SKILLMOVE) && !IsACTION(GLAT_SKILLDASH)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **call_expression** `IsACTION(GLAT_MOVE)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **call_expression** `IsACTION(GLAT_PUSHPULL)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **call_expression** `IsACTION(GLAT_SKILLDASH)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **call_expression** `IsACTION(GLAT_SKILLMOVE)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **call_expression** `m_actorMove.Stop()`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **if_statement** `if ( !IsACTION(GLAT_MOVE) && !IsACTION(GLAT_PUSHPULL) && !IsACTION(GLAT_SKILLMOVE) && !IsACTION(GLAT_SKILLDASH) )`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **unary_expression** `!IsACTION(GLAT_MOVE)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **unary_expression** `!IsACTION(GLAT_PUSHPULL)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **unary_expression** `!IsACTION(GLAT_SKILLDASH)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L457) **unary_expression** `!IsACTION(GLAT_SKILLMOVE)`


### GLCrowClient::StartAttackProc — [L461–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L461-L465)

`void GLCrowClient::StartAttackProc ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L463) **assignment_expression** `m_nattSTEP = 0`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L464) **assignment_expression** `m_fattTIMER = 0.0f`


### GLCrowClient::AttackEffect — [L467–541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L467-L541)

`void GLCrowClient::AttackEffect ( const SANIMSTRIKE &sStrikeEff )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L469) **call_expression** `GLGaeaClient::GetInstance()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L469) **call_expression** `GLGaeaClient::GetInstance().ValidCheckTarget ( m_sTargetID )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L469) **init_declarator** `bOk = GLGaeaClient::GetInstance().ValidCheckTarget ( m_sTargetID )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L470) **if_statement** `if ( !bOk )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L470) **return_statement** `return;`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L470) **unary_expression** `!bOk`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L472) **call_expression** `GLGaeaClient::GetInstance()`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L472) **call_expression** `GLGaeaClient::GetInstance().GetCopyActor ( m_sTargetID )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L472) **init_declarator** `* pActor = GLGaeaClient::GetInstance().GetCopyActor ( m_sTargetID )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L473) **call_expression** `pActor->ReceiveSwing ()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L473) **if_statement** `if ( pActor )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L476) **if_statement** `if ( m_pSkinChar->m_pAttBone[sStrikeEff.m_emPiece] )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L477) **call_expression** `m_pSkinChar->m_pAttBone[sStrikeEff.m_emPiece]->SELECTANI( AN_ABL_ATTACK, AN_SUB_NONE )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L480) **call_expression** `GLGaeaClient::GetInstance()`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L480) **call_expression** `GLGaeaClient::GetInstance().GetTargetPos ( m_sTargetID )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L480) **init_declarator** `vTARPOS = GLGaeaClient::GetInstance().GetTargetPos ( m_sTargetID )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L482) **binary_expression** `vTARPOS - m_vPos`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L482) **init_declarator** `vDir = vTARPOS - m_vPos`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L483) **assignment_expression** `vDir.y = 0.f`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L484) **call_expression** `D3DXVec3Normalize ( &vDir, &vDir )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L486) **assignment_expression** `vTARPOS.y += 15.0f`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L488) **binary_expression** `vTARPOS - m_vPos`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L488) **init_declarator** `vTarDir = vTARPOS - m_vPos`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L489) **call_expression** `D3DXVec3Length ( &vTarDir )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L489) **init_declarator** `fLength = D3DXVec3Length ( &vTarDir )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L491) **call_expression** `D3DXVec3Normalize ( &vTarDir, &vTarDir )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L492) **binary_expression** `m_vPos + vTarDir*fLength * 10.0f`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L492) **binary_expression** `vTarDir*fLength`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L492) **binary_expression** `vTarDir*fLength * 10.0f`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L492) **init_declarator** `vTARPAR = m_vPos + vTarDir*fLength * 10.0f`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L495) **init_declarator** `vOUT(0.0f,0.0f,0.0f)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L496) **assignment_expression** `bOk = STRIKE_SELECT::SelectStrike( m_pSkinChar, vTARPAR, vOUT, sStrikeEff )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L496) **call_expression** `STRIKE_SELECT::SelectStrike( m_pSkinChar, vTARPAR, vOUT, sStrikeEff )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L497) **if_statement** `if ( !bOk )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L497) **return_statement** `return;`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L497) **unary_expression** `!bOk`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L503) **call_expression** `D3DXMatrixTranslation ( &matEffect, vOUT.x, vOUT.y, vOUT.z )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L504) **init_declarator** `sTargetID(m_sTargetID.emCrow,m_sTargetID.dwID,vTARPOS)`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L506) **call_expression** `STATE_TO_ELEMENT ( m_pAttackProp->emBLOW_TYPE )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L506) **init_declarator** `emELEMENT = STATE_TO_ELEMENT ( m_pAttackProp->emBLOW_TYPE )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L508) **binary_expression** `m_pAttackProp->emAttRgType == EMATT_LONG`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L508) **if_statement** `if ( m_pAttackProp->emAttRgType == EMATT_LONG )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L510) **call_expression** `m_pAttackProp->strTargetEffect.empty()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L510) **if_statement** `if ( !m_pAttackProp->strTargetEffect.empty() )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L510) **unary_expression** `!m_pAttackProp->strTargetEffect.empty()`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L512) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L512–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L512-L517) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( m_pAttackProp->strTargetEffect.c_str(), matEffect, &sTargetID )`
- [L512–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L512-L517) **init_declarator** `* pEffSingleG = DxEffGroupPlayer::GetInstance().NewEffGroup ( m_pAttackProp->strTargetEffect.c_str(), matEffect, &sTargetID )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L514) **call_expression** `m_pAttackProp->strTargetEffect.c_str()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L519) **if_statement** `if ( pEffSingleG )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L521) **call_expression** `GLCONST_CHAR::GETSTRIKE_EFFECT(emELEMENT)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L521) **call_expression** `pEffSingleG->AddEffAfter ( EFFASINGLE, GLCONST_CHAR::GETSTRIKE_EFFECT(emELEMENT) )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L523) **call_expression** `m_pAttackProp->strTargBodyEffect.empty()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L523) **if_statement** `if ( !m_pAttackProp->strTargBodyEffect.empty() )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L523) **unary_expression** `!m_pAttackProp->strTargBodyEffect.empty()`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L524) **call_expression** `m_pAttackProp->strTargBodyEffect.c_str()`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L524) **call_expression** `pEffSingleG->AddEffAfter ( EFFABODY, std::string(m_pAttackProp->strTargBodyEffect.c_str()) )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L524) **call_expression** `std::string(m_pAttackProp->strTargBodyEffect.c_str())`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L526) **call_expression** `pEffSingleG->AddEffAfter ( EFFABODY, GLCONST_CHAR::strAMBIENT_EFFECT )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L532) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L532–537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L532-L537) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( GLCONST_CHAR::GETSTRIKE_EFFECT(emELEMENT), matEffect, &sTargetID )`
- [L532–537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L532-L537) **init_declarator** `* pEffSingleG = DxEffGroupPlayer::GetInstance().NewEffGroup ( GLCONST_CHAR::GETSTRIKE_EFFECT(emELEMENT), matEffect, &sTargetID )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L534) **call_expression** `GLCONST_CHAR::GETSTRIKE_EFFECT(emELEMENT)`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L539) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L539) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffBody ( GLCONST_CHAR::strAMBIENT_EFFECT.c_str(), &sTargetID, &vDir )`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L539) **call_expression** `GLCONST_CHAR::strAMBIENT_EFFECT.c_str()`


### GLCrowClient::AttackProc — [L543–572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L543-L572)

`BOOL GLCrowClient::AttackProc ( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L545) **assignment_expression** `m_fattTIMER += fElapsedTime * GETATTVELO()`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L545) **binary_expression** `fElapsedTime * GETATTVELO()`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L545) **call_expression** `GETATTVELO()`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L546) **call_expression** `GASSERT(m_pSkinChar->GETCURANIM())`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L546) **call_expression** `m_pSkinChar->GETCURANIM()`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L547) **call_expression** `m_pSkinChar->GETCURANIM()`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L547) **if_statement** `if ( !m_pSkinChar->GETCURANIM() )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L547) **return_statement** `return FALSE;`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L547) **unary_expression** `!m_pSkinChar->GETCURANIM()`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L549) **call_expression** `m_pSkinChar->GETCURANIM()`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L549) **init_declarator** `pAnimCont = m_pSkinChar->GETCURANIM()`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L551) **binary_expression** `pAnimCont->m_wStrikeCount == 0`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L551) **if_statement** `if ( pAnimCont->m_wStrikeCount == 0 )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L551) **return_statement** `return FALSE;`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L553) **binary_expression** `m_fattTIMER*UNITANIKEY_PERSEC`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L553) **call_expression** `DWORD(m_fattTIMER*UNITANIKEY_PERSEC)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L553) **init_declarator** `dwThisKey = DWORD(m_fattTIMER*UNITANIKEY_PERSEC)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L555) **init_declarator** `dwStrikeKey = pAnimCont->m_sStrikeEff[m_nattSTEP].m_dwFrame`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L556) **binary_expression** `m_nattSTEP < pAnimCont->m_wStrikeCount`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L556) **if_statement** `if ( m_nattSTEP < pAnimCont->m_wStrikeCount )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L558) **binary_expression** `dwThisKey>=dwStrikeKey`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L558) **if_statement** `if ( dwThisKey>=dwStrikeKey )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L560) **call_expression** `GLGaeaClient::GetInstance()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L560) **call_expression** `GLGaeaClient::GetInstance().IsVisibleCV(m_sTargetID)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L560) **if_statement** `if ( GLGaeaClient::GetInstance().IsVisibleCV(m_sTargetID) )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L564) **call_expression** `AttackEffect ( pAnimCont->m_sStrikeEff[m_nattSTEP] )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L567) **update_expression** `m_nattSTEP++`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L571) **return_statement** `return TRUE;`


### GLCrowClient::StartSkillProc — [L574–641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L574-L641)

`void GLCrowClient::StartSkillProc ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L576) **assignment_expression** `m_nattSTEP = 0`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L577) **assignment_expression** `m_fattTIMER = 0.0f`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L579) **call_expression** `GLSkillMan::GetInstance()`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L579) **call_expression** `GLSkillMan::GetInstance().GetData ( m_idACTIVESKILL.wMainID, m_idACTIVESKILL.wSubID )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L579) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( m_idACTIVESKILL.wMainID, m_idACTIVESKILL.wSubID )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L580) **if_statement** `if ( !pSkill )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L580) **return_statement** `return;`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L580) **unary_expression** `!pSkill`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L584) **assignment_expression** `m_vDir = UpdateSkillDirection ( m_vPos, m_vDir, m_idACTIVESKILL, m_vTARPOS, m_sTARIDS )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L584) **call_expression** `UpdateSkillDirection ( m_vPos, m_vDir, m_idACTIVESKILL, m_vTARPOS, m_sTARIDS )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L586) **init_declarator** `&sATTACK = m_pCrowData->m_sCrowAttack[m_dwAType]`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L587) **call_expression** `m_pSkinChar->findanicontnode ( sATTACK.strAniFile.c_str() )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L587) **call_expression** `sATTACK.strAniFile.c_str()`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L587) **init_declarator** `* pAniContNode = m_pSkinChar->findanicontnode ( sATTACK.strAniFile.c_str() )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L588) **if_statement** `if ( !pAniContNode )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L588) **return_statement** `return;`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L588) **unary_expression** `!pAniContNode`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L590) **init_declarator** `emStrikePiece = pAniContNode->pAnimCont->m_sStrikeEff[0].m_emPiece`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L596) **if_statement** `if ( RANPARAM::bHideSkillEffect )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L596) **return_statement** `return;`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L600) **binary_expression** `pSkill->m_sEXT_DATA.emSELFBODY==SKILL::EMTIME_FIRST`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L600) **if_statement** `if ( pSkill->m_sEXT_DATA.emSELFBODY==SKILL::EMTIME_FIRST )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L601) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L601) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffBody ( pSkill->m_sEXT_DATA.GETSELFBODY(emELMT), &sTARG, &m_vDir )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L601) **call_expression** `pSkill->m_sEXT_DATA.GETSELFBODY(emELMT)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L604) **assignment_expression** `sStrike.m_emPiece = emStrikePiece`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L605) **assignment_expression** `sStrike.m_emEffect = EMSF_TARGET`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L606) **assignment_expression** `sStrike.m_dwFrame = 0`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L608) **binary_expression** `pSkill->m_sEXT_DATA.emSELFZONE01==SKILL::EMTIME_FIRST`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L608) **if_statement** `if ( pSkill->m_sEXT_DATA.emSELFZONE01==SKILL::EMTIME_FIRST )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L609) **call_expression** `SK_EFF_SELFZONE ( sStrike, pSkill->m_sEXT_DATA.emSELFZONE01_POS, pSkill->m_sEXT_DATA.GETSELFZONE01(emELMT), &sTARG )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L609) **call_expression** `pSkill->m_sEXT_DATA.GETSELFZONE01(emELMT)`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L611) **binary_expression** `pSkill->m_sEXT_DATA.emSELFZONE02==SKILL::EMTIME_FIRST`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L611) **if_statement** `if ( pSkill->m_sEXT_DATA.emSELFZONE02==SKILL::EMTIME_FIRST )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L612) **call_expression** `SK_EFF_SELFZONE ( sStrike, pSkill->m_sEXT_DATA.emSELFZONE02_POS, pSkill->m_sEXT_DATA.GETSELFZONE02(emELMT), &sTARG )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L612) **call_expression** `pSkill->m_sEXT_DATA.GETSELFZONE02(emELMT)`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L614) **binary_expression** `pSkill->m_sEXT_DATA.emSELFZONE03==SKILL::EMTIME_FIRST`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L614) **if_statement** `if ( pSkill->m_sEXT_DATA.emSELFZONE03==SKILL::EMTIME_FIRST )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L615) **call_expression** `SK_EFF_SELFZONE ( sStrike, pSkill->m_sEXT_DATA.emSELFZONE03_POS, pSkill->m_sEXT_DATA.GETSELFZONE03(emELMT), &sTARG )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L615) **call_expression** `pSkill->m_sEXT_DATA.GETSELFZONE03(emELMT)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L617) **binary_expression** `pSkill->m_sBASIC.emIMPACT_TAR == TAR_SPEC`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L617) **if_statement** `if( pSkill->m_sBASIC.emIMPACT_TAR == TAR_SPEC )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L621) **binary_expression** `i<m_wTARNUM`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L621) **for_statement** `for ( WORD i=0; i<m_wTARNUM; ++i )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L621) **init_declarator** `i=0`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L621) **update_expression** `++i`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L624) **assignment_expression** `sTARGET.emCrow = m_sTARIDS[i].GETCROW()`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L624) **call_expression** `m_sTARIDS[i].GETCROW()`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L625) **assignment_expression** `sTARGET.dwID = m_sTARIDS[i].GETID()`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L625) **call_expression** `m_sTARIDS[i].GETID()`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L627) **call_expression** `GLGaeaClient::GetInstance()`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L627) **call_expression** `GLGaeaClient::GetInstance().IsVisibleCV(sTARGET)`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L627) **continue_statement** `continue;`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L627) **if_statement** `if ( !GLGaeaClient::GetInstance().IsVisibleCV(sTARGET) )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L627) **unary_expression** `!GLGaeaClient::GetInstance().IsVisibleCV(sTARGET)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L628) **assignment_expression** `sTARGET.vPos = GLGaeaClient::GetInstance().GetTargetPos(sTARGET)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L628) **call_expression** `GLGaeaClient::GetInstance()`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L628) **call_expression** `GLGaeaClient::GetInstance().GetTargetPos(sTARGET)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L630) **binary_expression** `pSkill->m_sEXT_DATA.emTARGZONE01==SKILL::EMTIME_FIRST`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L630) **if_statement** `if ( pSkill->m_sEXT_DATA.emTARGZONE01==SKILL::EMTIME_FIRST )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L631) **call_expression** `SK_EFF_TARZONE ( sTARGET, pSkill->m_sEXT_DATA.emTARGZONE01_POS, pSkill->m_sEXT_DATA.GETTARGZONE01(emELMT) )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L631) **call_expression** `pSkill->m_sEXT_DATA.GETTARGZONE01(emELMT)`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L633) **binary_expression** `pSkill->m_sEXT_DATA.emTARGZONE02==SKILL::EMTIME_FIRST`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L633) **if_statement** `if ( pSkill->m_sEXT_DATA.emTARGZONE02==SKILL::EMTIME_FIRST )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L634) **call_expression** `SK_EFF_TARZONE ( sTARGET, pSkill->m_sEXT_DATA.emTARGZONE02_POS, pSkill->m_sEXT_DATA.GETTARGZONE02(emELMT) )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L634) **call_expression** `pSkill->m_sEXT_DATA.GETTARGZONE02(emELMT)`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L636) **binary_expression** `pSkill->m_sEXT_DATA.emTARGZONE03==SKILL::EMTIME_FIRST`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L636) **if_statement** `if ( pSkill->m_sEXT_DATA.emTARGZONE03==SKILL::EMTIME_FIRST )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L637) **call_expression** `SK_EFF_TARZONE ( sTARGET, pSkill->m_sEXT_DATA.emTARGZONE03_POS, pSkill->m_sEXT_DATA.GETTARGZONE03(emELMT) )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L637) **call_expression** `pSkill->m_sEXT_DATA.GETTARGZONE03(emELMT)`


### GLCrowClient::SKT_EFF_HOLDOUT — [L643–690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L643-L690)

`void GLCrowClient::SKT_EFF_HOLDOUT ( STARGETID sTarget , DWORD dwDamageFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L645) **binary_expression** `i<SKILLFACT_SIZE`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L645) **for_statement** `for ( int i=0; i<SKILLFACT_SIZE; ++i )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L645) **init_declarator** `i=0`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L645) **update_expression** `++i`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L647) **init_declarator** `&sSKEFF = m_sSKILLFACT[i]`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L648) **binary_expression** `sSKEFF.sNATIVEID==NATIVEID_NULL()`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L648) **call_expression** `NATIVEID_NULL()`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L648) **continue_statement** `continue;`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L648) **if_statement** `if ( sSKEFF.sNATIVEID==NATIVEID_NULL() )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L650) **call_expression** `GLSkillMan::GetInstance()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L650) **call_expression** `GLSkillMan::GetInstance().GetData ( sSKEFF.sNATIVEID.wMainID, sSKEFF.sNATIVEID.wSubID )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L650) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( sSKEFF.sNATIVEID.wMainID, sSKEFF.sNATIVEID.wSubID )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L651) **continue_statement** `continue;`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L651) **if_statement** `if ( !pSkill )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L651) **unary_expression** `!pSkill`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L653) **call_expression** `pSkill->m_sEXT_DATA.strHOLDOUT.empty()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L653) **if_statement** `if ( !pSkill->m_sEXT_DATA.strHOLDOUT.empty() )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L653) **unary_expression** `!pSkill->m_sEXT_DATA.strHOLDOUT.empty()`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L656) **call_expression** `pSkill->m_sAPPLY.IsSpec( EMSPECA_PSY_DAMAGE_REDUCE )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L656) **if_statement** `if ( (pSkill->m_sAPPLY.IsSpec( EMSPECA_PSY_DAMAGE_REDUCE ) && !( dwDamageFlag & DAMAGE_TYPE_PSY_REDUCE) ) )`
- [L656–657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L656-L657) **binary_expression** `pSkill->m_sAPPLY.IsSpec( EMSPECA_PSY_DAMAGE_REDUCE ) && !( dwDamageFlag & DAMAGE_TYPE_PSY_REDUCE)`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L657) **binary_expression** `dwDamageFlag & DAMAGE_TYPE_PSY_REDUCE`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L657) **unary_expression** `!( dwDamageFlag & DAMAGE_TYPE_PSY_REDUCE)`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L658) **continue_statement** `continue;`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L660) **call_expression** `pSkill->m_sAPPLY.IsSpec( EMSPECA_MAGIC_DAMAGE_REDUCE )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L660) **if_statement** `if ( (pSkill->m_sAPPLY.IsSpec( EMSPECA_MAGIC_DAMAGE_REDUCE ) && !( dwDamageFlag & DAMAGE_TYPE_MAGIC_REDUCE) ) )`
- [L660–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L660-L661) **binary_expression** `pSkill->m_sAPPLY.IsSpec( EMSPECA_MAGIC_DAMAGE_REDUCE ) && !( dwDamageFlag & DAMAGE_TYPE_MAGIC_REDUCE)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L661) **binary_expression** `dwDamageFlag & DAMAGE_TYPE_MAGIC_REDUCE`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L661) **unary_expression** `!( dwDamageFlag & DAMAGE_TYPE_MAGIC_REDUCE)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L662) **continue_statement** `continue;`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L664) **call_expression** `pSkill->m_sAPPLY.IsSpec( EMSPECA_PSY_DAMAGE_REFLECTION )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L664) **if_statement** `if ( (pSkill->m_sAPPLY.IsSpec( EMSPECA_PSY_DAMAGE_REFLECTION ) && !( dwDamageFlag & DAMAGE_TYPE_PSY_REFLECTION) ) )`
- [L664–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L664-L665) **binary_expression** `pSkill->m_sAPPLY.IsSpec( EMSPECA_PSY_DAMAGE_REFLECTION ) && !( dwDamageFlag & DAMAGE_TYPE_PSY_REFLECTION)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L665) **binary_expression** `dwDamageFlag & DAMAGE_TYPE_PSY_REFLECTION`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L665) **unary_expression** `!( dwDamageFlag & DAMAGE_TYPE_PSY_REFLECTION)`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L666) **continue_statement** `continue;`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L668) **call_expression** `pSkill->m_sAPPLY.IsSpec( EMSPECA_MAGIC_DAMAGE_REFLECTION )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L668) **if_statement** `if ( (pSkill->m_sAPPLY.IsSpec( EMSPECA_MAGIC_DAMAGE_REFLECTION ) && !( dwDamageFlag & DAMAGE_TYPE_MAGIC_REFLECTION) ) )`
- [L668–669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L668-L669) **binary_expression** `pSkill->m_sAPPLY.IsSpec( EMSPECA_MAGIC_DAMAGE_REFLECTION ) && !( dwDamageFlag & DAMAGE_TYPE_MAGIC_REFLECTION)`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L669) **binary_expression** `dwDamageFlag & DAMAGE_TYPE_MAGIC_REFLECTION`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L669) **unary_expression** `!( dwDamageFlag & DAMAGE_TYPE_MAGIC_REFLECTION)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L670) **continue_statement** `continue;`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L673) **call_expression** `pSkill->m_sEXT_DATA.strHOLDOUT.c_str()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L673) **init_declarator** `* szZONE_EFF = pSkill->m_sEXT_DATA.strHOLDOUT.c_str()`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L675) **binary_expression** `sTarget.vPos - m_vPos`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L675) **init_declarator** `vDIR = sTarget.vPos - m_vPos`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L677) **init_declarator** `vDIR_ORG(1,0,0)`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L678) **call_expression** `DXGetThetaYFromDirection ( vDIR, vDIR_ORG )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L678) **init_declarator** `fdir_y = DXGetThetaYFromDirection ( vDIR, vDIR_ORG )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L681) **call_expression** `D3DXMatrixRotationY ( &matTrans, fdir_y )`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L682) **assignment_expression** `matTrans._41 = m_vPos.x`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L683) **assignment_expression** `matTrans._42 = m_vPos.y`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L684) **assignment_expression** `matTrans._43 = m_vPos.z`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L687) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L687) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( szZONE_EFF, matTrans, &sTarget )`


### GLCrowClient::SK_EFF_SELFZONE — [L693–728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L693-L728)

`DxEffSingleGroup* GLCrowClient::SK_EFF_SELFZONE ( const SANIMSTRIKE &sStrikeEff, const SKILL::EMEFFECTPOS emPOS, const char* const szZONE_EFF, STARGETID *pTarget )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L699) **init_declarator** `bTRANS(FALSE)`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L700) **binary_expression** `emPOS == SKILL::EMPOS_STRIKE`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L700) **if_statement** `if ( emPOS == SKILL::EMPOS_STRIKE )`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L703) **binary_expression** `m_vDir * 60.0f`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L703) **binary_expression** `m_vPos + m_vDir * 60.0f`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L703) **init_declarator** `vTARPOS = m_vPos + m_vDir * 60.0f`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L706) **init_declarator** `vOUT(0.0f,0.0f,0.0f)`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L707) **call_expression** `STRIKE_SELECT::SelectStrike( m_pSkinChar, vTARPOS, vOUT, sStrikeEff )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L707) **init_declarator** `bOk = STRIKE_SELECT::SelectStrike( m_pSkinChar, vTARPOS, vOUT, sStrikeEff )`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L708) **if_statement** `if ( bOk )`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L710) **assignment_expression** `bTRANS = TRUE`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L712) **call_expression** `D3DXMatrixTranslation ( &matTrans, vOUT.x, vOUT.y, vOUT.z )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L717) **if_statement** `if ( !bTRANS )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L717) **unary_expression** `!bTRANS`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L719) **assignment_expression** `bTRANS = TRUE`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L722) **binary_expression** `D3DX_PI/2.0f`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L722) **call_expression** `D3DXMatrixRotationY ( &matYRot, D3DX_PI/2.0f )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L723) **assignment_expression** `matTrans = matYRot * m_matTrans`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L723) **binary_expression** `matYRot * m_matTrans`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L727) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L727) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( szZONE_EFF, matTrans, pTarget )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L727) **return_statement** `return DxEffGroupPlayer::GetInstance().NewEffGroup ( szZONE_EFF, matTrans, pTarget );`


### GLCrowClient::SK_EFF_TARZONE — [L731–766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L731-L766)

`DxEffSingleGroup* GLCrowClient::SK_EFF_TARZONE ( const STARGETID &_sTarget, const SKILL::EMEFFECTPOS emPOS, const char* const szZONE_EFF )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L734) **init_declarator** `sTarget = _sTarget`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L737) **init_declarator** `bTRANS(FALSE)`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L738) **binary_expression** `emPOS == SKILL::EMPOS_STRIKE`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L738) **if_statement** `if ( emPOS == SKILL::EMPOS_STRIKE )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L740) **call_expression** `GLGaeaClient::GetInstance()`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L740) **call_expression** `GLGaeaClient::GetInstance().GetSkinChar ( sTarget )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L740) **init_declarator** `* pSkin = GLGaeaClient::GetInstance().GetSkinChar ( sTarget )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L743) **binary_expression** `m_vPos.y+15`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L743) **init_declarator** `vTARPOS ( m_vPos.x, m_vPos.y+15, m_vPos.z )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L746) **init_declarator** `vOUT(0.0f,0.0f,0.0f)`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L747) **call_expression** `STRIKE_SELECT::SelectArrow( pSkin, vTARPOS, vOUT )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L747) **init_declarator** `bOk = STRIKE_SELECT::SelectArrow( pSkin, vTARPOS, vOUT )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L748) **if_statement** `if ( bOk )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L750) **assignment_expression** `bTRANS = TRUE`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L752) **call_expression** `D3DXMatrixTranslation ( &matTrans, vOUT.x, vOUT.y, vOUT.z )`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L753) **assignment_expression** `sTarget.vPos = vTARPOS`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L758) **if_statement** `if ( !bTRANS )`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L758) **unary_expression** `!bTRANS`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L760) **assignment_expression** `bTRANS = TRUE`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L761) **call_expression** `D3DXMatrixTranslation ( &matTrans, sTarget.vPos.x, sTarget.vPos.y, sTarget.vPos.z )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L765) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L765) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( szZONE_EFF, matTrans, &sTarget )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L765) **return_statement** `return DxEffGroupPlayer::GetInstance().NewEffGroup ( szZONE_EFF, matTrans, &sTarget );`


### GLCrowClient::SK_EFF_TARG — [L768–851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L768-L851)

`void GLCrowClient::SK_EFF_TARG ( const PGLSKILL pSkill, const SANIMSTRIKE &sStrikeEff, const STARGETID &_sTarget )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L771) **init_declarator** `sTarget = _sTarget`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L774) **init_declarator** `bTRANS(FALSE)`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L775) **binary_expression** `pSkill->m_sEXT_DATA.emTARG_POSA == SKILL::EMPOS_STRIKE`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L775) **if_statement** `if ( pSkill->m_sEXT_DATA.emTARG_POSA == SKILL::EMPOS_STRIKE )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L778) **binary_expression** `sTarget.vPos.y+15`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L778) **init_declarator** `vSTRPOS ( sTarget.vPos.x, sTarget.vPos.y+15, sTarget.vPos.z )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L780) **binary_expression** `vSTRPOS - m_vPos`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L780) **init_declarator** `vDir = vSTRPOS - m_vPos`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L781) **call_expression** `D3DXVec3Length ( &vDir )`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L781) **init_declarator** `fLength = D3DXVec3Length ( &vDir )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L783) **call_expression** `D3DXVec3Normalize ( &vDir, &vDir )`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L784) **binary_expression** `m_vPos + vDir*fLength * 10.0f`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L784) **binary_expression** `vDir*fLength`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L784) **binary_expression** `vDir*fLength * 10.0f`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L784) **init_declarator** `vSTRPAR = m_vPos + vDir*fLength * 10.0f`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L787) **init_declarator** `vOUT(0.0f,0.0f,0.0f)`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L788) **call_expression** `STRIKE_SELECT::SelectStrike( m_pSkinChar, vSTRPAR, vOUT, sStrikeEff )`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L788) **init_declarator** `bOk = STRIKE_SELECT::SelectStrike( m_pSkinChar, vSTRPAR, vOUT, sStrikeEff )`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L789) **if_statement** `if ( bOk )`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L791) **assignment_expression** `bTRANS = TRUE`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L792) **call_expression** `D3DXMatrixTranslation ( &matTrans, vOUT.x, vOUT.y, vOUT.z )`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L797) **if_statement** `if ( !bTRANS )`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L797) **unary_expression** `!bTRANS`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L799) **assignment_expression** `bTRANS = TRUE`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L802) **binary_expression** `D3DX_PI/2.0f`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L802) **call_expression** `D3DXMatrixRotationY ( &matYRot, D3DX_PI/2.0f )`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L803) **assignment_expression** `matTrans = matYRot * m_matTrans`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L803) **binary_expression** `matYRot * m_matTrans`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L807) **init_declarator** `bIMPACT(FALSE)`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L808) **binary_expression** `pSkill->m_sEXT_DATA.emTARG_POSB == SKILL::EMPOS_STRIKE`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L808) **if_statement** `if ( pSkill->m_sEXT_DATA.emTARG_POSB == SKILL::EMPOS_STRIKE )`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L810) **call_expression** `GLGaeaClient::GetInstance()`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L810) **call_expression** `GLGaeaClient::GetInstance().GetSkinChar ( sTarget )`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L810) **init_declarator** `* pSkin = GLGaeaClient::GetInstance().GetSkinChar ( sTarget )`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L811) **if_statement** `if ( !pSkin )`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L811) **return_statement** `return;`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L811) **unary_expression** `!pSkin`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L814) **binary_expression** `m_vPos.y+15`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L814) **init_declarator** `vTARPOS ( m_vPos.x, m_vPos.y+15, m_vPos.z )`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L817) **init_declarator** `vOUT(0.0f,0.0f,0.0f)`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L818) **call_expression** `STRIKE_SELECT::SelectArrow( pSkin, vTARPOS, vOUT )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L818) **init_declarator** `bOk = STRIKE_SELECT::SelectArrow( pSkin, vTARPOS, vOUT )`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L819) **if_statement** `if ( bOk )`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L821) **assignment_expression** `bIMPACT = TRUE`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L822) **assignment_expression** `sTarget.vPos = vOUT`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L826) **if_statement** `if ( !bIMPACT )`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L826) **unary_expression** `!bIMPACT`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L832) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L832) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( pSkill->m_sEXT_DATA.GETTARG(emELMT), matTrans, &sTarget )`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L832) **call_expression** `pSkill->m_sEXT_DATA.GETTARG(emELMT)`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L832) **init_declarator** `* pEffSingleG = DxEffGroupPlayer::GetInstance().NewEffGroup ( pSkill->m_sEXT_DATA.GETTARG(emELMT), matTrans, &sTarget )`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L833) **if_statement** `if ( !pEffSingleG )`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L833) **return_statement** `return;`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L833) **unary_expression** `!pEffSingleG`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L836) **binary_expression** `pSkill->m_sEXT_DATA.emTARGZONE01==SKILL::EMTIME_TARG_OVR`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L836) **if_statement** `if ( pSkill->m_sEXT_DATA.emTARGZONE01==SKILL::EMTIME_TARG_OVR )`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L837) **call_expression** `pEffSingleG->AddEffAfter ( EFFASINGLE, pSkill->m_sEXT_DATA.GETTARGZONE01(emELMT) )`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L837) **call_expression** `pSkill->m_sEXT_DATA.GETTARGZONE01(emELMT)`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L839) **binary_expression** `pSkill->m_sEXT_DATA.emTARGZONE02==SKILL::EMTIME_TARG_OVR`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L839) **if_statement** `if ( pSkill->m_sEXT_DATA.emTARGZONE02==SKILL::EMTIME_TARG_OVR )`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L840) **call_expression** `pEffSingleG->AddEffAfter ( EFFASINGLE, pSkill->m_sEXT_DATA.GETTARGZONE02(emELMT) )`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L840) **call_expression** `pSkill->m_sEXT_DATA.GETTARGZONE02(emELMT)`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L842) **binary_expression** `pSkill->m_sEXT_DATA.emTARGZONE03==SKILL::EMTIME_TARG_OVR`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L842) **if_statement** `if ( pSkill->m_sEXT_DATA.emTARGZONE03==SKILL::EMTIME_TARG_OVR )`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L843) **call_expression** `pEffSingleG->AddEffAfter ( EFFASINGLE, pSkill->m_sEXT_DATA.GETTARGZONE03(emELMT) )`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L843) **call_expression** `pSkill->m_sEXT_DATA.GETTARGZONE03(emELMT)`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L846) **binary_expression** `pSkill->m_sEXT_DATA.emTARGBODY01==SKILL::EMTIME_TARG_OVR`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L846) **if_statement** `if ( pSkill->m_sEXT_DATA.emTARGBODY01==SKILL::EMTIME_TARG_OVR )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L847) **call_expression** `pEffSingleG->AddEffAfter ( EFFABODY, pSkill->m_sEXT_DATA.GETTARGBODY01(emELMT) )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L847) **call_expression** `pSkill->m_sEXT_DATA.GETTARGBODY01(emELMT)`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L849) **binary_expression** `pSkill->m_sEXT_DATA.emTARGBODY02==SKILL::EMTIME_TARG_OVR`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L849) **if_statement** `if ( pSkill->m_sEXT_DATA.emTARGBODY02==SKILL::EMTIME_TARG_OVR )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L850) **call_expression** `pEffSingleG->AddEffAfter ( EFFABODY, pSkill->m_sEXT_DATA.GETTARGBODY02(emELMT) )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L850) **call_expression** `pSkill->m_sEXT_DATA.GETTARGBODY02(emELMT)`


### GLCrowClient::SkillEffect — [L853–1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L853-L1181)

`void GLCrowClient::SkillEffect ( const SANIMSTRIKE &sStrikeEff )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L855) **call_expression** `GLSkillMan::GetInstance()`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L855) **call_expression** `GLSkillMan::GetInstance().GetData ( m_idACTIVESKILL.wMainID, m_idACTIVESKILL.wSubID )`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L855) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( m_idACTIVESKILL.wMainID, m_idACTIVESKILL.wSubID )`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L856) **if_statement** `if ( !pSkill )`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L856) **return_statement** `return;`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L856) **unary_expression** `!pSkill`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L859) **if_statement** `if ( RANPARAM::bHideSkillEffect )`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L859) **return_statement** `return;`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L862) **binary_expression** `sStrikeEff.m_emPiece == PIECE_LHAND`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L862) **binary_expression** `sStrikeEff.m_emPiece == PIECE_RHAND`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L862) **binary_expression** `sStrikeEff.m_emPiece == PIECE_RHAND \|\| sStrikeEff.m_emPiece == PIECE_LHAND`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L862) **if_statement** `if ( sStrikeEff.m_emPiece == PIECE_RHAND \|\| sStrikeEff.m_emPiece == PIECE_LHAND )`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L864) **if_statement** `if ( m_pSkinChar->m_pAttBone[PIECE_RHAND] )`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L865) **call_expression** `m_pSkinChar->m_pAttBone[PIECE_RHAND]->SELECTANI( AN_ABL_ATTACK, AN_SUB_NONE )`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L867) **if_statement** `if ( m_pSkinChar->m_pAttBone[PIECE_LHAND] )`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L868) **call_expression** `m_pSkinChar->m_pAttBone[PIECE_LHAND]->SELECTANI( AN_ABL_ATTACK, AN_SUB_NONE )`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L872) **if_statement** `if ( m_pSkinChar->m_pAttBone[sStrikeEff.m_emPiece] )`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L873) **call_expression** `m_pSkinChar->m_pAttBone[sStrikeEff.m_emPiece]->SELECTANI( AN_ABL_ATTACK, AN_SUB_NONE )`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L882) **binary_expression** `pSkill->m_sBASIC.emIMPACT_TAR == TAR_ZONE`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L882) **if_statement** `if ( pSkill->m_sBASIC.emIMPACT_TAR == TAR_ZONE )`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L884) **binary_expression** `pSkill->m_sEXT_DATA.emTARG == EMTIME_IMPACT`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L884) **if_statement** `if ( pSkill->m_sEXT_DATA.emTARG == EMTIME_IMPACT )`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L886) **call_expression** `D3DXMatrixTranslation ( &matTrans, m_vTARPOS.x, m_vTARPOS.y, m_vTARPOS.z )`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L887) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L887) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( pSkill->m_sEXT_DATA.GETSELFZONE01(emELMT), matTrans )`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L887) **call_expression** `pSkill->m_sEXT_DATA.GETSELFZONE01(emELMT)`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L887) **init_declarator** `* pEffSingleG = DxEffGroupPlayer::GetInstance().NewEffGroup ( pSkill->m_sEXT_DATA.GETSELFZONE01(emELMT), matTrans )`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L888) **if_statement** `if ( pEffSingleG )`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.cpp#L890) **binary_expression** `pSkill->m_sEXT_DATA.emTARGZONE01==EMTIME_TARG_OVR`
