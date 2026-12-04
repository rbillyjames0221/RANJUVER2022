# RanSource/Lib_Client/G-Logic/GLPetClient.cpp — part 1

[Back to file index](GLPetClient.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L2) `GLPetClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPetClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L3) `GLGaeaClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L4) `GLContrlMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlMsg.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L5) `DxGlobalStage.h` — basename-candidate: [RanSource/Lib_Client/DxGlobalStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L6) `GLItemMan.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L7) `../Lib_ClientUI/Interface/InnerInterface.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/InnerInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterface.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L8) `../Lib_ClientUI/Interface/UITextcontrol.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/UITextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UITextControl.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L9) `../Lib_ClientUI/Interface/GameTextcontrol.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/GameTextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GameTextControl.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L10) `DxEffGroupPlayer.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L11) `DxShadowMap.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxShadowMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxShadowMap.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L12) `DxEnvironment.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxEnvironment.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L13) `GLStrikeM.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLStrikeM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L14) `GLStrikeSelector.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLStrikeSelector.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeSelector.h)


## Conditional compilation and directives
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L68) `#ifdef TH_PARAM`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L76) `#endif`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L82) `#ifdef TH_PARAM`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L84) `#endif`


## Function list
- [L18–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L18-L77) `GLPetClient::GLPetClient(void) : m_pd3dDevice(NULL), m_pSkinChar(NULL), m_vDir(D3DXVECTOR3(0,0,-1)), m_vDirOrig(D3DXVECTOR3(0,0,-1)), m_vPos(D3DXVECTOR3(0,0,0)), m_vMax(6,20,6), m_vMin(-6,0,-6), m_fHeight(20.f), m_vMaxOrg(6,20,6), m_vMinOrg(-6,0,-6), m_pOwner(NULL), m_bValid(false), /*dual pet skill, Juver, 2017/12/27 */ m_bSkillProcessing_A(false), m_bSkillProcessing_B(false), m_dwActionFlag(0), m_fIdleTimer(0.0f), m_fAttackTimer(0.0f), m_sPetCrowID(NATIVEID_NULL()), m_wColorTEMP(0), m_wStyleTEMP(0), m_bEnableSytle(FALSE), m_bEnableColor(FALSE), m_bCannotPickUpItem(false), m_bCannotPickUpPileItem(false), m_hCheckStrDLL( NULL ), m_pCheckString( NULL ), m_vRandPos(0.0f,0.0f,0.0f)` → [`GLPetClient`](../../../symbols/90.md#sym-90d641780bdcbb11a8e688c79de0124a73510cf8)
- [L79–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L79-L85) `GLPetClient::~GLPetClient(void)` → [`~GLPetClient`](../../../symbols/3d.md#sym-3d42eda9c347d434f4ff52533313758fe82724cc)
- [L87–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L87-L116) `HRESULT GLPetClient::Create ( const PGLPET pPetData, D3DXVECTOR3 vPos, D3DXVECTOR3 vDir, NavigationMesh* pNavi, LPDIRECT3DDEVICEQ pd3dDevice )` → [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L118–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L118-L171) `HRESULT GLPetClient::SkinLoad ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`SkinLoad`](../../../symbols/11.md#sym-118c443de857f36c1c1de8747f2e223434c329b7)
- [L173–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L173-L176) `HRESULT GLPetClient::UpdateAnimation ( float fTime, float fElapsedTime )` → [`UpdateAnimation`](../../../symbols/9c.md#sym-9c65fac521a639af4272637e1bab143627b4db06)
- [L178–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L178-L245) `HRESULT GLPetClient::UpdateSuit ( BOOL bChangeStyle )` → [`UpdateSuit`](../../../symbols/48.md#sym-48787b7563f30022c277208670d0bd3e8b2bdd48)
- [L247–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L247-L277) `void GLPetClient::SetMoveState ( BOOL bRun = TRUE )` → [`SetMoveState`](../../../symbols/c3.md#sym-c3b0a2aa9f1d69145aabde74790218215e9c08be)
- [L279–528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L279-L528) `HRESULT GLPetClient::UpdatePetState ( float fTime, float fElapsedTime )` → [`UpdatePetState`](../../../symbols/0a.md#sym-0ab19a367de44e292ba8e24b7e074fd9ad028495)
- [L530–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L530-L551) `EM_FIELDITEM_STATE GLPetClient::IsInsertableInven ( STARGETID sTar )` → [`IsInsertableInven`](../../../symbols/95.md#sym-95a7a862f6e103e31e3d95cf1e5224349e349331)
- [L553–569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L553-L569) `bool GLPetClient::CheckSkill ( SNATIVEID sSkillID )` → [`CheckSkill`](../../../symbols/7c.md#sym-7c56797a340cce9a5b21e687840530f3307d99f6)
- [L571–586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L571-L586) `float GLPetClient::GetSkillDelayPercent ( SNATIVEID sSkillID )` → [`GetSkillDelayPercent`](../../../symbols/2a.md#sym-2aa26b927e156636dab4794302ed2f1a99ed0917)
- [L588–599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L588-L599) `void GLPetClient::AccountSkill ( SNATIVEID sSkillID )` → [`AccountSkill`](../../../symbols/07.md#sym-0732643a1a7285ca5081c2cb4a55c821016cc691)
- [L601–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L601-L616) `void GLPetClient::UpdateSkillDelay ( float fElapsedTime )` → [`UpdateSkillDelay`](../../../symbols/a6.md#sym-a68da248f8c78ddd56680294cef62dd36a81db30)
- [L618–688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L618-L688) `HRESULT GLPetClient::FrameMove( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L690–710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L690-L710) `HRESULT GLPetClient::Render( LPDIRECT3DDEVICEQ pd3dDevice )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L712–725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L712-L725) `HRESULT GLPetClient::RenderShadow ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RenderShadow`](../../../symbols/db.md#sym-db506d1a66d0a71779d60b24885a4e9c7f0d7504)
- [L727–740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L727-L740) `HRESULT GLPetClient::RenderReflect( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RenderReflect`](../../../symbols/15.md#sym-1552fc03855191da16e277fb4d54e948b4da8186)
- [L742–752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L742-L752) `HRESULT GLPetClient::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L754–764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L754-L764) `HRESULT GLPetClient::InvalidateDeviceObjects ()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L766–812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L766-L812) `HRESULT GLPetClient::DeleteDeviceObjects ()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L815–849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L815-L849) `DxEffSingleGroup* GLPetClient::SK_EFF_SELFZONE ( const SANIMSTRIKE &sStrikeEff, const SKILL::EMEFFECTPOS emPOS, const char* const szZONE_EFF, STARGETID *pTarget )` → [`SK_EFF_SELFZONE`](../../../symbols/dc.md#sym-dc4da5a6ebd67c773ddafd7f579ba3107cd072e0)
- [L854–865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L854-L865) `void GLPetClient::StyleInitData()` → [`StyleInitData`](../../../symbols/b4.md#sym-b4bb44d2769c2d6579923be5f94fa76993d9ed00)
- [L867–878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L867-L878) `void GLPetClient::ColorInitData()` → [`ColorInitData`](../../../symbols/c6.md#sym-c61e8f6dc57d54bf0b693fbfaa4d18d9f291711d)
- [L880–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L880-L891) `void GLPetClient::StyleChange( WORD wStyle )` → [`StyleChange`](../../../symbols/59.md#sym-596fc9c03126bcef553c0e62c4efb144f0f39424)
- [L893–898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L893-L898) `void GLPetClient::ColorChange( WORD wColor )` → [`ColorChange`](../../../symbols/dd.md#sym-dd5f75a8d9a9b62790c51434cdce0d82d54f6182)
- [L900–931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L900-L931) `void GLPetClient::StyleUpdate()` → [`StyleUpdate`](../../../symbols/75.md#sym-759a41a151b04a8eaf53d0612e234c6327ab515b)
- [L933–946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L933-L946) `void GLPetClient::ColorUpdate()` → [`ColorUpdate`](../../../symbols/9e.md#sym-9e94138391efdb741f50cd2fbc22f1af872ba96d)
- [L948–977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L948-L977) `void GLPetClient::MakeAniSubKey ( float fTime )` → [`MakeAniSubKey`](../../../symbols/45.md#sym-45e8522db1cdeea747d2c7a27c013794e8369c4a)
- [L979–983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L979-L983) `void GLPetClient::GetSkinAABB( D3DXVECTOR3& vMin, D3DXVECTOR3& vMax )` → [`GetSkinAABB`](../../../symbols/2f.md#sym-2fa9959be96a8c54de7c9c6f52df5463be5bdfae)
- [L985–989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L985-L989) `float GLPetClient::GetSkinScale()` → [`GetSkinScale`](../../../symbols/a1.md#sym-a1ea0aa1f2696a5f369180765f05e982fd28b174)
- [L991–995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L991-L995) `float GLPetClient::GetSkinHeight()` → [`GetSkinHeight`](../../../symbols/69.md#sym-696404ad84a9f228c9d929e67842cb84d4c177a2)


### GLPetClient::GLPetClient — [L18–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L18-L77)

`GLPetClient::GLPetClient(void) : m_pd3dDevice(NULL), m_pSkinChar(NULL), m_vDir(D3DXVECTOR3(0,0,-1)), m_vDirOrig(D3DXVECTOR3(0,0,-1)), m_vPos(D3DXVECTOR3(0,0,0)), m_vMax(6,20,6), m_vMin(-6,0,-6), m_fHeight(20.f), m_vMaxOrg(6,20,6), m_vMinOrg(-6,0,-6), m_pOwner(NULL), m_bValid(false), /*dual pet skill, Juver, 2017/12/27 */ m_bSkillProcessing_A(false), m_bSkillProcessing_B(false), m_dwActionFlag(0), m_fIdleTimer(0.0f), m_fAttackTimer(0.0f), m_sPetCrowID(NATIVEID_NULL()), m_wColorTEMP(0), m_wStyleTEMP(0), m_bEnableSytle(FALSE), m_bEnableColor(FALSE), m_bCannotPickUpItem(false), m_bCannotPickUpPileItem(false), m_hCheckStrDLL( NULL ), m_pCheckString( NULL ), m_vRandPos(0.0f,0.0f,0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L22) **call_expression** `D3DXVECTOR3(0,0,-1)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L23) **call_expression** `D3DXVECTOR3(0,0,-1)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L24) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L44) **call_expression** `NATIVEID_NULL()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L56) **binary_expression** `sizeof(WORD)*3`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L56) **call_expression** `SecureZeroMemory ( m_wAniSub,sizeof(WORD)*3 )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L56) **sizeof_expression** `sizeof(WORD)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L59) **call_expression** `m_vecDroppedItems_A.reserve(50)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L60) **call_expression** `m_vecDroppedItems_B.reserve(50)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L62) **call_expression** `m_sSkillTARGET.RESET ()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L64) **call_expression** `m_SKILLDELAY.clear()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L66) **call_expression** `m_sPetSkinPackState.Init()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L69) **call_expression** `LoadLibrary("<string>")`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L69) **init_declarator** `m_hCheckStrDLL = LoadLibrary("<string>")`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L71) **if_statement** `if ( m_hCheckStrDLL )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L73) **assignment_expression** `m_pCheckString = ( BOOL (_stdcall*)(CString)) GetProcAddress(m_hCheckStrDLL, "<string>")`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L73) **call_expression** `GetProcAddress(m_hCheckStrDLL, "<string>")`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L73) **cast_expression** `( BOOL (_stdcall*)(CString)) GetProcAddress(m_hCheckStrDLL, "<string>")`


### GLPetClient::~GLPetClient — [L79–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L79-L85)

`GLPetClient::~GLPetClient(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L81) **call_expression** `SAFE_DELETE ( m_pSkinChar )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L83) **call_expression** `FreeLibrary( m_hCheckStrDLL )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L83) **if_statement** `if ( m_hCheckStrDLL )`


### GLPetClient::Create — [L87–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L87-L116)

`HRESULT GLPetClient::Create ( const PGLPET pPetData, D3DXVECTOR3 vPos, D3DXVECTOR3 vDir, NavigationMesh* pNavi, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L89) **binary_expression** `!pNavi \|\| !pd3dDevice`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L89) **if_statement** `if ( !pNavi \|\| !pd3dDevice )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L89) **return_statement** `return E_FAIL;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L89) **unary_expression** `!pNavi`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L89) **unary_expression** `!pd3dDevice`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L91) **assignment_expression** `m_pd3dDevice = pd3dDevice`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L93) **call_expression** `ASSIGN ( *pPetData )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L95) **assignment_expression** `m_vPos = vPos`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L96) **assignment_expression** `m_vDir = vDir`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L97) **assignment_expression** `m_pOwner = GLGaeaClient::GetInstance().GetCharacter ()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L97) **call_expression** `GLGaeaClient::GetInstance()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L97) **call_expression** `GLGaeaClient::GetInstance().GetCharacter ()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L99) **call_expression** `m_actorMove.Create ( pNavi, m_vPos, -1 )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L101) **call_expression** `FAILED ( SkinLoad ( pd3dDevice ) )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L101) **call_expression** `SkinLoad ( pd3dDevice )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L101) **if_statement** `if ( FAILED ( SkinLoad ( pd3dDevice ) ) )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L102) **return_statement** `return E_FAIL;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L104) **call_expression** `UpdateSuit ( TRUE )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L107) **call_expression** `m_pSkinChar->GetAABBBox( m_vMaxOrg, m_vMinOrg )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L108) **assignment_expression** `m_fHeight = m_vMaxOrg.y - m_vMinOrg.y`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L108) **binary_expression** `m_vMaxOrg.y - m_vMinOrg.y`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L110) **assignment_expression** `m_bValid = true`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L112) **call_expression** `ReSetAllSTATE ()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L113) **call_expression** `SetSTATE ( EM_PETACT_STOP )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L115) **return_statement** `return S_OK;`


### GLPetClient::SkinLoad — [L118–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L118-L171)

`HRESULT GLPetClient::SkinLoad ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L120) **binary_expression** `m_sPetID == NATIVEID_NULL()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L120) **call_expression** `NATIVEID_NULL()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L120) **if_statement** `if ( m_sPetID == NATIVEID_NULL() )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L122) **binary_expression** `0&&"<string>"`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L122) **call_expression** `GASSERT ( 0&&"<string>" )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L123) **return_statement** `return E_FAIL;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L126) **init_declarator** `loadPetID = m_sPetID`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L128) **call_expression** `IsUsePetSkinPack()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L128) **if_statement** `if( IsUsePetSkinPack() )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L130) **assignment_expression** `loadPetID = m_sPetSkinPackState.petSkinMobID`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L132) **call_expression** `GLCrowDataMan::GetInstance()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L132) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( loadPetID )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L132) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( loadPetID )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L133) **if_statement** `if ( !pCrowData )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L133) **unary_expression** `!pCrowData`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L135) **call_expression** `GASSERT ( pCrowData )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L136) **return_statement** `return E_FAIL;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L139) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L139-L142) **call_expression** `DxSkinCharDataContainer::GetInstance().LoadData( pCrowData->GetSkinObjFile(), pd3dDevice, TRUE )`
- [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L139-L142) **init_declarator** `* pSkinChar = DxSkinCharDataContainer::GetInstance().LoadData( pCrowData->GetSkinObjFile(), pd3dDevice, TRUE )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L140) **call_expression** `pCrowData->GetSkinObjFile()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L144) **if_statement** `if ( !pSkinChar )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L144) **unary_expression** `!pSkinChar`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L146) **call_expression** `GASSERT ( pSkinChar )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L147) **return_statement** `return E_FAIL;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L150) **call_expression** `SAFE_DELETE(m_pSkinChar)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L151) **assignment_expression** `m_pSkinChar = new DxSkinChar`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L151) **new_expression** `new DxSkinChar`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L152) **call_expression** `m_pSkinChar->SetCharData ( pSkinChar, pd3dDevice )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L157) **call_expression** `IsUsePetSkinPack()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L157) **if_statement** `if( IsUsePetSkinPack() )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L159) **assignment_expression** `m_sPetSkinPackState.bNotFoundGuard = TRUE`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L159) **call_expression** `m_pSkinChar->GETANIAMOUNT( AN_GUARD_N, AN_SUB_NONE )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L159) **if_statement** `if( !m_pSkinChar->GETANIAMOUNT( AN_GUARD_N, AN_SUB_NONE ) )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L159) **unary_expression** `!m_pSkinChar->GETANIAMOUNT( AN_GUARD_N, AN_SUB_NONE )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L160) **assignment_expression** `m_sPetSkinPackState.bNotFoundRun = TRUE`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L160) **call_expression** `m_pSkinChar->GETANIAMOUNT( AN_RUN, AN_SUB_NONE )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L160) **if_statement** `if( !m_pSkinChar->GETANIAMOUNT( AN_RUN, AN_SUB_NONE ) )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L160) **unary_expression** `!m_pSkinChar->GETANIAMOUNT( AN_RUN, AN_SUB_NONE )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L161) **assignment_expression** `m_sPetSkinPackState.bNotFoundWalk = TRUE`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L161) **call_expression** `m_pSkinChar->GETANIAMOUNT( AN_WALK, AN_SUB_NONE )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L161) **if_statement** `if( !m_pSkinChar->GETANIAMOUNT( AN_WALK, AN_SUB_NONE ) )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L161) **unary_expression** `!m_pSkinChar->GETANIAMOUNT( AN_WALK, AN_SUB_NONE )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L163) **assignment_expression** `m_sPetSkinPackState.bNotFoundAttack = TRUE`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L163) **call_expression** `m_pSkinChar->GETANIAMOUNT( AN_ATTACK, AN_SUB_NONE )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L163) **if_statement** `if( !m_pSkinChar->GETANIAMOUNT( AN_ATTACK, AN_SUB_NONE ) )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L163) **unary_expression** `!m_pSkinChar->GETANIAMOUNT( AN_ATTACK, AN_SUB_NONE )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L164) **assignment_expression** `m_sPetSkinPackState.bNotFoundSad = TRUE`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L164) **call_expression** `m_pSkinChar->GETANIAMOUNT( AN_GESTURE, AN_SUB_04 )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L164) **if_statement** `if( !m_pSkinChar->GETANIAMOUNT( AN_GESTURE, AN_SUB_04 ) )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L164) **unary_expression** `!m_pSkinChar->GETANIAMOUNT( AN_GESTURE, AN_SUB_04 )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L168) **call_expression** `m_pSkinChar->SELECTANI ( AN_GUARD_N, AN_SUB_NONE )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L170) **return_statement** `return S_OK;`


### GLPetClient::UpdateAnimation — [L173–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L173-L176)

`HRESULT GLPetClient::UpdateAnimation ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L175) **return_statement** `return S_OK;`


### GLPetClient::UpdateSuit — [L178–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L178-L245)

`HRESULT GLPetClient::UpdateSuit ( BOOL bChangeStyle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L181) **call_expression** `IsUsePetSkinPack()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L181) **if_statement** `if( IsUsePetSkinPack() )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L181) **return_statement** `return S_OK;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L183) **call_expression** `GLCrowDataMan::GetInstance()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L183) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( m_sPetID )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L183) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( m_sPetID )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L184) **if_statement** `if ( !pCrowData )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L184) **return_statement** `return E_FAIL;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L184) **unary_expression** `!pCrowData`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L186) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L186–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L186-L189) **call_expression** `DxSkinCharDataContainer::GetInstance().LoadData( pCrowData->GetSkinObjFile(), m_pd3dDevice, TRUE )`
- [L186–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L186-L189) **init_declarator** `* pSkinChar = DxSkinCharDataContainer::GetInstance().LoadData( pCrowData->GetSkinObjFile(), m_pd3dDevice, TRUE )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L187) **call_expression** `pCrowData->GetSkinObjFile()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L191) **if_statement** `if ( !pSkinChar )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L191) **return_statement** `return E_FAIL;`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L191) **unary_expression** `!pSkinChar`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L193) **call_expression** `GLCONST_PET::GetPetStyle ( m_emTYPE )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L193) **init_declarator** `&sSTYLE = GLCONST_PET::GetPetStyle ( m_emTYPE )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L196) **if_statement** `if ( bChangeStyle )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L198) **binary_expression** `sSTYLE.wSTYLENum > m_wStyle`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L198) **if_statement** `if ( sSTYLE.wSTYLENum > m_wStyle )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L200) **init_declarator** `strSTYLE_CPS = sSTYLE.strSTYLE_CPS[m_wStyle]`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L202) **init_declarator** `pCharPart = NULL`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L203) **assignment_expression** `pCharPart = m_pSkinChar->GetPiece(PIECE_HAIR)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L203) **call_expression** `m_pSkinChar->GetPiece(PIECE_HAIR)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L205) **binary_expression** `pCharPart && strcmp(strSTYLE_CPS.c_str(),pCharPart->m_szFileName)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L205) **call_expression** `strSTYLE_CPS.c_str()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L205) **call_expression** `strcmp(strSTYLE_CPS.c_str(),pCharPart->m_szFileName)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L205) **if_statement** `if ( pCharPart && strcmp(strSTYLE_CPS.c_str(),pCharPart->m_szFileName) )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L207) **call_expression** `m_pSkinChar->SetPiece ( strSTYLE_CPS.c_str(), m_pd3dDevice )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L207) **call_expression** `strSTYLE_CPS.c_str()`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L213) **call_expression** `m_pSkinChar->SetHairColor( m_wColor )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L213) **if_statement** `if ( !m_bEnableColor )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L213) **unary_expression** `!m_bEnableColor`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L216) **binary_expression** `i < PET_ACCETYPE_SIZE`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L216) **for_statement** `for ( WORD i = 0; i < PET_ACCETYPE_SIZE; ++i )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L216) **init_declarator** `i = 0`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L216) **update_expression** `++i`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L218) **call_expression** `GLItemMan::GetInstance()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L218) **call_expression** `GLItemMan::GetInstance().GetItem ( m_PutOnItems[i].sNativeID )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L218) **init_declarator** `* pSlotItem = GLItemMan::GetInstance().GetItem ( m_PutOnItems[i].sNativeID )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L219) **call_expression** `m_pSkinChar->SetPiece ( pSlotItem->GetPetWearingFile (), m_pd3dDevice, FG_MUSTNEWLOAD )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L219) **call_expression** `pSlotItem->GetPetWearingFile ()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L219) **if_statement** `if ( pSlotItem )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L222) **init_declarator** `pSkinPiece = NULL`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L223) **init_declarator** `pCharPart = NULL`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L225) **call_expression** `GetPieceFromSlot ( (PET_ACCESSORY_TYPE)i )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L225) **cast_expression** `(PET_ACCESSORY_TYPE)i`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L225) **init_declarator** `emPiece = GetPieceFromSlot ( (PET_ACCESSORY_TYPE)i )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L226) **binary_expression** `emPiece != PIECE_SIZE`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L226) **if_statement** `if ( emPiece != PIECE_SIZE )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L228) **assignment_expression** `pSkinPiece = pSkinChar->GetPiece(emPiece)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L228) **call_expression** `pSkinChar->GetPiece(emPiece)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L229) **assignment_expression** `pCharPart = m_pSkinChar->GetPiece(emPiece)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L229) **call_expression** `m_pSkinChar->GetPiece(emPiece)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L231) **if_statement** `if ( pSkinPiece )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L233) **binary_expression** `pCharPart && strcmp(pSkinPiece->m_szFileName,pCharPart->m_szFileName)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L233) **call_expression** `strcmp(pSkinPiece->m_szFileName,pCharPart->m_szFileName)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L233) **if_statement** `if ( pCharPart && strcmp(pSkinPiece->m_szFileName,pCharPart->m_szFileName) )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L235) **call_expression** `m_pSkinChar->SetPiece ( pSkinPiece->m_szFileName, m_pd3dDevice, 0X0, 0, TRUE )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L238) **call_expression** `m_pSkinChar->ResetPiece ( emPiece )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L244) **return_statement** `return S_OK;`


### GLPetClient::SetMoveState — [L247–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L247-L277)

`void GLPetClient::SetMoveState ( BOOL bRun = TRUE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L249) **if_statement** `if ( bRun )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L251) **call_expression** `m_actorMove.SetMaxSpeed ( m_fRunSpeed )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L252) **call_expression** `SetSTATE ( EM_PETACT_RUN )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L253) **call_expression** `IsSTATE ( EM_PETACT_MOVE )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L253) **if_statement** `if ( IsSTATE ( EM_PETACT_MOVE ) )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L255) **binary_expression** `IsUsePetSkinPack() && m_sPetSkinPackState.bNotFoundRun`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L255) **call_expression** `IsUsePetSkinPack()`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L255) **if_statement** `if( IsUsePetSkinPack() && m_sPetSkinPackState.bNotFoundRun )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L257) **call_expression** `m_pSkinChar->SELECTANI ( AN_WALK, AN_SUB_NONE )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L259) **call_expression** `m_pSkinChar->SELECTANI ( AN_RUN, AN_SUB_NONE )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L265) **call_expression** `m_actorMove.SetMaxSpeed ( m_fWalkSpeed )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L266) **call_expression** `ReSetSTATE ( EM_PETACT_RUN )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L267) **call_expression** `IsSTATE ( EM_PETACT_MOVE )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L267) **if_statement** `if ( IsSTATE ( EM_PETACT_MOVE ) )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L269) **call_expression** `m_pSkinChar->SELECTANI ( AN_WALK, AN_SUB_NONE )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L275) **assignment_expression** `NetMsg.dwFlag = m_dwActionFlag`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L276) **call_expression** `NETSENDTOFIELD ( &NetMsg )`


### GLPetClient::UpdatePetState — [L279–528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L279-L528)

`HRESULT GLPetClient::UpdatePetState ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L284) **init_declarator** `fTimer(0.0f)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L285) **init_declarator** `wSubAni(0)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L286) **init_declarator** `fIdleTimer(0.0f)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L289) **call_expression** `IsSTATE ( EM_PETACT_ATTACK )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L289) **if_statement** `if ( IsSTATE ( EM_PETACT_ATTACK ) )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L291) **assignment_expression** `vOwnerPos = m_pOwner->GetPosition ()`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L291) **call_expression** `m_pOwner->GetPosition ()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L292) **assignment_expression** `vDist = m_vPos - vOwnerPos`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L292) **binary_expression** `m_vPos - vOwnerPos`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L293) **assignment_expression** `fDist = D3DXVec3Length(&vDist)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L293) **call_expression** `D3DXVec3Length(&vDist)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L294) **binary_expression** `fDist > GLCONST_PET::fWalkArea`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L294) **if_statement** `if ( fDist > GLCONST_PET::fWalkArea )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L296) **call_expression** `GetRandomOwnerTarget ()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L296) **call_expression** `ReqGoto ( GetRandomOwnerTarget (), false )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L301) **assignment_expression** `m_fAttackTimer += fElapsedTime`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L302) **binary_expression** `m_fAttackTimer > 2.0f`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L302) **if_statement** `if ( m_fAttackTimer > 2.0f )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L304) **call_expression** `ReqStop ( true )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L310) **call_expression** `IsSTATE ( EM_PETACT_SAD )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L310) **if_statement** `if ( IsSTATE ( EM_PETACT_SAD ) )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L310) **return_statement** `return S_OK;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L313) **call_expression** `IsSTATE ( EM_PETACT_STOP )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L313) **if_statement** `if ( IsSTATE ( EM_PETACT_STOP ) )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L315) **assignment_expression** `vOwnerPos = m_pOwner->GetPosition ()`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L315) **call_expression** `m_pOwner->GetPosition ()`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L316) **assignment_expression** `vDist = m_vPos - vOwnerPos`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L316) **binary_expression** `m_vPos - vOwnerPos`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L317) **assignment_expression** `fDist = D3DXVec3Length(&vDist)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L317) **call_expression** `D3DXVec3Length(&vDist)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L318) **binary_expression** `fDist > GLCONST_PET::fWalkArea`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L318) **if_statement** `if ( fDist > GLCONST_PET::fWalkArea )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L320) **call_expression** `GetRandomOwnerTarget ()`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L320) **call_expression** `ReqGoto ( GetRandomOwnerTarget (), false )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L324) **assignment_expression** `m_vRandPos = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L324) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L326) **assignment_expression** `m_fIdleTimer += fElapsedTime`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L327) **binary_expression** `m_fIdleTimer > 2.0f`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L327) **if_statement** `if ( m_fIdleTimer > 2.0f )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L329) **call_expression** `ReSetSTATE ( EM_PETACT_STOP )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L330) **call_expression** `SetSTATE ( EM_PETACT_FUNNY )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L331) **call_expression** `MakeAniSubKey ( fTime )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L334) **call_expression** `m_pSkinChar->SELECTANI ( AN_GESTURE, (EMANI_SUBTYPE) m_wAniSub[wSubAni] )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L334) **cast_expression** `(EMANI_SUBTYPE) m_wAniSub[wSubAni]`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L337) **assignment_expression** `NetMsg.wFunny = m_wAniSub[wSubAni]`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L338) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L340) **assignment_expression** `m_fIdleTimer = 0.0f`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L344) **return_statement** `return S_OK;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L348) **call_expression** `IsSTATE ( EM_PETACT_FUNNY )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L348) **if_statement** `if ( IsSTATE ( EM_PETACT_FUNNY ) )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L350) **assignment_expression** `vOwnerPos = m_pOwner->GetPosition ()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L350) **call_expression** `m_pOwner->GetPosition ()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L351) **assignment_expression** `vDist = m_vPos - vOwnerPos`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L351) **binary_expression** `m_vPos - vOwnerPos`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L352) **assignment_expression** `fDist = D3DXVec3Length(&vDist)`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L352) **call_expression** `D3DXVec3Length(&vDist)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L353) **binary_expression** `fDist > GLCONST_PET::fWalkArea`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L353) **if_statement** `if ( fDist > GLCONST_PET::fWalkArea )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L355) **call_expression** `GetRandomOwnerTarget ()`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L355) **call_expression** `ReqGoto ( GetRandomOwnerTarget (), false )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L356) **assignment_expression** `wSubAni = 0`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L360) **call_expression** `m_pSkinChar->GETCURANIM ()`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L360) **init_declarator** `pANIMCON = m_pSkinChar->GETCURANIM ()`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L363) **binary_expression** `pANIMCON->m_MainType == AN_GESTURE`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L363) **binary_expression** `pANIMCON->m_MainType == AN_GESTURE && pANIMCON->m_SubType == m_wAniSub[wSubAni]`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L363) **binary_expression** `pANIMCON->m_SubType == m_wAniSub[wSubAni]`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L363) **if_statement** `if ( pANIMCON->m_MainType == AN_GESTURE && pANIMCON->m_SubType == m_wAniSub[wSubAni] )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L365) **call_expression** `m_pSkinChar->ISENDANIM ()`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L365) **if_statement** `if ( m_pSkinChar->ISENDANIM () )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L367) **call_expression** `m_pSkinChar->SELECTANI ( AN_GUARD_N, AN_SUB_NONE )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L370) **assignment_expression** `NetMsg.dwGUID = m_dwGUID`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L371) **assignment_expression** `NetMsg.dwFlag = EM_PETACT_STOP`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L372) **assignment_expression** `NetMsg.vPos = m_vPos`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L373) **assignment_expression** `NetMsg.bStopAttack = true`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L374) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L376) **binary_expression** `++wSubAni > 2`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L376) **if_statement** `if ( ++wSubAni > 2 )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L376) **update_expression** `++wSubAni`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L379) **assignment_expression** `wSubAni = 0`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L380) **call_expression** `MakeAniSubKey ( fTime )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L383) **assignment_expression** `fIdleTimer = 0.0f`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L387) **binary_expression** `pANIMCON->m_MainType == AN_GUARD_N`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L387) **binary_expression** `pANIMCON->m_MainType == AN_GUARD_N && pANIMCON->m_SubType == AN_SUB_NONE`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L387) **binary_expression** `pANIMCON->m_SubType == AN_SUB_NONE`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L387) **if_statement** `if ( pANIMCON->m_MainType == AN_GUARD_N && pANIMCON->m_SubType == AN_SUB_NONE )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L389) **assignment_expression** `fIdleTimer += fElapsedTime`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L391) **binary_expression** `fIdleTimer > 3.0f`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L391) **if_statement** `if ( fIdleTimer > 3.0f )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L394) **call_expression** `m_pSkinChar->SELECTANI ( AN_GESTURE, (EMANI_SUBTYPE) m_wAniSub[wSubAni] )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L394) **cast_expression** `(EMANI_SUBTYPE) m_wAniSub[wSubAni]`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L397) **assignment_expression** `NetMsg.wFunny = m_wAniSub[wSubAni]`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L398) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L400) **assignment_expression** `fIdleTimer = 0.0f`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L407) **binary_expression** `m_pOwner->IsACTION ( GLAT_ATTACK ) \|\| m_pOwner->IsACTION ( GLAT_SKILL )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L407) **call_expression** `m_pOwner->IsACTION ( GLAT_ATTACK )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L407) **call_expression** `m_pOwner->IsACTION ( GLAT_SKILL )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L407) **if_statement** `if ( m_pOwner->IsACTION ( GLAT_ATTACK ) \|\| m_pOwner->IsACTION ( GLAT_SKILL ) )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L409) **assignment_expression** `vOwnerPos = m_pOwner->GetPosition ()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L409) **call_expression** `m_pOwner->GetPosition ()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L410) **assignment_expression** `vDist = m_vPos - vOwnerPos`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L410) **binary_expression** `m_vPos - vOwnerPos`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L411) **assignment_expression** `fDist = D3DXVec3Length(&vDist)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L411) **call_expression** `D3DXVec3Length(&vDist)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L412) **binary_expression** `fDist > GLCONST_PET::fWalkArea`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L412) **if_statement** `if ( fDist > GLCONST_PET::fWalkArea )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L414) **call_expression** `GLPETDEFINE::GetRandomPostision ()`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L414) **init_declarator** `vRandPos = GLPETDEFINE::GetRandomPostision ()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L415) **assignment_expression** `vOwnerPos += vRandPos`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L416) **call_expression** `ReqGoto ( vOwnerPos, false )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L421) **call_expression** `IsSTATE ( EM_PETACT_WAIT )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L421) **if_statement** `if ( IsSTATE ( EM_PETACT_WAIT ) )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L423) **assignment_expression** `vOwnerPos = m_pOwner->GetPosition ()`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L423) **call_expression** `m_pOwner->GetPosition ()`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L425) **call_expression** `m_pOwner->IsACTION ( GLAT_IDLE )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L425) **if_statement** `if ( m_pOwner->IsACTION ( GLAT_IDLE ) )`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L427) **call_expression** `GLPETDEFINE::GetRandomPostision ()`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L427) **init_declarator** `vRandPos = GLPETDEFINE::GetRandomPostision ()`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L428) **assignment_expression** `vOwnerPos = m_pOwner->GetPosition ()`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L428) **call_expression** `m_pOwner->GetPosition ()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L429) **assignment_expression** `vOwnerPos += vRandPos`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L430) **call_expression** `ReqGoto ( vOwnerPos, false )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L431) **return_statement** `return S_OK;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L434) **assignment_expression** `vDist = vOwnerPos - m_vPos`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L434) **binary_expression** `vOwnerPos - m_vPos`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L435) **call_expression** `D3DXVec3Length(&vDist)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L435) **init_declarator** `fDist = D3DXVec3Length(&vDist)`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L436) **binary_expression** `fDist > GLCONST_PET::fWalkArea`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L436) **if_statement** `if ( fDist > GLCONST_PET::fWalkArea )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L438) **binary_expression** `m_vPos - vOwnerPos`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L438) **init_declarator** `vOwnerBack = m_vPos - vOwnerPos`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L439) **call_expression** `D3DXVec3Normalize ( &vOwnerBack, &vOwnerBack )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L440) **assignment_expression** `vOwnerPos += (vOwnerBack*GLCONST_PET::fOwnerDistance)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L440) **binary_expression** `vOwnerBack*GLCONST_PET::fOwnerDistance`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L442) **call_expression** `ReqGoto ( vOwnerPos, false )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L445) **assignment_expression** `m_fIdleTimer = 0.0f`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L448) **call_expression** `IsSTATE ( EM_PETACT_MOVE )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L448) **if_statement** `if ( IsSTATE ( EM_PETACT_MOVE ) )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L451) **call_expression** `IsSTATE ( EM_PETACT_RUN_PICKUP_ITEM )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L451) **if_statement** `if ( IsSTATE ( EM_PETACT_RUN_PICKUP_ITEM ) )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L453) **assignment_expression** `vDist = m_vPos - m_sSkillTARGET.vPos`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L453) **binary_expression** `m_vPos - m_sSkillTARGET.vPos`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L454) **call_expression** `D3DXVec3Length(&vDist)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L454) **init_declarator** `fDist = D3DXVec3Length(&vDist)`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L455) **call_expression** `m_actorMove.PathIsActive()`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L455) **if_statement** `if ( !m_actorMove.PathIsActive() )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L455) **unary_expression** `!m_actorMove.PathIsActive()`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L458) **call_expression** `m_pOwner->ReqFieldTo ( m_sSkillTARGET, true )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L459) **call_expression** `ReqStop ()`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L460) **return_statement** `return S_OK;`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L465) **assignment_expression** `vOwnerPos = m_pOwner->GetPosition ()`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L465) **call_expression** `m_pOwner->GetPosition ()`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L466) **assignment_expression** `vDist = m_vPos - vOwnerPos`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L466) **binary_expression** `m_vPos - vOwnerPos`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L467) **assignment_expression** `fDist = D3DXVec3Length(&vDist)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L467) **call_expression** `D3DXVec3Length(&vDist)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L469) **call_expression** `m_pOwner->GetTargetID ()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L469) **init_declarator** `sTarget = m_pOwner->GetTargetID ()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L471) **call_expression** `m_actorMove.PathIsActive()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L471) **if_statement** `if ( !m_actorMove.PathIsActive() )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L471) **unary_expression** `!m_actorMove.PathIsActive()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L473) **call_expression** `ReqStop ()`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L474) **return_statement** `return S_OK;`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L478) **assignment_expression** `fTimer += fElapsedTime`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L479) **binary_expression** `fTimer > 1.0f`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L479) **binary_expression** `fTimer > 1.0f && m_pOwner->IsACTION ( GLAT_MOVE )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L479) **call_expression** `m_pOwner->IsACTION ( GLAT_MOVE )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L479) **if_statement** `if ( fTimer > 1.0f && m_pOwner->IsACTION ( GLAT_MOVE ) )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L482) **assignment_expression** `vOwnerPos = m_pOwner->GetPosition ()`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L482) **call_expression** `m_pOwner->GetPosition ()`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L484) **binary_expression** `m_vPos - vOwnerPos`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L484) **init_declarator** `vOwnerBack = m_vPos - vOwnerPos`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L485) **call_expression** `D3DXVec3Normalize ( &vOwnerBack, &vOwnerBack )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L486) **assignment_expression** `vOwnerPos += (vOwnerBack*GLCONST_PET::fOwnerDistance)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L486) **binary_expression** `vOwnerBack*GLCONST_PET::fOwnerDistance`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L488) **call_expression** `ReqGoto ( vOwnerPos, false )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L489) **assignment_expression** `fTimer = 0.0f`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L495) **call_expression** `m_pOwner->IsSTATE ( EM_ACT_RUN )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L495) **if_statement** `if ( !m_pOwner->IsSTATE ( EM_ACT_RUN ) )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L495) **unary_expression** `!m_pOwner->IsSTATE ( EM_ACT_RUN )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L497) **assignment_expression** `vDist = m_vPos - vOwnerPos`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L497) **binary_expression** `m_vPos - vOwnerPos`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L498) **call_expression** `D3DXVec3Length(&vDist)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L498) **init_declarator** `fDist = D3DXVec3Length(&vDist)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L501) **binary_expression** `fDist > GLCONST_PET::fRunArea`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L501) **binary_expression** `fDist > GLCONST_PET::fRunArea && !IsSTATE ( EM_PETACT_RUN_CLOSELY )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L501) **call_expression** `IsSTATE ( EM_PETACT_RUN_CLOSELY )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L501) **if_statement** `if ( fDist > GLCONST_PET::fRunArea && !IsSTATE ( EM_PETACT_RUN_CLOSELY ) )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L501) **unary_expression** `!IsSTATE ( EM_PETACT_RUN_CLOSELY )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L503) **call_expression** `m_actorMove.SetMaxSpeed ( m_fRunSpeed )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L504) **call_expression** `SetSTATE ( EM_PETACT_RUN_CLOSELY )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L505) **call_expression** `SetMoveState ()`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L507) **call_expression** `IsSTATE ( EM_PETACT_RUN_CLOSELY )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L507) **if_statement** `if ( IsSTATE ( EM_PETACT_RUN_CLOSELY ) )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L509) **binary_expression** `fDist <= GLCONST_PET::fWalkArea`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L509) **if_statement** `if ( fDist <= GLCONST_PET::fWalkArea )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L511) **call_expression** `m_actorMove.SetMaxSpeed ( m_fWalkSpeed )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L512) **call_expression** `ReSetSTATE ( EM_PETACT_RUN_CLOSELY )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L513) **call_expression** `SetMoveState ( FALSE )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L518) **call_expression** `m_pOwner->IsACTION ( GLAT_IDLE )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L518) **if_statement** `if ( m_pOwner->IsACTION ( GLAT_IDLE ) )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L520) **call_expression** `SetMoveState ()`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L524) **assignment_expression** `m_fIdleTimer = 0.0f`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L527) **return_statement** `return S_OK;`


### GLPetClient::IsInsertableInven — [L530–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L530-L551)

`EM_FIELDITEM_STATE GLPetClient::IsInsertableInven ( STARGETID sTar )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L532) **call_expression** `GLGaeaClient::GetInstance()`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L532) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L532) **init_declarator** `pLAND = GLGaeaClient::GetInstance().GetActiveMap()`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L533) **if_statement** `if ( !pLAND )`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L533) **return_statement** `return EM_FIELDITEM_STATE_GENERALFAIL;`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L533) **unary_expression** `!pLAND`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L535) **binary_expression** `m_sSkillTARGET.emCrow==CROW_ITEM`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L535) **if_statement** `if ( m_sSkillTARGET.emCrow==CROW_ITEM )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L537) **call_expression** `pLAND->GetItem ( m_sSkillTARGET.dwID )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L537) **init_declarator** `pItemDrop = pLAND->GetItem ( m_sSkillTARGET.dwID )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L538) **if_statement** `if ( !pItemDrop )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L538) **return_statement** `return EM_FIELDITEM_STATE_REMOVED;`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L538) **unary_expression** `!pItemDrop`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L540) **call_expression** `GLItemMan::GetInstance()`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L540) **call_expression** `GLItemMan::GetInstance().GetItem(pItemDrop->sItemClient.sNativeID)`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L540) **init_declarator** `*pItem = GLItemMan::GetInstance().GetItem(pItemDrop->sItemClient.sNativeID)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L541) **if_statement** `if ( !pItem )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L541) **return_statement** `return EM_FIELDITEM_STATE_GENERALFAIL;`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L541) **unary_expression** `!pItem`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L544) **binary_expression** `m_sSkillTARGET.emCrow==CROW_MONEY`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L544) **if_statement** `if ( m_sSkillTARGET.emCrow==CROW_MONEY )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L546) **call_expression** `pLAND->GetMoney ( m_sSkillTARGET.dwID )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L546) **init_declarator** `pMoney = pLAND->GetMoney ( m_sSkillTARGET.dwID )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L547) **if_statement** `if ( !pMoney )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L547) **return_statement** `return EM_FIELDITEM_STATE_REMOVED;`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L547) **unary_expression** `!pMoney`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L550) **return_statement** `return EM_FIELDITEM_STATE_INSERTOK;`


### GLPetClient::CheckSkill — [L553–569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L553-L569)

`bool GLPetClient::CheckSkill ( SNATIVEID sSkillID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L555) **call_expression** `m_ExpSkills.find ( sSkillID.dwID )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L555) **init_declarator** `learniter = m_ExpSkills.find ( sSkillID.dwID )`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L556) **binary_expression** `learniter==m_ExpSkills.end()`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L556) **call_expression** `m_ExpSkills.end()`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L556) **if_statement** `if ( learniter==m_ExpSkills.end() )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L559) **return_statement** `return false;`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L562) **call_expression** `m_SKILLDELAY.find ( sSkillID.dwID )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L562) **init_declarator** `delayiter = m_SKILLDELAY.find ( sSkillID.dwID )`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L563) **binary_expression** `delayiter!=m_SKILLDELAY.end()`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L563) **call_expression** `m_SKILLDELAY.end()`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L563) **if_statement** `if ( delayiter!=m_SKILLDELAY.end() )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L566) **return_statement** `return false;`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L568) **return_statement** `return true;`


### GLPetClient::GetSkillDelayPercent — [L571–586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L571-L586)

`float GLPetClient::GetSkillDelayPercent ( SNATIVEID sSkillID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L573) **call_expression** `GLSkillMan::GetInstance()`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L573) **call_expression** `GLSkillMan::GetInstance().GetData ( sSkillID )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L573) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( sSkillID )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L574) **if_statement** `if ( !pSkill )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L574) **return_statement** `return 0.0f;`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L574) **unary_expression** `!pSkill`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L576) **call_expression** `m_SKILLDELAY.find ( sSkillID.dwID )`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L576) **init_declarator** `delayiter = m_SKILLDELAY.find ( sSkillID.dwID )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L577) **binary_expression** `delayiter==m_SKILLDELAY.end()`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L577) **call_expression** `m_SKILLDELAY.end()`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L577) **if_statement** `if ( delayiter==m_SKILLDELAY.end() )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L577) **return_statement** `return 0.0f;`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L579) **init_declarator** `&sSKILL_DATA = pSkill->m_sAPPLY.sDATA_LVL[0]`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L580) **init_declarator** `fSkillDelay = sSKILL_DATA.fDELAYTIME`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L581) **init_declarator** `fCurDelay = (*delayiter).second`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L583) **assignment_expression** `fSkillDelay = 1.0f`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L583) **binary_expression** `fSkillDelay == 0.0f`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L583) **if_statement** `if ( fSkillDelay == 0.0f )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L585) **binary_expression** `fCurDelay / fSkillDelay`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L585) **return_statement** `return fCurDelay / fSkillDelay;`


### GLPetClient::AccountSkill — [L588–599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L588-L599)

`void GLPetClient::AccountSkill ( SNATIVEID sSkillID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L590) **call_expression** `m_ExpSkills.find ( sSkillID.dwID )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L590) **init_declarator** `iter = m_ExpSkills.find ( sSkillID.dwID )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L591) **binary_expression** `iter == m_ExpSkills.end()`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L591) **call_expression** `m_ExpSkills.end()`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L591) **if_statement** `if ( iter == m_ExpSkills.end() )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L591) **return_statement** `return;`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L592) **init_declarator** `sPetSkill = (*iter).second`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L594) **call_expression** `GLSkillMan::GetInstance()`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L594) **call_expression** `GLSkillMan::GetInstance().GetData ( sSkillID )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L594) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( sSkillID )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L595) **if_statement** `if ( !pSkill )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L595) **return_statement** `return;`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L595) **unary_expression** `!pSkill`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L596) **init_declarator** `&sSKILL_DATA = pSkill->m_sAPPLY.sDATA_LVL[sPetSkill.wLevel]`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L598) **call_expression** `m_SKILLDELAY.insert ( std::make_pair(sSkillID.dwID, sSKILL_DATA.fDELAYTIME) )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L598) **call_expression** `std::make_pair(sSkillID.dwID, sSKILL_DATA.fDELAYTIME)`


### GLPetClient::UpdateSkillDelay — [L601–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L601-L616)

`void GLPetClient::UpdateSkillDelay ( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L605) **call_expression** `m_SKILLDELAY.begin ()`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L605) **init_declarator** `iter = m_SKILLDELAY.begin ()`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L606) **call_expression** `m_SKILLDELAY.end ()`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L606) **init_declarator** `iter_end = m_SKILLDELAY.end ()`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L608) **binary_expression** `iter!=iter_end`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L608) **for_statement** `for ( ; iter!=iter_end; )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L610) **init_declarator** `&fDelay = (*iter).second`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L611) **assignment_expression** `iter_del = iter++`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L611) **update_expression** `iter++`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L613) **assignment_expression** `fDelay -= fElapsedTime`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L614) **binary_expression** `fDelay < 0.0f`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L614) **call_expression** `m_SKILLDELAY.erase ( iter_del )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L614) **if_statement** `if ( fDelay < 0.0f )`


### GLPetClient::FrameMove — [L618–688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L618-L688)

`HRESULT GLPetClient::FrameMove( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L620) **if_statement** `if ( !m_bValid )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L620) **return_statement** `return S_OK;`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L620) **unary_expression** `!m_bValid`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L624) **call_expression** `UpdatePetState ( fTime, fElapsedTime )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L627) **call_expression** `ProceedSkill_A ()`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L628) **call_expression** `ProceedSkill_B ()`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L634) **assignment_expression** `hr = m_actorMove.Update ( fElapsedTime )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L634) **call_expression** `m_actorMove.Update ( fElapsedTime )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L635) **call_expression** `FAILED(hr)`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L635) **if_statement** `if ( FAILED(hr) )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L635) **return_statement** `return E_FAIL;`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L642) **call_expression** `D3DXMatrixTranslation ( &matTrans, m_vPos.x, m_vPos.y, m_vPos.z )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L643) **call_expression** `DXGetThetaYFromDirection ( m_vDir, m_vDirOrig )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L643) **init_declarator** `fThetaY = DXGetThetaYFromDirection ( m_vDir, m_vDirOrig )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L644) **call_expression** `D3DXMatrixRotationY ( &matYRot, fThetaY )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L645) **assignment_expression** `m_matTrans = matYRot * matTrans`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L645) **binary_expression** `matYRot * matTrans`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L647) **call_expression** `m_pSkinChar->SetPosition ( m_vPos )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L649) **binary_expression** `IsUsePetSkinPack() && IsSTATE ( EM_PETACT_MOVE )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L649) **call_expression** `IsSTATE ( EM_PETACT_MOVE )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L649) **call_expression** `IsUsePetSkinPack()`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L649) **if_statement** `if( IsUsePetSkinPack() && IsSTATE ( EM_PETACT_MOVE ) )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L653) **assignment_expression** `fSpeedGap1 = 1.0f / m_sPetSkinPackState.fPetScale`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L653) **binary_expression** `1.0f / m_sPetSkinPackState.fPetScale`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L654) **assignment_expression** `fSpeedGap2 = m_fRunSpeed / m_fWalkSpeed`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L654) **binary_expression** `IsSTATE( EM_PETACT_RUN ) && m_sPetSkinPackState.bNotFoundRun`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L654) **binary_expression** `m_fRunSpeed / m_fWalkSpeed`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L654) **call_expression** `IsSTATE( EM_PETACT_RUN )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L654) **if_statement** `if( IsSTATE( EM_PETACT_RUN ) && m_sPetSkinPackState.bNotFoundRun )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L655) **assignment_expression** `fSpeedGap2 = 1.0f`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L657) **assignment_expression** `fTempTime = fTime * fSpeedGap1 * fSpeedGap2`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L657) **binary_expression** `fTime * fSpeedGap1`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L657) **binary_expression** `fTime * fSpeedGap1 * fSpeedGap2`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L658) **assignment_expression** `fTempElapsedTime = fElapsedTime * fSpeedGap1 * fSpeedGap2`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L658) **binary_expression** `fElapsedTime * fSpeedGap1`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L658) **binary_expression** `fElapsedTime * fSpeedGap1 * fSpeedGap2`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L660) **call_expression** `m_pSkinChar->FrameMove ( fTempTime, fTempElapsedTime )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L662) **call_expression** `m_pSkinChar->FrameMove ( fTime, fElapsedTime )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L668) **assignment_expression** `m_vPos = m_actorMove.Position()`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L668) **call_expression** `m_actorMove.Position()`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L671) **call_expression** `m_actorMove.NextPosition()`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L671) **init_declarator** `vMovement = m_actorMove.NextPosition()`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L672) **binary_expression** `vMovement.x != FLT_MAX`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L672) **binary_expression** `vMovement.x != FLT_MAX && vMovement.y != FLT_MAX`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L672) **binary_expression** `vMovement.x != FLT_MAX && vMovement.y != FLT_MAX && vMovement.z != FLT_MAX`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L672) **binary_expression** `vMovement.y != FLT_MAX`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L672) **binary_expression** `vMovement.z != FLT_MAX`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L672) **if_statement** `if ( vMovement.x != FLT_MAX && vMovement.y != FLT_MAX && vMovement.z != FLT_MAX )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L674) **binary_expression** `vMovement - m_vPos`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L674) **init_declarator** `vDirection = vMovement - m_vPos`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L675) **call_expression** `DxIsMinVector(vDirection,0.2f)`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L675) **if_statement** `if ( !DxIsMinVector(vDirection,0.2f) )`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L675) **unary_expression** `!DxIsMinVector(vDirection,0.2f)`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L677) **call_expression** `D3DXVec3Normalize ( &vDirection, &vDirection )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L678) **assignment_expression** `m_vDir = vDirection`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L684) **assignment_expression** `m_vMax = m_vPos + m_vMaxOrg`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L684) **binary_expression** `m_vPos + m_vMaxOrg`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L685) **assignment_expression** `m_vMin = m_vPos + m_vMinOrg`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L685) **binary_expression** `m_vPos + m_vMinOrg`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L687) **return_statement** `return S_OK;`


### GLPetClient::Render — [L690–710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L690-L710)

`HRESULT GLPetClient::Render( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L692) **if_statement** `if ( !m_bValid )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L692) **return_statement** `return S_OK;`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L692) **unary_expression** `!m_bValid`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L693) **if_statement** `if ( !pd3dDevice )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L693) **return_statement** `return E_FAIL;`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L693) **unary_expression** `!pd3dDevice`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L696) **if_statement** `if ( m_pSkinChar )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L698) **call_expression** `IsUsePetSkinPack()`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L698) **if_statement** `if( IsUsePetSkinPack() )`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L701) **call_expression** `D3DXMatrixScaling( &matScale, m_sPetSkinPackState.fPetScale, m_sPetSkinPackState.fPetScale, m_sPetSkinPackState.fPetScale )`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L702) **assignment_expression** `matRender = matScale * m_matTrans`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L702) **binary_expression** `matScale * m_matTrans`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L703) **call_expression** `m_pSkinChar->Render( pd3dDevice, matRender, FALSE, TRUE, TRUE )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L705) **call_expression** `m_pSkinChar->Render( pd3dDevice, m_matTrans, FALSE, TRUE, TRUE )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L709) **return_statement** `return S_OK;`


### GLPetClient::RenderShadow — [L712–725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L712-L725)

`HRESULT GLPetClient::RenderShadow ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L714) **if_statement** `if ( !m_bValid )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L714) **return_statement** `return S_OK;`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L714) **unary_expression** `!m_bValid`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L715) **if_statement** `if ( !pd3dDevice )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L715) **return_statement** `return E_FAIL;`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L715) **unary_expression** `!pd3dDevice`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L719) **if_statement** `if ( m_pSkinChar )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L721) **call_expression** `DxShadowMap::GetInstance()`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L721) **call_expression** `DxShadowMap::GetInstance().RenderShadowCharMob ( m_pSkinChar, m_matTrans, pd3dDevice )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L724) **return_statement** `return S_OK;`


### GLPetClient::RenderReflect — [L727–740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L727-L740)

`HRESULT GLPetClient::RenderReflect( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L729) **if_statement** `if ( !m_bValid )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L729) **return_statement** `return S_OK;`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L729) **unary_expression** `!m_bValid`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L730) **if_statement** `if ( !pd3dDevice )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L730) **return_statement** `return E_FAIL;`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L730) **unary_expression** `!pd3dDevice`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L734) **if_statement** `if ( m_pSkinChar )`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L736) **call_expression** `DxEnvironment::GetInstance()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L736) **call_expression** `DxEnvironment::GetInstance().RenderRefelctChar( m_pSkinChar, m_matTrans, pd3dDevice )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L739) **return_statement** `return S_OK;`


### GLPetClient::RestoreDeviceObjects — [L742–752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L742-L752)

`HRESULT GLPetClient::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L746) **if_statement** `if ( m_pSkinChar )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L748) **call_expression** `m_pSkinChar->RestoreDeviceObjects ( pd3dDevice )`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L751) **return_statement** `return S_OK;`


### GLPetClient::InvalidateDeviceObjects — [L754–764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L754-L764)

`HRESULT GLPetClient::InvalidateDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L758) **if_statement** `if ( m_pSkinChar )`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L760) **call_expression** `m_pSkinChar->InvalidateDeviceObjects ()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L763) **return_statement** `return S_OK;`


### GLPetClient::DeleteDeviceObjects — [L766–812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L766-L812)

`HRESULT GLPetClient::DeleteDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L770) **if_statement** `if ( m_pSkinChar )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L772) **call_expression** `m_pSkinChar->DeleteDeviceObjects ()`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L773) **call_expression** `SAFE_DELETE( m_pSkinChar )`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L776) **call_expression** `m_actorMove.Stop ()`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L777) **call_expression** `m_actorMove.Release ()`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L779) **assignment_expression** `m_pd3dDevice = NULL`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L780) **assignment_expression** `m_pOwner = NULL`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L781) **assignment_expression** `m_vDir = D3DXVECTOR3 (0,0,-1)`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L781) **call_expression** `D3DXVECTOR3 (0,0,-1)`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L782) **assignment_expression** `m_vPos = D3DXVECTOR3(0,0,0)`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L782) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L783) **assignment_expression** `m_vDirOrig = D3DXVECTOR3(0,0,-1)`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L783) **call_expression** `D3DXVECTOR3(0,0,-1)`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L784) **assignment_expression** `m_bValid = false`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L787) **assignment_expression** `m_bSkillProcessing_A = false`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L788) **assignment_expression** `m_bSkillProcessing_B = false`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L790) **call_expression** `ReSetAllSTATE ()`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L791) **call_expression** `SetSTATE ( EM_PETACT_STOP )`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L793) **call_expression** `m_sSkillTARGET.RESET ()`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L794) **assignment_expression** `m_fIdleTimer = 0.0f`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L795) **assignment_expression** `m_fAttackTimer = 0.0f`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L796) **binary_expression** `sizeof(WORD)*3`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L796) **call_expression** `SecureZeroMemory ( m_wAniSub,sizeof(WORD)*3 )`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L796) **sizeof_expression** `sizeof(WORD)`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L798) **assignment_expression** `m_sPetCrowID = NATIVEID_NULL()`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L798) **call_expression** `NATIVEID_NULL()`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L800) **call_expression** `m_SKILLDELAY.clear()`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L802) **assignment_expression** `m_bCannotPickUpPileItem = false`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L803) **assignment_expression** `m_bCannotPickUpItem = false`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L806) **call_expression** `m_vecDroppedItems_A.clear()`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L807) **call_expression** `m_vecDroppedItems_B.clear()`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L809) **call_expression** `RESET ()`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L811) **return_statement** `return S_OK;`


### GLPetClient::SK_EFF_SELFZONE — [L815–849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L815-L849)

`DxEffSingleGroup* GLPetClient::SK_EFF_SELFZONE ( const SANIMSTRIKE &sStrikeEff, const SKILL::EMEFFECTPOS emPOS, const char* const szZONE_EFF, STARGETID *pTarget )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L820) **init_declarator** `bTRANS(FALSE)`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L821) **binary_expression** `emPOS == SKILL::EMPOS_STRIKE`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L821) **if_statement** `if ( emPOS == SKILL::EMPOS_STRIKE )`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L824) **binary_expression** `m_vDir * 60.0f`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L824) **binary_expression** `m_vPos + m_vDir * 60.0f`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L824) **init_declarator** `vTARPOS = m_vPos + m_vDir * 60.0f`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L827) **init_declarator** `vOUT(0.0f,0.0f,0.0f)`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L828) **call_expression** `STRIKE_SELECT::SelectStrike( m_pSkinChar, vTARPOS, vOUT, sStrikeEff )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L828) **init_declarator** `bOk = STRIKE_SELECT::SelectStrike( m_pSkinChar, vTARPOS, vOUT, sStrikeEff )`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L829) **if_statement** `if ( bOk )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L831) **assignment_expression** `bTRANS = TRUE`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L833) **call_expression** `D3DXMatrixTranslation ( &matTrans, vOUT.x, vOUT.y, vOUT.z )`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L838) **if_statement** `if ( !bTRANS )`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L838) **unary_expression** `!bTRANS`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L840) **assignment_expression** `bTRANS = TRUE`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L843) **binary_expression** `D3DX_PI/2.0f`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L843) **call_expression** `D3DXMatrixRotationY ( &matYRot, D3DX_PI/2.0f )`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L844) **assignment_expression** `matTrans = matYRot * m_matTrans`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L844) **binary_expression** `matYRot * m_matTrans`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L848) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L848) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( szZONE_EFF, matTrans, pTarget )`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L848) **return_statement** `return DxEffGroupPlayer::GetInstance().NewEffGroup ( szZONE_EFF, matTrans, pTarget );`


### GLPetClient::StyleInitData — [L854–865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L854-L865)

`void GLPetClient::StyleInitData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L856) **assignment_expression** `m_bEnableSytle = TRUE`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L858) **assignment_expression** `m_wStyleTEMP = m_wStyle`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L861) **if_statement** `if( !m_bEnableColor )`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L861) **unary_expression** `!m_bEnableColor`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L863) **assignment_expression** `m_wColorTEMP = m_wColor`


### GLPetClient::ColorInitData — [L867–878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L867-L878)

`void GLPetClient::ColorInitData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L869) **assignment_expression** `m_bEnableColor = TRUE`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L871) **assignment_expression** `m_wColorTEMP = m_wColor`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L874) **if_statement** `if( !m_bEnableSytle )`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L874) **unary_expression** `!m_bEnableSytle`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L876) **assignment_expression** `m_wStyleTEMP = m_wStyle`


### GLPetClient::StyleChange — [L880–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L880-L891)

`void GLPetClient::StyleChange( WORD wStyle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L882) **assignment_expression** `m_wStyleTEMP = wStyle`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L884) **binary_expression** `m_wColor == GLCONST_PET::sPETSTYLE[m_emTYPE].wSTYLE_COLOR[m_wStyle]`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L884) **binary_expression** `m_wColor == GLCONST_PET::sPETSTYLE[m_emTYPE].wSTYLE_COLOR[m_wStyle] && !m_bEnableColor`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L884) **if_statement** `if ( m_wColor == GLCONST_PET::sPETSTYLE[m_emTYPE].wSTYLE_COLOR[m_wStyle] && !m_bEnableColor )`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L884) **unary_expression** `!m_bEnableColor`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L886) **assignment_expression** `m_wColorTEMP = GLCONST_PET::sPETSTYLE[m_emTYPE].wSTYLE_COLOR[m_wStyleTEMP]`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L889) **call_expression** `StyleUpdate()`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L890) **call_expression** `ColorUpdate()`


### GLPetClient::ColorChange — [L893–898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L893-L898)

`void GLPetClient::ColorChange( WORD wColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L895) **assignment_expression** `m_wColorTEMP = wColor`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L897) **call_expression** `ColorUpdate()`


### GLPetClient::StyleUpdate — [L900–931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L900-L931)

`void GLPetClient::StyleUpdate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L902) **call_expression** `GLCrowDataMan::GetInstance()`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L902) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( m_sPetID )`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L902) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( m_sPetID )`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L903) **if_statement** `if ( !pCrowData )`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L903) **return_statement** `return;`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L903) **unary_expression** `!pCrowData`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L905) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L905–908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L905-L908) **call_expression** `DxSkinCharDataContainer::GetInstance().LoadData( pCrowData->GetSkinObjFile(), m_pd3dDevice, TRUE )`
- [L905–908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L905-L908) **init_declarator** `* pSkinChar = DxSkinCharDataContainer::GetInstance().LoadData( pCrowData->GetSkinObjFile(), m_pd3dDevice, TRUE )`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L906) **call_expression** `pCrowData->GetSkinObjFile()`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L910) **if_statement** `if ( !pSkinChar )`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L910) **return_statement** `return;`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L910) **unary_expression** `!pSkinChar`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L912) **call_expression** `GLCONST_PET::GetPetStyle ( m_emTYPE )`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L912) **init_declarator** `&sSTYLE = GLCONST_PET::GetPetStyle ( m_emTYPE )`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L915) **binary_expression** `sSTYLE.wSTYLENum > m_wStyleTEMP`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L915) **if_statement** `if ( sSTYLE.wSTYLENum > m_wStyleTEMP )`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L917) **init_declarator** `strHAIR_CPS = sSTYLE.strSTYLE_CPS[m_wStyleTEMP]`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L919) **init_declarator** `pCharPart = NULL`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L920) **assignment_expression** `pCharPart = m_pSkinChar->GetPiece(PIECE_HAIR)`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L920) **call_expression** `m_pSkinChar->GetPiece(PIECE_HAIR)`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L922) **binary_expression** `pCharPart && strcmp(strHAIR_CPS.c_str(),pCharPart->m_szFileName)`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L922) **call_expression** `strHAIR_CPS.c_str()`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L922) **call_expression** `strcmp(strHAIR_CPS.c_str(),pCharPart->m_szFileName)`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L922) **if_statement** `if( pCharPart && strcmp(strHAIR_CPS.c_str(),pCharPart->m_szFileName) )`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L924) **call_expression** `m_pSkinChar->SetPiece( strHAIR_CPS.c_str(), m_pd3dDevice, NULL, NULL )`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L924) **call_expression** `strHAIR_CPS.c_str()`


### GLPetClient::ColorUpdate — [L933–946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L933-L946)

`void GLPetClient::ColorUpdate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L935) **call_expression** `GLCrowDataMan::GetInstance()`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L935) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( m_sPetID )`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L935) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( m_sPetID )`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L936) **if_statement** `if ( !pCrowData )`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L936) **return_statement** `return;`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L936) **unary_expression** `!pCrowData`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L938) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L938–941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L938-L941) **call_expression** `DxSkinCharDataContainer::GetInstance().LoadData( pCrowData->GetSkinObjFile(), m_pd3dDevice, TRUE )`
- [L938–941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L938-L941) **init_declarator** `* pSkinChar = DxSkinCharDataContainer::GetInstance().LoadData( pCrowData->GetSkinObjFile(), m_pd3dDevice, TRUE )`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L939) **call_expression** `pCrowData->GetSkinObjFile()`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L943) **if_statement** `if ( !pSkinChar )`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L943) **return_statement** `return;`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L943) **unary_expression** `!pSkinChar`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L945) **call_expression** `m_pSkinChar->SetHairColor( m_wColorTEMP )`


### GLPetClient::MakeAniSubKey — [L948–977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L948-L977)

`void GLPetClient::MakeAniSubKey ( float fTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L950) **init_declarator** `bPlus(true)`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L953) **assignment_expression** `m_wAniSub[0] = rand()%3+1`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L953) **binary_expression** `rand()%3`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L953) **binary_expression** `rand()%3+1`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L953) **call_expression** `rand()`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L954) **assignment_expression** `m_wAniSub[1] = rand()%3+1`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L954) **binary_expression** `rand()%3`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L954) **binary_expression** `rand()%3+1`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L954) **call_expression** `rand()`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L955) **binary_expression** `m_wAniSub[0] == m_wAniSub[1]`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L955) **if_statement** `if ( m_wAniSub[0] == m_wAniSub[1] )`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L957) **if_statement** `if ( bPlus )`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L959) **assignment_expression** `m_wAniSub[1] += 1`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L960) **assignment_expression** `m_wAniSub[1] = 1`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L960) **binary_expression** `m_wAniSub[1] > 3`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L960) **if_statement** `if ( m_wAniSub[1] > 3 )`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L964) **assignment_expression** `m_wAniSub[1] -= 1`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L965) **assignment_expression** `m_wAniSub[1] = 3`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetClient.cpp#L965) **binary_expression** `m_wAniSub[1] < 1`
