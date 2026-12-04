# RanSource/Lib_Client/G-Logic/GLAnyPet.cpp — part 1

[Back to file index](GLAnyPet.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L2) `GLAnyPet.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLAnyPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L3) `GLGaeaClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L4) `GLContrlMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlMsg.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L5) `DxShadowMap.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxShadowMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxShadowMap.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L6) `GLItemMan.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L7) `GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L8) `DxEffGroupPlayer.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L9) `GLFactEffect.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLFactEffect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L10) `GLStrikeM.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLStrikeM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeM.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L11) `GLStrikeSelector.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLStrikeSelector.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStrikeSelector.h)


## Function list
- [L17–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L17-L38) `GLAnyPet::GLAnyPet(void) : m_pd3dDevice(NULL), m_pSkinChar(NULL), m_vDir(D3DXVECTOR3(0,0,-1)), m_vDirOrig(D3DXVECTOR3(0,0,-1)), m_vPos(D3DXVECTOR3(0,0,0)), m_dwActionFlag(EM_PETACT_STOP), m_vTarPos(D3DXVECTOR3(0,0,0)), m_vMax(6,20,6), m_vMin(-6,0,-6), m_fHeight(20.f), m_vMaxOrg(6,20,6), m_vMinOrg(-6,0,-6), m_wAniSub(1)` → [`GLAnyPet`](../../../symbols/9a.md#sym-9a96e44793ed2438a9c1a838757c33bb81b49b94)
- [L40–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L40-L43) `GLAnyPet::~GLAnyPet(void)` → [`~GLAnyPet`](../../../symbols/9b.md#sym-9b460945dd83ec76b392ebdf94bca1c6034d6857)
- [L45–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L45-L78) `void GLAnyPet::ASSIGN ( PSDROPPET pDropPet )` → [`ASSIGN`](../../../symbols/9e.md#sym-9eacaacf77cf16a79c7c37d50b06b15d12fad19e)
- [L80–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L80-L167) `HRESULT GLAnyPet::Create ( PSDROPPET pDropPet, NavigationMesh* pNavi, LPDIRECT3DDEVICEQ pd3dDevice )` → [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L169–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L169-L206) `HRESULT GLAnyPet::SkinLoad ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`SkinLoad`](../../../symbols/11.md#sym-118c443de857f36c1c1de8747f2e223434c329b7)
- [L208–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L208-L211) `HRESULT GLAnyPet::UpateAnimation ( float fTime, float fElapsedTime )` → [`UpateAnimation`](../../../symbols/da.md#sym-da05dd2bee085d5cb6ebbd0b20787c65785df07e)
- [L213–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L213-L237) `HRESULT GLAnyPet::UpdatePetState ( float fTime, float fElapsedTime )` → [`UpdatePetState`](../../../symbols/0a.md#sym-0ab19a367de44e292ba8e24b7e074fd9ad028495)
- [L239–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L239-L300) `HRESULT GLAnyPet::FrameMove( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L302–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L302-L318) `HRESULT GLAnyPet::Render( LPDIRECT3DDEVICEQ pd3dDevice )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L320–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L320-L332) `HRESULT GLAnyPet::RenderShadow( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv )` → [`RenderShadow`](../../../symbols/db.md#sym-db506d1a66d0a71779d60b24885a4e9c7f0d7504)
- [L334–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L334-L337) `HRESULT GLAnyPet::RenderReflect( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RenderReflect`](../../../symbols/15.md#sym-1552fc03855191da16e277fb4d54e948b4da8186)
- [L340–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L340-L343) `HRESULT GLAnyPet::InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L345–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L345-L353) `HRESULT GLAnyPet::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L355–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L355-L363) `HRESULT GLAnyPet::InvalidateDeviceObjects ()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L365–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L365-L375) `HRESULT GLAnyPet::DeleteDeviceObjects ()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L377–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L377-L441) `HRESULT GLAnyPet::UpdateSuit ()` → [`UpdateSuit`](../../../symbols/48.md#sym-48787b7563f30022c277208670d0bd3e8b2bdd48)
- [L443–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L443-L472) `void GLAnyPet::MsgGoto ( NET_MSG_GENERIC* nmg )` → [`MsgGoto`](../../../symbols/90.md#sym-908f4a291ba87526772221092cb249c45eac6f96)
- [L474–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L474-L490) `void GLAnyPet::MsgStop ( NET_MSG_GENERIC* nmg )` → [`MsgStop`](../../../symbols/f4.md#sym-f42a0200cbb06ecdf72aaf5dfd9c0184c350c1fe)
- [L493–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L493-L542) `void GLAnyPet::MsgSkillChange_A ( NET_MSG_GENERIC* nmg )` → [`MsgSkillChange_A`](../../../symbols/f9.md#sym-f9a5b8832d077fcd8bb395261dbcc093ac5134d6)
- [L545–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L545-L594) `void GLAnyPet::MsgSkillChange_B ( NET_MSG_GENERIC* nmg )` → [`MsgSkillChange_B`](../../../symbols/08.md#sym-08adfadde41072c6311d84afba8a78cefa134e02)
- [L596–611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L596-L611) `void GLAnyPet::MsgUpdateMoveState ( NET_MSG_GENERIC* nmg )` → [`MsgUpdateMoveState`](../../../symbols/7b.md#sym-7b93ac4b2158195f7fe06d85a73249fa052a11b2)
- [L613–617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L613-L617) `void GLAnyPet::MsgRename ( NET_MSG_GENERIC* nmg )` → [`MsgRename`](../../../symbols/51.md#sym-516049bdd04e90e369a9c69dd95bfa7c046206ab)
- [L619–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L619-L625) `void GLAnyPet::MsgChangeColor ( NET_MSG_GENERIC* nmg )` → [`MsgChangeColor`](../../../symbols/fe.md#sym-fe9aea597838fb2128fca1ae0e69c3614029d659)
- [L627–634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L627-L634) `void GLAnyPet::MsgChangeStyle ( NET_MSG_GENERIC* nmg )` → [`MsgChangeStyle`](../../../symbols/04.md#sym-048a0d01e2c56467c438f174a4f2892dd4edea07)
- [L636–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L636-L642) `void GLAnyPet::MsgChangeAccessory ( NET_MSG_GENERIC* nmg )` → [`MsgChangeAccessory`](../../../symbols/45.md#sym-450e3ad9197dc0cb649bc05c997fc1671054d41f)
- [L644–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L644-L654) `void GLAnyPet::MsgLearnSkill ( NET_MSG_GENERIC* nmg )` → [`MsgLearnSkill`](../../../symbols/4c.md#sym-4ccb5674ceb0ce54483c174dd7a700fc67763743)
- [L656–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L656-L661) `void GLAnyPet::MsgRemoveSlotItem ( NET_MSG_GENERIC* nmg )` → [`MsgRemoveSlotItem`](../../../symbols/44.md#sym-448f633d1d2e52750098c219a17d754a8acf5281)
- [L663–723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L663-L723) `void GLAnyPet::MsgAttack ( NET_MSG_GENERIC* nmg )` → [`MsgAttack`](../../../symbols/66.md#sym-66d43425234d1b5dfd76df56a5044409bba6630c)
- [L725–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L725-L748) `void GLAnyPet::MsgSad ( NET_MSG_GENERIC* nmg )` → [`MsgSad`](../../../symbols/6e.md#sym-6e84c1218f99b9697e84fb82ab5a2e66ae6b2fb6)
- [L750–755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L750-L755) `void GLAnyPet::MsgFunny ( NET_MSG_GENERIC* nmg )` → [`MsgFunny`](../../../symbols/41.md#sym-414cc5022923adcedb80ac62a9aaf0d1e8f6c7d0)
- [L757–762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L757-L762) `void GLAnyPet::MsgAccessoryDelete ( NET_MSG_GENERIC* nmg )` → [`MsgAccessoryDelete`](../../../symbols/42.md#sym-42e2a624aa710886bc78f14453626da0d12b68ed)
- [L764–787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L764-L787) `void GLAnyPet::MsgPetSkinPack ( NET_MSG_GENERIC* nmg )` → [`MsgPetSkinPack`](../../../symbols/99.md#sym-993fac6e0103165245a9cffe210ff26a2984cd22)
- [L790–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L790-L824) `DxEffSingleGroup* GLAnyPet::SK_EFF_SELFZONE ( const SANIMSTRIKE &sStrikeEff, const SKILL::EMEFFECTPOS emPOS, const char* const szZONE_EFF, STARGETID *pTarget )` → [`SK_EFF_SELFZONE`](../../../symbols/dc.md#sym-dc4da5a6ebd67c773ddafd7f579ba3107cd072e0)
- [L826–854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L826-L854) `void GLAnyPet::MsgProcess ( NET_MSG_GENERIC* nmg )` → [`MsgProcess`](../../../symbols/68.md#sym-6844d119ecb933e271afac4f8aa7003cf541e4d8)
- [L856–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L856-L860) `void GLAnyPet::GetSkinAABB( D3DXVECTOR3& vMin, D3DXVECTOR3& vMax )` → [`GetSkinAABB`](../../../symbols/2f.md#sym-2fa9959be96a8c54de7c9c6f52df5463be5bdfae)
- [L862–866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L862-L866) `float GLAnyPet::GetSkinScale()` → [`GetSkinScale`](../../../symbols/a1.md#sym-a1ea0aa1f2696a5f369180765f05e982fd28b174)
- [L868–872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L868-L872) `float GLAnyPet::GetSkinHeight()` → [`GetSkinHeight`](../../../symbols/69.md#sym-696404ad84a9f228c9d929e67842cb84d4c177a2)


### GLAnyPet::GLAnyPet — [L17–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L17-L38)

`GLAnyPet::GLAnyPet(void) : m_pd3dDevice(NULL), m_pSkinChar(NULL), m_vDir(D3DXVECTOR3(0,0,-1)), m_vDirOrig(D3DXVECTOR3(0,0,-1)), m_vPos(D3DXVECTOR3(0,0,0)), m_dwActionFlag(EM_PETACT_STOP), m_vTarPos(D3DXVECTOR3(0,0,0)), m_vMax(6,20,6), m_vMin(-6,0,-6), m_fHeight(20.f), m_vMaxOrg(6,20,6), m_vMinOrg(-6,0,-6), m_wAniSub(1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L21) **call_expression** `D3DXVECTOR3(0,0,-1)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L22) **call_expression** `D3DXVECTOR3(0,0,-1)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L23) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L26) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L37) **call_expression** `m_sPetSkinPackState.Init()`


### GLAnyPet::~GLAnyPet — [L40–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L40-L43)

`GLAnyPet::~GLAnyPet(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L42) **call_expression** `DeleteDeviceObjects ()`


### GLAnyPet::ASSIGN — [L45–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L45-L78)

`void GLAnyPet::ASSIGN ( PSDROPPET pDropPet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L47) **assignment_expression** `m_emTYPE = pDropPet->m_emTYPE`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L48) **assignment_expression** `m_dwGUID = pDropPet->m_dwGUID`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L49) **assignment_expression** `m_sPetID = pDropPet->m_sPetID`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L50) **assignment_expression** `m_dwOwner = pDropPet->m_dwOwner`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L51) **assignment_expression** `m_wStyle = pDropPet->m_wStyle`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L52) **assignment_expression** `m_wColor = pDropPet->m_wColor`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L53) **assignment_expression** `m_nFull = pDropPet->m_nFull`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L54) **assignment_expression** `m_vPos = pDropPet->m_vPos`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L55) **assignment_expression** `m_vDir = pDropPet->m_vDir`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L56) **assignment_expression** `m_vTarPos = pDropPet->m_vTarPos`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L58) **assignment_expression** `m_sMapID = pDropPet->m_sMapID`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L59) **assignment_expression** `m_dwCellID = pDropPet->m_dwCellID`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L61) **assignment_expression** `m_fRunSpeed = pDropPet->m_fRunSpeed`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L62) **assignment_expression** `m_fWalkSpeed = pDropPet->m_fWalkSpeed`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L64) **assignment_expression** `m_dwActionFlag = pDropPet->m_dwActionFlag`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L66) **assignment_expression** `m_wAniSub = pDropPet->m_wAniSub`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L68) **assignment_expression** `m_dwPetID = pDropPet->m_dwPetID`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L70) **assignment_expression** `m_dwOwner = pDropPet->m_dwOwner`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L72) **binary_expression** `i < PET_ACCETYPE_SIZE`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L72) **for_statement** `for ( WORD i = 0; i < PET_ACCETYPE_SIZE; ++i )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L72) **init_declarator** `i = 0`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L72) **update_expression** `++i`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L74) **assignment_expression** `m_PutOnItems[i] = pDropPet->m_PutOnItems[i]`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L77) **binary_expression** `PETNAMESIZE+1`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L77) **call_expression** `StringCchCopy ( m_szName, PETNAMESIZE+1, pDropPet->m_szName )`


### GLAnyPet::Create — [L80–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L80-L167)

`HRESULT GLAnyPet::Create ( PSDROPPET pDropPet, NavigationMesh* pNavi, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L83) **call_expression** `ASSIGN ( pDropPet )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L85) **assignment_expression** `m_pd3dDevice = pd3dDevice`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L87) **assignment_expression** `m_sPetSkinPackState.bUsePetSkinPack = pDropPet->m_petSkinPackData.bUsePetSkinPack`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L88) **assignment_expression** `m_sPetSkinPackState.petSkinMobID = pDropPet->m_petSkinPackData.sMobID`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L89) **assignment_expression** `m_sPetSkinPackState.fPetScale = pDropPet->m_petSkinPackData.fScale`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L93) **call_expression** `D3DXMatrixTranslation ( &matTrans, m_vPos.x, m_vPos.y, m_vPos.z )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L94) **call_expression** `DXGetThetaYFromDirection ( m_vDir, m_vDirOrig )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L94) **init_declarator** `fThetaY = DXGetThetaYFromDirection ( m_vDir, m_vDirOrig )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L95) **call_expression** `D3DXMatrixRotationY ( &matYRot, fThetaY )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L96) **assignment_expression** `m_matTrans = matYRot * matTrans`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L96) **binary_expression** `matYRot * matTrans`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L98) **if_statement** `if ( pNavi )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L100) **call_expression** `m_actorMove.Create ( pNavi, m_vPos, -1 )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L103) **call_expression** `FAILED ( SkinLoad ( pd3dDevice ) )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L103) **call_expression** `SkinLoad ( pd3dDevice )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L103) **if_statement** `if ( FAILED ( SkinLoad ( pd3dDevice ) ) )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L104) **return_statement** `return E_FAIL;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L106) **call_expression** `UpdateSuit ()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L109) **call_expression** `m_pSkinChar->GetAABBBox( m_vMaxOrg, m_vMinOrg )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L110) **assignment_expression** `m_fHeight = m_vMaxOrg.y - m_vMinOrg.y`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L110) **binary_expression** `m_vMaxOrg.y - m_vMinOrg.y`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L113) **call_expression** `IsSTATE ( EM_PETACT_MOVE )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L113) **if_statement** `if ( IsSTATE ( EM_PETACT_MOVE ) )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L116) **assignment_expression** `NetMsgBrd.dwGUID = m_dwGUID`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L117) **assignment_expression** `NetMsgBrd.vCurPos = m_vPos`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L118) **assignment_expression** `NetMsgBrd.vTarPos = m_vTarPos`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L119) **assignment_expression** `NetMsgBrd.dwFlag = m_dwActionFlag`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L121) **call_expression** `MsgGoto ( ( NET_MSG_GENERIC* ) &NetMsgBrd )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L121) **cast_expression** `( NET_MSG_GENERIC* ) &NetMsgBrd`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L125) **call_expression** `IsSTATE ( EM_PETACT_FUNNY )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L125) **if_statement** `if ( IsSTATE ( EM_PETACT_FUNNY ) )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L127) **call_expression** `m_pSkinChar->SELECTANI ( AN_GESTURE, (EMANI_SUBTYPE) m_wAniSub )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L127) **cast_expression** `(EMANI_SUBTYPE) m_wAniSub`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L132) **call_expression** `GLGaeaClient::GetInstance()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L132) **call_expression** `GLGaeaClient::GetInstance().GetChar ( m_dwOwner )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L132) **init_declarator** `pTarChar = GLGaeaClient::GetInstance().GetChar ( m_dwOwner )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L134) **if_statement** `if ( pTarChar )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L136) **binary_expression** `m_sActiveSkillID_A != NATIVEID_NULL ()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L136) **call_expression** `NATIVEID_NULL ()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L136) **if_statement** `if ( m_sActiveSkillID_A != NATIVEID_NULL () )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L138) **call_expression** `pTarChar->GetPosition ()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L138) **init_declarator** `sTargetID( CROW_PC, pTarChar->m_dwGaeaID, pTarChar->GetPosition () )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L139) **call_expression** `FACTEFF::NewSkillFactEffect ( sTargetID, pTarChar->GetCharSkin (), m_sActiveSkillID_A, pTarChar->GetMatrix (), sTargetID.vPos )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L139) **call_expression** `pTarChar->GetCharSkin ()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L139) **call_expression** `pTarChar->GetMatrix ()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L142) **binary_expression** `m_sActiveSkillID_B != NATIVEID_NULL ()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L142) **call_expression** `NATIVEID_NULL ()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L142) **if_statement** `if ( m_sActiveSkillID_B != NATIVEID_NULL () )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L144) **call_expression** `pTarChar->GetPosition ()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L144) **init_declarator** `sTargetID( CROW_PC, pTarChar->m_dwGaeaID, pTarChar->GetPosition () )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L145) **call_expression** `FACTEFF::NewSkillFactEffect ( sTargetID, pTarChar->GetCharSkin (), m_sActiveSkillID_B, pTarChar->GetMatrix (), sTargetID.vPos )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L145) **call_expression** `pTarChar->GetCharSkin ()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L145) **call_expression** `pTarChar->GetMatrix ()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L150) **call_expression** `IsSTATE ( EM_PETACT_SAD )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L150) **if_statement** `if ( IsSTATE ( EM_PETACT_SAD ) )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L152) **call_expression** `GLGaeaClient::GetInstance()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L152) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap ()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L152) **init_declarator** `* pLandMan = GLGaeaClient::GetInstance().GetActiveMap ()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L153) **call_expression** `pLandMan->GetChar ( m_dwOwner )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L153) **init_declarator** `pChar = pLandMan->GetChar ( m_dwOwner )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L154) **if_statement** `if ( pChar )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L157) **call_expression** `m_pSkinChar->SELECTANI ( AN_GESTURE, AN_SUB_04 )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L160) **binary_expression** `pChar->GetPosition () - m_vPos`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L160) **call_expression** `pChar->GetPosition ()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L160) **init_declarator** `vDirection = pChar->GetPosition () - m_vPos`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L161) **call_expression** `D3DXVec3Normalize ( &m_vDir, &vDirection )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L162) **assignment_expression** `m_vDir = vDirection`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L166) **return_statement** `return S_OK;`


### GLAnyPet::SkinLoad — [L169–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L169-L206)

`HRESULT GLAnyPet::SkinLoad ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L171) **init_declarator** `loadPetID = m_sPetID`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L172) **call_expression** `IsUsePetSkinPack()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L172) **if_statement** `if( IsUsePetSkinPack() )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L174) **assignment_expression** `loadPetID = m_sPetSkinPackState.petSkinMobID`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L177) **call_expression** `GLCrowDataMan::GetInstance()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L177) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( loadPetID )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L177) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( loadPetID )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L178) **if_statement** `if ( !pCrowData )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L178) **return_statement** `return E_FAIL;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L178) **unary_expression** `!pCrowData`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L180) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L180–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L180-L183) **call_expression** `DxSkinCharDataContainer::GetInstance().LoadData( pCrowData->GetSkinObjFile(), pd3dDevice, TRUE )`
- [L180–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L180-L183) **init_declarator** `* pSkinChar = DxSkinCharDataContainer::GetInstance().LoadData( pCrowData->GetSkinObjFile(), pd3dDevice, TRUE )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L181) **call_expression** `pCrowData->GetSkinObjFile()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L185) **if_statement** `if ( !pSkinChar )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L185) **return_statement** `return E_FAIL;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L185) **unary_expression** `!pSkinChar`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L187) **call_expression** `SAFE_DELETE(m_pSkinChar)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L188) **assignment_expression** `m_pSkinChar = new DxSkinChar`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L188) **new_expression** `new DxSkinChar`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L189) **call_expression** `m_pSkinChar->SetCharData ( pSkinChar, pd3dDevice )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L191) **call_expression** `m_pSkinChar->SELECTANI ( AN_GUARD_N, (EMANI_SUBTYPE)0 )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L191) **cast_expression** `(EMANI_SUBTYPE)0`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L194) **call_expression** `IsUsePetSkinPack()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L194) **if_statement** `if( IsUsePetSkinPack() )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L196) **assignment_expression** `m_sPetSkinPackState.bNotFoundGuard = TRUE`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L196) **call_expression** `m_pSkinChar->GETANIAMOUNT( AN_GUARD_N, AN_SUB_NONE )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L196) **if_statement** `if( !m_pSkinChar->GETANIAMOUNT( AN_GUARD_N, AN_SUB_NONE ) )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L196) **unary_expression** `!m_pSkinChar->GETANIAMOUNT( AN_GUARD_N, AN_SUB_NONE )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L197) **assignment_expression** `m_sPetSkinPackState.bNotFoundRun = TRUE`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L197) **call_expression** `m_pSkinChar->GETANIAMOUNT( AN_RUN, AN_SUB_NONE )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L197) **if_statement** `if( !m_pSkinChar->GETANIAMOUNT( AN_RUN, AN_SUB_NONE ) )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L197) **unary_expression** `!m_pSkinChar->GETANIAMOUNT( AN_RUN, AN_SUB_NONE )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L198) **assignment_expression** `m_sPetSkinPackState.bNotFoundWalk = TRUE`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L198) **call_expression** `m_pSkinChar->GETANIAMOUNT( AN_WALK, AN_SUB_NONE )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L198) **if_statement** `if( !m_pSkinChar->GETANIAMOUNT( AN_WALK, AN_SUB_NONE ) )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L198) **unary_expression** `!m_pSkinChar->GETANIAMOUNT( AN_WALK, AN_SUB_NONE )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L200) **assignment_expression** `m_sPetSkinPackState.bNotFoundAttack = TRUE`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L200) **call_expression** `m_pSkinChar->GETANIAMOUNT( AN_ATTACK, AN_SUB_NONE )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L200) **if_statement** `if( !m_pSkinChar->GETANIAMOUNT( AN_ATTACK, AN_SUB_NONE ) )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L200) **unary_expression** `!m_pSkinChar->GETANIAMOUNT( AN_ATTACK, AN_SUB_NONE )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L201) **assignment_expression** `m_sPetSkinPackState.bNotFoundSad = TRUE`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L201) **call_expression** `m_pSkinChar->GETANIAMOUNT( AN_GESTURE, AN_SUB_04 )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L201) **if_statement** `if( !m_pSkinChar->GETANIAMOUNT( AN_GESTURE, AN_SUB_04 ) )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L201) **unary_expression** `!m_pSkinChar->GETANIAMOUNT( AN_GESTURE, AN_SUB_04 )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L205) **return_statement** `return S_OK;`


### GLAnyPet::UpateAnimation — [L208–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L208-L211)

`HRESULT GLAnyPet::UpateAnimation ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L210) **return_statement** `return S_OK;`


### GLAnyPet::UpdatePetState — [L213–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L213-L237)

`HRESULT GLAnyPet::UpdatePetState ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L215) **call_expression** `IsSTATE ( EM_PETACT_STOP )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L215) **if_statement** `if ( IsSTATE ( EM_PETACT_STOP ) )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L220) **call_expression** `IsSTATE ( EM_PETACT_MOVE )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L220) **if_statement** `if ( IsSTATE ( EM_PETACT_MOVE ) )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L222) **call_expression** `m_actorMove.PathIsActive()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L222) **if_statement** `if ( !m_actorMove.PathIsActive() )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L222) **unary_expression** `!m_actorMove.PathIsActive()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L224) **call_expression** `ReSetSTATE ( EM_PETACT_MOVE )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L225) **call_expression** `SetSTATE ( EM_PETACT_STOP )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L226) **call_expression** `m_actorMove.Stop ()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L227) **call_expression** `m_pSkinChar->SELECTANI ( AN_GUARD_N, AN_SUB_NONE )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L231) **call_expression** `IsSTATE ( EM_PETACT_WAIT )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L231) **if_statement** `if ( IsSTATE ( EM_PETACT_WAIT ) )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L236) **return_statement** `return S_OK;`


### GLAnyPet::FrameMove — [L239–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L239-L300)

`HRESULT GLAnyPet::FrameMove( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L243) **call_expression** `UpdatePetState ( fTime, fElapsedTime )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L247) **assignment_expression** `hr = m_actorMove.Update ( fElapsedTime )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L247) **call_expression** `m_actorMove.Update ( fElapsedTime )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L248) **call_expression** `FAILED(hr)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L248) **if_statement** `if ( FAILED(hr) )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L248) **return_statement** `return E_FAIL;`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L255) **call_expression** `D3DXMatrixTranslation ( &matTrans, m_vPos.x, m_vPos.y, m_vPos.z )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L256) **call_expression** `DXGetThetaYFromDirection ( m_vDir, m_vDirOrig )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L256) **init_declarator** `fThetaY = DXGetThetaYFromDirection ( m_vDir, m_vDirOrig )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L257) **call_expression** `D3DXMatrixRotationY ( &matYRot, fThetaY )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L258) **assignment_expression** `m_matTrans = matYRot * matTrans`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L258) **binary_expression** `matYRot * matTrans`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L260) **call_expression** `m_pSkinChar->SetPosition ( m_vPos )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L262) **binary_expression** `IsUsePetSkinPack() && IsSTATE ( EM_PETACT_MOVE )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L262) **call_expression** `IsSTATE ( EM_PETACT_MOVE )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L262) **call_expression** `IsUsePetSkinPack()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L262) **if_statement** `if( IsUsePetSkinPack() && IsSTATE ( EM_PETACT_MOVE ) )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L266) **assignment_expression** `fSpeedGap1 = 1.0f / m_sPetSkinPackState.fPetScale`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L266) **binary_expression** `1.0f / m_sPetSkinPackState.fPetScale`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L267) **assignment_expression** `fSpeedGap2 = m_fRunSpeed / m_fWalkSpeed`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L267) **binary_expression** `IsSTATE( EM_PETACT_RUN ) && m_sPetSkinPackState.bNotFoundRun`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L267) **binary_expression** `m_fRunSpeed / m_fWalkSpeed`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L267) **call_expression** `IsSTATE( EM_PETACT_RUN )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L267) **if_statement** `if( IsSTATE( EM_PETACT_RUN ) && m_sPetSkinPackState.bNotFoundRun )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L268) **assignment_expression** `fSpeedGap2 = 1.0f`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L270) **assignment_expression** `fTempTime = fTime * fSpeedGap1 * fSpeedGap2`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L270) **binary_expression** `fTime * fSpeedGap1`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L270) **binary_expression** `fTime * fSpeedGap1 * fSpeedGap2`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L271) **assignment_expression** `fTempElapsedTime = fElapsedTime * fSpeedGap1 * fSpeedGap2`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L271) **binary_expression** `fElapsedTime * fSpeedGap1`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L271) **binary_expression** `fElapsedTime * fSpeedGap1 * fSpeedGap2`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L273) **call_expression** `m_pSkinChar->FrameMove ( fTempTime, fTempElapsedTime )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L275) **call_expression** `m_pSkinChar->FrameMove ( fTime, fElapsedTime )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L281) **assignment_expression** `m_vPos = m_actorMove.Position()`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L281) **call_expression** `m_actorMove.Position()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L284) **call_expression** `m_actorMove.NextPosition()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L284) **init_declarator** `vMovement = m_actorMove.NextPosition()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L285) **binary_expression** `vMovement.x != FLT_MAX`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L285) **binary_expression** `vMovement.x != FLT_MAX && vMovement.y != FLT_MAX`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L285) **binary_expression** `vMovement.x != FLT_MAX && vMovement.y != FLT_MAX && vMovement.z != FLT_MAX`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L285) **binary_expression** `vMovement.y != FLT_MAX`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L285) **binary_expression** `vMovement.z != FLT_MAX`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L285) **if_statement** `if ( vMovement.x != FLT_MAX && vMovement.y != FLT_MAX && vMovement.z != FLT_MAX )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L287) **binary_expression** `vMovement - m_vPos`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L287) **init_declarator** `vDirection = vMovement - m_vPos`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L288) **call_expression** `DxIsMinVector(vDirection,0.2f)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L288) **if_statement** `if ( !DxIsMinVector(vDirection,0.2f) )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L288) **unary_expression** `!DxIsMinVector(vDirection,0.2f)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L290) **call_expression** `D3DXVec3Normalize ( &vDirection, &vDirection )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L291) **assignment_expression** `m_vDir = vDirection`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L296) **assignment_expression** `m_vMax = m_vPos + m_vMaxOrg`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L296) **binary_expression** `m_vPos + m_vMaxOrg`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L297) **assignment_expression** `m_vMin = m_vPos + m_vMinOrg`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L297) **binary_expression** `m_vPos + m_vMinOrg`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L299) **return_statement** `return S_OK;`


### GLAnyPet::Render — [L302–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L302-L318)

`HRESULT GLAnyPet::Render( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L304) **if_statement** `if ( m_pSkinChar )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L306) **call_expression** `IsUsePetSkinPack()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L306) **if_statement** `if( IsUsePetSkinPack() )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L309) **call_expression** `D3DXMatrixScaling( &matScale, m_sPetSkinPackState.fPetScale, m_sPetSkinPackState.fPetScale, m_sPetSkinPackState.fPetScale )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L310) **assignment_expression** `matRender = matScale * m_matTrans`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L310) **binary_expression** `matScale * m_matTrans`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L311) **call_expression** `m_pSkinChar->Render( pd3dDevice, matRender, FALSE, TRUE, TRUE )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L313) **call_expression** `m_pSkinChar->Render( pd3dDevice, m_matTrans )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L317) **return_statement** `return S_OK;`


### GLAnyPet::RenderShadow — [L320–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L320-L332)

`HRESULT GLAnyPet::RenderShadow( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L324) **call_expression** `COLLISION::IsCollisionVolume ( cv, m_vMax, m_vMin )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L324) **if_statement** `if ( !COLLISION::IsCollisionVolume ( cv, m_vMax, m_vMin ) )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L324) **return_statement** `return S_OK;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L324) **unary_expression** `!COLLISION::IsCollisionVolume ( cv, m_vMax, m_vMin )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L328) **assignment_expression** `hr = DxShadowMap::GetInstance().RenderShadowCharMob ( m_pSkinChar, m_matTrans, pd3dDevice )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L328) **call_expression** `DxShadowMap::GetInstance()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L328) **call_expression** `DxShadowMap::GetInstance().RenderShadowCharMob ( m_pSkinChar, m_matTrans, pd3dDevice )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L329) **call_expression** `FAILED(hr)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L329) **if_statement** `if ( FAILED(hr) )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L329) **return_statement** `return hr;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L331) **return_statement** `return S_OK;`


### GLAnyPet::RenderReflect — [L334–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L334-L337)

`HRESULT GLAnyPet::RenderReflect( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L336) **return_statement** `return S_OK;`


### GLAnyPet::InitDeviceObjects — [L340–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L340-L343)

`HRESULT GLAnyPet::InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L342) **return_statement** `return S_OK;`


### GLAnyPet::RestoreDeviceObjects — [L345–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L345-L353)

`HRESULT GLAnyPet::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L347) **if_statement** `if ( m_pSkinChar )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L349) **call_expression** `m_pSkinChar->RestoreDeviceObjects ( pd3dDevice )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L352) **return_statement** `return S_OK;`


### GLAnyPet::InvalidateDeviceObjects — [L355–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L355-L363)

`HRESULT GLAnyPet::InvalidateDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L357) **if_statement** `if ( m_pSkinChar )`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L359) **call_expression** `m_pSkinChar->InvalidateDeviceObjects ()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L362) **return_statement** `return S_OK;`


### GLAnyPet::DeleteDeviceObjects — [L365–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L365-L375)

`HRESULT GLAnyPet::DeleteDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L367) **call_expression** `SAFE_DELETE(m_pSkinChar)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L368) **call_expression** `m_actorMove.ResetMovedData()`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L369) **call_expression** `m_actorMove.Stop()`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L370) **call_expression** `m_actorMove.Release()`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L372) **call_expression** `RESET ()`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L374) **return_statement** `return S_OK;`


### GLAnyPet::UpdateSuit — [L377–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L377-L441)

`HRESULT GLAnyPet::UpdateSuit ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L379) **call_expression** `IsUsePetSkinPack()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L379) **if_statement** `if( IsUsePetSkinPack() )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L379) **return_statement** `return S_OK;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L381) **call_expression** `GLCrowDataMan::GetInstance()`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L381) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( m_sPetID )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L381) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( m_sPetID )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L382) **if_statement** `if ( !pCrowData )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L382) **return_statement** `return E_FAIL;`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L382) **unary_expression** `!pCrowData`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L384) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L384–387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L384-L387) **call_expression** `DxSkinCharDataContainer::GetInstance().LoadData( pCrowData->GetSkinObjFile(), m_pd3dDevice, TRUE )`
- [L384–387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L384-L387) **init_declarator** `* pSkinChar = DxSkinCharDataContainer::GetInstance().LoadData( pCrowData->GetSkinObjFile(), m_pd3dDevice, TRUE )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L385) **call_expression** `pCrowData->GetSkinObjFile()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L389) **if_statement** `if ( !pSkinChar )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L389) **return_statement** `return E_FAIL;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L389) **unary_expression** `!pSkinChar`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L391) **call_expression** `GLCONST_PET::GetPetStyle ( m_emTYPE )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L391) **init_declarator** `&sSTYLE = GLCONST_PET::GetPetStyle ( m_emTYPE )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L395) **binary_expression** `sSTYLE.wSTYLENum > m_wStyle`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L395) **if_statement** `if ( sSTYLE.wSTYLENum > m_wStyle )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L397) **init_declarator** `strSTYLE_CPS = sSTYLE.strSTYLE_CPS[m_wStyle]`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L399) **init_declarator** `pCharPart = NULL`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L400) **assignment_expression** `pCharPart = m_pSkinChar->GetPiece(PIECE_HAIR)`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L400) **call_expression** `m_pSkinChar->GetPiece(PIECE_HAIR)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L402) **binary_expression** `pCharPart && strcmp(strSTYLE_CPS.c_str(),pCharPart->m_szFileName)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L402) **call_expression** `strSTYLE_CPS.c_str()`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L402) **call_expression** `strcmp(strSTYLE_CPS.c_str(),pCharPart->m_szFileName)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L402) **if_statement** `if ( pCharPart && strcmp(strSTYLE_CPS.c_str(),pCharPart->m_szFileName) )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L404) **call_expression** `m_pSkinChar->SetPiece ( strSTYLE_CPS.c_str(), m_pd3dDevice )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L404) **call_expression** `strSTYLE_CPS.c_str()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L409) **call_expression** `m_pSkinChar->SetHairColor( m_wColor )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L412) **binary_expression** `i < PET_ACCETYPE_SIZE`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L412) **for_statement** `for ( WORD i = 0; i < PET_ACCETYPE_SIZE; ++i )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L412) **init_declarator** `i = 0`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L412) **update_expression** `++i`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L414) **call_expression** `GLItemMan::GetInstance()`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L414) **call_expression** `GLItemMan::GetInstance().GetItem ( m_PutOnItems[i].sNativeID )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L414) **init_declarator** `* pSlotItem = GLItemMan::GetInstance().GetItem ( m_PutOnItems[i].sNativeID )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L415) **call_expression** `m_pSkinChar->SetPiece ( pSlotItem->GetPetWearingFile (), m_pd3dDevice )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L415) **call_expression** `pSlotItem->GetPetWearingFile ()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L415) **if_statement** `if ( pSlotItem )`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L418) **init_declarator** `pSkinPiece = NULL`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L419) **init_declarator** `pCharPart = NULL`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L421) **call_expression** `GetPieceFromSlot ( (PET_ACCESSORY_TYPE)i )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L421) **cast_expression** `(PET_ACCESSORY_TYPE)i`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L421) **init_declarator** `emPiece = GetPieceFromSlot ( (PET_ACCESSORY_TYPE)i )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L422) **binary_expression** `emPiece != PIECE_SIZE`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L422) **if_statement** `if ( emPiece != PIECE_SIZE )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L424) **assignment_expression** `pSkinPiece = pSkinChar->GetPiece(emPiece)`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L424) **call_expression** `pSkinChar->GetPiece(emPiece)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L425) **assignment_expression** `pCharPart = m_pSkinChar->GetPiece(emPiece)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L425) **call_expression** `m_pSkinChar->GetPiece(emPiece)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L427) **if_statement** `if ( pSkinPiece )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L429) **binary_expression** `pCharPart && strcmp(pSkinPiece->m_szFileName,pCharPart->m_szFileName)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L429) **call_expression** `strcmp(pSkinPiece->m_szFileName,pCharPart->m_szFileName)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L429) **if_statement** `if ( pCharPart && strcmp(pSkinPiece->m_szFileName,pCharPart->m_szFileName) )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L431) **call_expression** `m_pSkinChar->SetPiece ( pSkinPiece->m_szFileName, m_pd3dDevice )`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L434) **call_expression** `m_pSkinChar->ResetPiece ( emPiece )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L440) **return_statement** `return S_OK;`


### GLAnyPet::MsgGoto — [L443–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L443-L472)

`void GLAnyPet::MsgGoto ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L445) **cast_expression** `( GLMSG::SNETPET_GOTO_BRD* ) nmg`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L445) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_GOTO_BRD* ) nmg`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L447) **assignment_expression** `m_dwActionFlag = pNetMsg->dwFlag`
- [L449–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L449-L453) **call_expression** `m_actorMove.GotoLocation ( pNetMsg->vTarPos+D3DXVECTOR3(0,+10,0), pNetMsg->vTarPos+D3DXVECTOR3(0,-10,0) )`
- [L449–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L449-L453) **init_declarator** `bSucceed = m_actorMove.GotoLocation ( pNetMsg->vTarPos+D3DXVECTOR3(0,+10,0), pNetMsg->vTarPos+D3DXVECTOR3(0,-10,0) )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L451) **binary_expression** `pNetMsg->vTarPos+D3DXVECTOR3(0,+10,0)`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L451) **call_expression** `D3DXVECTOR3(0,+10,0)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L452) **binary_expression** `pNetMsg->vTarPos+D3DXVECTOR3(0,-10,0)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L452) **call_expression** `D3DXVECTOR3(0,-10,0)`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L455) **binary_expression** `pNetMsg->dwFlag&EM_PETACT_RUN`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L455) **init_declarator** `bReqRun = pNetMsg->dwFlag&EM_PETACT_RUN`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L457) **call_expression** `IsSTATE ( EM_PETACT_RUN )`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L457) **if_statement** `if ( IsSTATE ( EM_PETACT_RUN ) )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L459) **binary_expression** `IsUsePetSkinPack() && m_sPetSkinPackState.bNotFoundRun`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L459) **call_expression** `IsUsePetSkinPack()`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L459) **if_statement** `if( IsUsePetSkinPack() && m_sPetSkinPackState.bNotFoundRun )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L461) **call_expression** `m_pSkinChar->SELECTANI ( AN_WALK, AN_SUB_NONE )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L463) **call_expression** `m_pSkinChar->SELECTANI ( AN_RUN, AN_SUB_NONE )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L465) **call_expression** `m_actorMove.SetMaxSpeed ( m_fRunSpeed )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L469) **call_expression** `m_pSkinChar->SELECTANI ( AN_WALK, AN_SUB_NONE )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L470) **call_expression** `m_actorMove.SetMaxSpeed ( m_fWalkSpeed )`


### GLAnyPet::MsgStop — [L474–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L474-L490)

`void GLAnyPet::MsgStop ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L476) **cast_expression** `( GLMSG::SNETPET_STOP_BRD* ) nmg`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L476) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_STOP_BRD* ) nmg`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L479) **binary_expression** `pNetMsg->dwFlag&EM_PETACT_STOP`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L479) **init_declarator** `bReqStop = pNetMsg->dwFlag&EM_PETACT_STOP`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L480) **binary_expression** `bReqStop && !pNetMsg->bStopAttack`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L480) **if_statement** `if ( bReqStop && !pNetMsg->bStopAttack )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L480) **return_statement** `return;`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L480) **unary_expression** `!pNetMsg->bStopAttack`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L482) **assignment_expression** `m_dwActionFlag = pNetMsg->dwFlag`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L485) **binary_expression** `IsSTATE ( EM_PETACT_WAIT ) \|\| pNetMsg->bStopAttack`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L485) **call_expression** `IsSTATE ( EM_PETACT_WAIT )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L485) **if_statement** `if ( IsSTATE ( EM_PETACT_WAIT ) \|\| pNetMsg->bStopAttack )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L487) **call_expression** `m_actorMove.Stop ()`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L488) **call_expression** `m_pSkinChar->SELECTANI ( AN_GUARD_N, AN_SUB_NONE )`


### GLAnyPet::MsgSkillChange_A — [L493–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L493-L542)

`void GLAnyPet::MsgSkillChange_A ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L495) **cast_expression** `( GLMSG::SNETPET_REQ_SKILLCHANGE_A_BRD* ) nmg`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L495) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_REQ_SKILLCHANGE_A_BRD* ) nmg`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L498) **call_expression** `GLGaeaClient::GetInstance()`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L498) **call_expression** `GLGaeaClient::GetInstance().GetChar ( pNetMsg->dwTarID )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L498) **init_declarator** `pTarChar = GLGaeaClient::GetInstance().GetChar ( pNetMsg->dwTarID )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L499) **if_statement** `if ( pTarChar )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L501) **call_expression** `FACTEFF::DeleteSkillFactEffect ( STARGETID(CROW_PC, pTarChar->m_dwGaeaID, pTarChar->GetPosition () ), pTarChar->GetCharSkin (), m_sActiveSkillID_A )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L501) **call_expression** `STARGETID(CROW_PC, pTarChar->m_dwGaeaID, pTarChar->GetPosition () )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L501) **call_expression** `pTarChar->GetCharSkin ()`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L501) **call_expression** `pTarChar->GetPosition ()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L505) **assignment_expression** `m_sActiveSkillID_A = pNetMsg->sSkillID`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L508) **binary_expression** `m_sActiveSkillID_A != SNATIVEID(false)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L508) **call_expression** `SNATIVEID(false)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L508) **if_statement** `if ( m_sActiveSkillID_A != SNATIVEID(false) )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L510) **call_expression** `GLSkillMan::GetInstance()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L510) **call_expression** `GLSkillMan::GetInstance().GetData ( m_sActiveSkillID_A.wMainID, m_sActiveSkillID_A.wSubID )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L510) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( m_sActiveSkillID_A.wMainID, m_sActiveSkillID_A.wSubID )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L511) **if_statement** `if ( !pSkill )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L511) **return_statement** `return;`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L511) **unary_expression** `!pSkill`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L516) **init_declarator** `emELMT = EMELEMENT_SPIRIT`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L518) **binary_expression** `pSkill->m_sEXT_DATA.emSELFBODY==SKILL::EMTIME_FIRST`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L518) **if_statement** `if ( pSkill->m_sEXT_DATA.emSELFBODY==SKILL::EMTIME_FIRST )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L519) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L519) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffBody ( pSkill->m_sEXT_DATA.GETSELFBODY(emELMT), &sTARG, &m_vDir )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L519) **call_expression** `pSkill->m_sEXT_DATA.GETSELFBODY(emELMT)`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L522) **assignment_expression** `sStrike.m_emPiece = PIECE_HAIR`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L523) **assignment_expression** `sStrike.m_emEffect = EMSF_TARGET`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L524) **assignment_expression** `sStrike.m_dwFrame = 0`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L526) **binary_expression** `pSkill->m_sEXT_DATA.emSELFZONE01==SKILL::EMTIME_FIRST`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L526) **if_statement** `if ( pSkill->m_sEXT_DATA.emSELFZONE01==SKILL::EMTIME_FIRST )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L527) **call_expression** `SK_EFF_SELFZONE ( sStrike, pSkill->m_sEXT_DATA.emSELFZONE01_POS, pSkill->m_sEXT_DATA.GETSELFZONE01(emELMT), &sTARG )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L527) **call_expression** `pSkill->m_sEXT_DATA.GETSELFZONE01(emELMT)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L529) **binary_expression** `pSkill->m_sEXT_DATA.emSELFZONE02==SKILL::EMTIME_FIRST`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L529) **if_statement** `if ( pSkill->m_sEXT_DATA.emSELFZONE02==SKILL::EMTIME_FIRST )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L530) **call_expression** `SK_EFF_SELFZONE ( sStrike, pSkill->m_sEXT_DATA.emSELFZONE02_POS, pSkill->m_sEXT_DATA.GETSELFZONE02(emELMT), &sTARG )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L530) **call_expression** `pSkill->m_sEXT_DATA.GETSELFZONE02(emELMT)`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L532) **binary_expression** `pSkill->m_sEXT_DATA.emSELFZONE03==SKILL::EMTIME_FIRST`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L532) **if_statement** `if ( pSkill->m_sEXT_DATA.emSELFZONE03==SKILL::EMTIME_FIRST )`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L533) **call_expression** `SK_EFF_SELFZONE ( sStrike, pSkill->m_sEXT_DATA.emSELFZONE03_POS, pSkill->m_sEXT_DATA.GETSELFZONE03(emELMT), &sTARG )`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L533) **call_expression** `pSkill->m_sEXT_DATA.GETSELFZONE03(emELMT)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L536) **if_statement** `if ( pTarChar )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L538) **call_expression** `pTarChar->GetPosition ()`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L538) **init_declarator** `sTargetID( CROW_PC, pTarChar->m_dwGaeaID, pTarChar->GetPosition () )`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L539) **call_expression** `FACTEFF::NewSkillFactEffect ( sTargetID, pTarChar->GetCharSkin (), m_sActiveSkillID_A, pTarChar->GetMatrix (), sTargetID.vPos )`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L539) **call_expression** `pTarChar->GetCharSkin ()`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L539) **call_expression** `pTarChar->GetMatrix ()`


### GLAnyPet::MsgSkillChange_B — [L545–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L545-L594)

`void GLAnyPet::MsgSkillChange_B ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L547) **cast_expression** `( GLMSG::SNETPET_REQ_SKILLCHANGE_B_BRD* ) nmg`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L547) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_REQ_SKILLCHANGE_B_BRD* ) nmg`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L550) **call_expression** `GLGaeaClient::GetInstance()`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L550) **call_expression** `GLGaeaClient::GetInstance().GetChar ( pNetMsg->dwTarID )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L550) **init_declarator** `pTarChar = GLGaeaClient::GetInstance().GetChar ( pNetMsg->dwTarID )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L551) **if_statement** `if ( pTarChar )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L553) **call_expression** `FACTEFF::DeleteSkillFactEffect ( STARGETID(CROW_PC, pTarChar->m_dwGaeaID, pTarChar->GetPosition () ), pTarChar->GetCharSkin (), m_sActiveSkillID_B )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L553) **call_expression** `STARGETID(CROW_PC, pTarChar->m_dwGaeaID, pTarChar->GetPosition () )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L553) **call_expression** `pTarChar->GetCharSkin ()`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L553) **call_expression** `pTarChar->GetPosition ()`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L557) **assignment_expression** `m_sActiveSkillID_B = pNetMsg->sSkillID`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L560) **binary_expression** `m_sActiveSkillID_B != SNATIVEID(false)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L560) **call_expression** `SNATIVEID(false)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L560) **if_statement** `if ( m_sActiveSkillID_B != SNATIVEID(false) )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L562) **call_expression** `GLSkillMan::GetInstance()`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L562) **call_expression** `GLSkillMan::GetInstance().GetData ( m_sActiveSkillID_B.wMainID, m_sActiveSkillID_B.wSubID )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L562) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( m_sActiveSkillID_B.wMainID, m_sActiveSkillID_B.wSubID )`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L563) **if_statement** `if ( !pSkill )`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L563) **return_statement** `return;`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L563) **unary_expression** `!pSkill`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L568) **init_declarator** `emELMT = EMELEMENT_SPIRIT`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L570) **binary_expression** `pSkill->m_sEXT_DATA.emSELFBODY==SKILL::EMTIME_FIRST`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L570) **if_statement** `if ( pSkill->m_sEXT_DATA.emSELFBODY==SKILL::EMTIME_FIRST )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L571) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L571) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffBody ( pSkill->m_sEXT_DATA.GETSELFBODY(emELMT), &sTARG, &m_vDir )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L571) **call_expression** `pSkill->m_sEXT_DATA.GETSELFBODY(emELMT)`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L574) **assignment_expression** `sStrike.m_emPiece = PIECE_HAIR`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L575) **assignment_expression** `sStrike.m_emEffect = EMSF_TARGET`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L576) **assignment_expression** `sStrike.m_dwFrame = 0`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L578) **binary_expression** `pSkill->m_sEXT_DATA.emSELFZONE01==SKILL::EMTIME_FIRST`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L578) **if_statement** `if ( pSkill->m_sEXT_DATA.emSELFZONE01==SKILL::EMTIME_FIRST )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L579) **call_expression** `SK_EFF_SELFZONE ( sStrike, pSkill->m_sEXT_DATA.emSELFZONE01_POS, pSkill->m_sEXT_DATA.GETSELFZONE01(emELMT), &sTARG )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L579) **call_expression** `pSkill->m_sEXT_DATA.GETSELFZONE01(emELMT)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L581) **binary_expression** `pSkill->m_sEXT_DATA.emSELFZONE02==SKILL::EMTIME_FIRST`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L581) **if_statement** `if ( pSkill->m_sEXT_DATA.emSELFZONE02==SKILL::EMTIME_FIRST )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L582) **call_expression** `SK_EFF_SELFZONE ( sStrike, pSkill->m_sEXT_DATA.emSELFZONE02_POS, pSkill->m_sEXT_DATA.GETSELFZONE02(emELMT), &sTARG )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L582) **call_expression** `pSkill->m_sEXT_DATA.GETSELFZONE02(emELMT)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L584) **binary_expression** `pSkill->m_sEXT_DATA.emSELFZONE03==SKILL::EMTIME_FIRST`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L584) **if_statement** `if ( pSkill->m_sEXT_DATA.emSELFZONE03==SKILL::EMTIME_FIRST )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L585) **call_expression** `SK_EFF_SELFZONE ( sStrike, pSkill->m_sEXT_DATA.emSELFZONE03_POS, pSkill->m_sEXT_DATA.GETSELFZONE03(emELMT), &sTARG )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L585) **call_expression** `pSkill->m_sEXT_DATA.GETSELFZONE03(emELMT)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L588) **if_statement** `if ( pTarChar )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L590) **call_expression** `pTarChar->GetPosition ()`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L590) **init_declarator** `sTargetID( CROW_PC, pTarChar->m_dwGaeaID, pTarChar->GetPosition () )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L591) **call_expression** `FACTEFF::NewSkillFactEffect ( sTargetID, pTarChar->GetCharSkin (), m_sActiveSkillID_B, pTarChar->GetMatrix (), sTargetID.vPos )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L591) **call_expression** `pTarChar->GetCharSkin ()`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L591) **call_expression** `pTarChar->GetMatrix ()`


### GLAnyPet::MsgUpdateMoveState — [L596–611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L596-L611)

`void GLAnyPet::MsgUpdateMoveState ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L598–599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L598-L599) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_REQ_UPDATE_MOVESTATE_BRD* ) nmg`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L599) **cast_expression** `( GLMSG::SNETPET_REQ_UPDATE_MOVESTATE_BRD* ) nmg`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L601) **assignment_expression** `m_dwActionFlag = pNetMsg->dwFlag`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L603) **call_expression** `IsSTATE ( EM_PETACT_RUN )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L603) **call_expression** `m_actorMove.SetMaxSpeed ( m_fRunSpeed )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L603) **if_statement** `if ( IsSTATE ( EM_PETACT_RUN ) )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L604) **call_expression** `m_actorMove.SetMaxSpeed ( m_fWalkSpeed )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L606) **call_expression** `IsSTATE ( EM_PETACT_MOVE )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L606) **if_statement** `if ( IsSTATE ( EM_PETACT_MOVE ) )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L608) **call_expression** `IsSTATE ( EM_PETACT_RUN )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L608) **call_expression** `m_pSkinChar->SELECTANI ( AN_RUN, AN_SUB_NONE )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L608) **if_statement** `if ( IsSTATE ( EM_PETACT_RUN ) )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L609) **call_expression** `m_pSkinChar->SELECTANI ( AN_WALK, AN_SUB_NONE )`


### GLAnyPet::MsgRename — [L613–617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L613-L617)

`void GLAnyPet::MsgRename ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L615) **cast_expression** `( GLMSG::SNETPET_REQ_RENAME_BRD* ) nmg`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L615) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_REQ_RENAME_BRD* ) nmg`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L616) **binary_expression** `PETNAMESIZE+1`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L616) **call_expression** `StringCchCopy ( m_szName, PETNAMESIZE+1, pNetMsg->szName )`


### GLAnyPet::MsgChangeColor — [L619–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L619-L625)

`void GLAnyPet::MsgChangeColor ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L621) **cast_expression** `( GLMSG::SNETPET_REQ_CHANGE_COLOR_BRD* ) nmg`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L621) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_REQ_CHANGE_COLOR_BRD* ) nmg`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L622) **assignment_expression** `m_wColor = pNetMsg->wColor`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L624) **call_expression** `UpdateSuit ()`


### GLAnyPet::MsgChangeStyle — [L627–634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L627-L634)

`void GLAnyPet::MsgChangeStyle ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L629) **cast_expression** `( GLMSG::SNETPET_REQ_CHANGE_STYLE_BRD* ) nmg`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L629) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_REQ_CHANGE_STYLE_BRD* ) nmg`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L631) **assignment_expression** `m_wStyle = pNetMsg->wStyle`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L632) **assignment_expression** `m_wColor = pNetMsg->wColor`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L633) **call_expression** `UpdateSuit ()`


### GLAnyPet::MsgChangeAccessory — [L636–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L636-L642)

`void GLAnyPet::MsgChangeAccessory ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L638) **cast_expression** `( GLMSG::SNETPET_REQ_SLOT_EX_HOLD_BRD* ) nmg`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L638) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_REQ_SLOT_EX_HOLD_BRD* ) nmg`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L640) **call_expression** `SetSlotItem ( pNetMsg->emSuit, pNetMsg->sItemCustom )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L641) **call_expression** `UpdateSuit ()`


### GLAnyPet::MsgLearnSkill — [L644–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L644-L654)

`void GLAnyPet::MsgLearnSkill ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L648) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L648–653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L648-L653) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( GLCONST_CHAR::strSKILL_LEARN_EFFECT.c_str(), m_matTrans, &sTargetID )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L650) **call_expression** `GLCONST_CHAR::strSKILL_LEARN_EFFECT.c_str()`


### GLAnyPet::MsgRemoveSlotItem — [L656–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L656-L661)

`void GLAnyPet::MsgRemoveSlotItem ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L658) **cast_expression** `( GLMSG::SNETPET_REQ_REMOVE_SLOTITEM_BRD* ) nmg`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L658) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_REQ_REMOVE_SLOTITEM_BRD* ) nmg`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L659) **call_expression** `ReSetSlotItem ( pNetMsg->emSuit )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L660) **call_expression** `UpdateSuit ()`


### GLAnyPet::MsgAttack — [L663–723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L663-L723)

`void GLAnyPet::MsgAttack ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L666) **call_expression** `m_actorMove.PathIsActive ()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L666) **if_statement** `if ( m_actorMove.PathIsActive () )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L666) **return_statement** `return;`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L668) **cast_expression** `( GLMSG::SNETPET_ATTACK_BRD* ) nmg`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L668) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_ATTACK_BRD* ) nmg`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L669) **assignment_expression** `m_dwActionFlag = EM_PETACT_ATTACK`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L671) **binary_expression** `pNetMsg->sTarID.emCrow == CROW_PC`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L671) **if_statement** `if ( pNetMsg->sTarID.emCrow == CROW_PC )`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L673) **call_expression** `GLGaeaClient::GetInstance()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L673) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap ()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L673) **init_declarator** `* pLandMan = GLGaeaClient::GetInstance().GetActiveMap ()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L674) **call_expression** `pLandMan->GetChar ( pNetMsg->sTarID.dwID )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L674) **init_declarator** `pChar = pLandMan->GetChar ( pNetMsg->sTarID.dwID )`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L675) **if_statement** `if ( pChar )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L678) **binary_expression** `pChar->GetPosition () - m_vPos`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L678) **call_expression** `pChar->GetPosition ()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L678) **init_declarator** `vDirection = pChar->GetPosition () - m_vPos`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L679) **call_expression** `D3DXVec3Normalize ( &m_vDir, &vDirection )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L680) **assignment_expression** `m_vDir = vDirection`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L682) **call_expression** `m_pSkinChar->SELECTANI ( AN_ATTACK, AN_SUB_NONE )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L688) **binary_expression** `GLGaeaClient::GetInstance().GetCharacter()->GetPosition () - m_vPos`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L688) **call_expression** `GLGaeaClient::GetInstance()`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L688) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L688) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->GetPosition ()`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L688) **init_declarator** `vDirection = GLGaeaClient::GetInstance().GetCharacter()->GetPosition () - m_vPos`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L689) **call_expression** `D3DXVec3Normalize ( &m_vDir, &vDirection )`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L690) **assignment_expression** `m_vDir = vDirection`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L692) **call_expression** `m_pSkinChar->SELECTANI ( AN_ATTACK, AN_SUB_NONE )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L695) **binary_expression** `pNetMsg->sTarID.emCrow == CROW_MOB`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L695) **if_statement** `if ( pNetMsg->sTarID.emCrow == CROW_MOB )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L697) **call_expression** `GLGaeaClient::GetInstance()`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L697) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap ()`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L697) **init_declarator** `* pLandMan = GLGaeaClient::GetInstance().GetActiveMap ()`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L698) **call_expression** `pLandMan->GetCrow ( pNetMsg->sTarID.dwID )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L698) **init_declarator** `pCrow = pLandMan->GetCrow ( pNetMsg->sTarID.dwID )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L699) **if_statement** `if ( pCrow )`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L702) **binary_expression** `pCrow->GetPosition () - m_vPos`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L702) **call_expression** `pCrow->GetPosition ()`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L702) **init_declarator** `vDirection = pCrow->GetPosition () - m_vPos`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L703) **call_expression** `D3DXVec3Normalize ( &m_vDir, &vDirection )`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L704) **assignment_expression** `m_vDir = vDirection`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L706) **call_expression** `m_pSkinChar->SELECTANI ( AN_ATTACK, AN_SUB_NONE )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L709) **binary_expression** `pNetMsg->sTarID.emCrow == CROW_SUMMON`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L709) **if_statement** `if ( pNetMsg->sTarID.emCrow == CROW_SUMMON )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L711) **call_expression** `GLGaeaClient::GetInstance()`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L711) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap ()`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L711) **init_declarator** `* pLandMan = GLGaeaClient::GetInstance().GetActiveMap ()`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L712) **call_expression** `pLandMan->GetCrow ( pNetMsg->sTarID.dwID )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L712) **init_declarator** `pCrow = pLandMan->GetCrow ( pNetMsg->sTarID.dwID )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L713) **if_statement** `if ( pCrow )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L716) **binary_expression** `pCrow->GetPosition () - m_vPos`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L716) **call_expression** `pCrow->GetPosition ()`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L716) **init_declarator** `vDirection = pCrow->GetPosition () - m_vPos`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L717) **call_expression** `D3DXVec3Normalize ( &m_vDir, &vDirection )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L718) **assignment_expression** `m_vDir = vDirection`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L720) **call_expression** `m_pSkinChar->SELECTANI ( AN_ATTACK, AN_SUB_NONE )`


### GLAnyPet::MsgSad — [L725–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L725-L748)

`void GLAnyPet::MsgSad ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L727) **cast_expression** `( GLMSG::SNETPET_SAD_BRD* ) nmg`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L727) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_SAD_BRD* ) nmg`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L729) **call_expression** `GLGaeaClient::GetInstance()`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L729) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap ()`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L729) **init_declarator** `* pLandMan = GLGaeaClient::GetInstance().GetActiveMap ()`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L730) **call_expression** `pLandMan->GetChar ( pNetMsg->dwOwner )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L730) **init_declarator** `pChar = pLandMan->GetChar ( pNetMsg->dwOwner )`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L731) **if_statement** `if ( pChar )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L733) **assignment_expression** `m_dwActionFlag = EM_PETACT_SAD`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L736) **binary_expression** `IsUsePetSkinPack() && m_sPetSkinPackState.bNotFoundSad`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L736) **call_expression** `IsUsePetSkinPack()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L736) **if_statement** `if( IsUsePetSkinPack() && m_sPetSkinPackState.bNotFoundSad )`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L738) **call_expression** `m_pSkinChar->SELECTANI ( AN_GUARD_N, AN_SUB_NONE )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L740) **call_expression** `m_pSkinChar->SELECTANI ( AN_GESTURE, AN_SUB_04 )`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L744) **binary_expression** `pChar->GetPosition () - m_vPos`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L744) **call_expression** `pChar->GetPosition ()`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L744) **init_declarator** `vDirection = pChar->GetPosition () - m_vPos`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L745) **call_expression** `D3DXVec3Normalize ( &m_vDir, &vDirection )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L746) **assignment_expression** `m_vDir = vDirection`


### GLAnyPet::MsgFunny — [L750–755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L750-L755)

`void GLAnyPet::MsgFunny ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L752) **cast_expression** `( GLMSG::SNETPET_REQ_FUNNY_BRD* ) nmg`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L752) **init_declarator** `* pNetMsg = ( GLMSG::SNETPET_REQ_FUNNY_BRD* ) nmg`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L753) **assignment_expression** `m_wAniSub = pNetMsg->wFunny`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L754) **call_expression** `m_pSkinChar->SELECTANI ( AN_GESTURE, (EMANI_SUBTYPE) m_wAniSub )`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L754) **cast_expression** `(EMANI_SUBTYPE) m_wAniSub`


### GLAnyPet::MsgAccessoryDelete — [L757–762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L757-L762)

`void GLAnyPet::MsgAccessoryDelete ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L759) **cast_expression** `(GLMSG::SNETPET_ACCESSORY_DELETE_BRD*) nmg`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L759) **init_declarator** `* pNetMsg = (GLMSG::SNETPET_ACCESSORY_DELETE_BRD*) nmg`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L760) **assignment_expression** `m_PutOnItems[pNetMsg->accetype] = SITEMCUSTOM ()`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L760) **call_expression** `SITEMCUSTOM ()`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L761) **call_expression** `UpdateSuit ()`


### GLAnyPet::MsgPetSkinPack — [L764–787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L764-L787)

`void GLAnyPet::MsgPetSkinPack ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L766) **cast_expression** `(GLMSG::SNETPET_SKINPACKOPEN_BRD*) nmg`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L766) **init_declarator** `* pNetMsg = (GLMSG::SNETPET_SKINPACKOPEN_BRD*) nmg`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L768) **assignment_expression** `m_sPetSkinPackState.bUsePetSkinPack = pNetMsg->sPetSkinPackData.bUsePetSkinPack`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L769) **assignment_expression** `m_sPetSkinPackState.petSkinMobID = pNetMsg->sPetSkinPackData.sMobID`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L770) **assignment_expression** `m_sPetSkinPackState.fPetScale = pNetMsg->sPetSkinPackData.fScale`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L774) **call_expression** `GetPosition ()`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L774) **init_declarator** `vPos = GetPosition ()`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L775) **call_expression** `D3DXMatrixTranslation ( &matEffect, vPos.x, vPos.y, vPos.z )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L777) **call_expression** `GLCONST_CHAR::strPET_GEN_EFFECT.c_str()`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L777) **init_declarator** `strGEN_EFFECT = GLCONST_CHAR::strPET_GEN_EFFECT.c_str()`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L779) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L779) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup( strGEN_EFFECT.c_str(), matEffect, &sTargetID )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L779) **call_expression** `strGEN_EFFECT.c_str()`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L780) **call_expression** `SkinLoad( m_pd3dDevice )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L783) **call_expression** `GetSkinChar()`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L783) **call_expression** `GetSkinChar()->GetAABBBox( m_vMaxOrg, m_vMinOrg )`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L784) **assignment_expression** `m_fHeight = ( m_vMaxOrg.y - m_vMinOrg.y ) * m_sPetSkinPackState.fPetScale`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L784) **binary_expression** `( m_vMaxOrg.y - m_vMinOrg.y ) * m_sPetSkinPackState.fPetScale`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L784) **binary_expression** `m_vMaxOrg.y - m_vMinOrg.y`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L786) **call_expression** `IsUsePetSkinPack()`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L786) **call_expression** `UpdateSuit ()`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L786) **if_statement** `if( !IsUsePetSkinPack() )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L786) **unary_expression** `!IsUsePetSkinPack()`


### GLAnyPet::SK_EFF_SELFZONE — [L790–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L790-L824)

`DxEffSingleGroup* GLAnyPet::SK_EFF_SELFZONE ( const SANIMSTRIKE &sStrikeEff, const SKILL::EMEFFECTPOS emPOS, const char* const szZONE_EFF, STARGETID *pTarget )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L795) **init_declarator** `bTRANS(FALSE)`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L796) **binary_expression** `emPOS == SKILL::EMPOS_STRIKE`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L796) **if_statement** `if ( emPOS == SKILL::EMPOS_STRIKE )`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L799) **binary_expression** `m_vDir * 60.0f`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L799) **binary_expression** `m_vPos + m_vDir * 60.0f`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L799) **init_declarator** `vTARPOS = m_vPos + m_vDir * 60.0f`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L802) **init_declarator** `vOUT(0.0f,0.0f,0.0f)`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L803) **call_expression** `STRIKE_SELECT::SelectStrike( m_pSkinChar, vTARPOS, vOUT, sStrikeEff )`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L803) **init_declarator** `bOk = STRIKE_SELECT::SelectStrike( m_pSkinChar, vTARPOS, vOUT, sStrikeEff )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L804) **if_statement** `if ( bOk )`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L806) **assignment_expression** `bTRANS = TRUE`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L808) **call_expression** `D3DXMatrixTranslation ( &matTrans, vOUT.x, vOUT.y, vOUT.z )`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L813) **if_statement** `if ( !bTRANS )`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L813) **unary_expression** `!bTRANS`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L815) **assignment_expression** `bTRANS = TRUE`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L818) **binary_expression** `D3DX_PI/2.0f`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L818) **call_expression** `D3DXMatrixRotationY ( &matYRot, D3DX_PI/2.0f )`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L819) **assignment_expression** `matTrans = matYRot * m_matTrans`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L819) **binary_expression** `matYRot * m_matTrans`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L823) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L823) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( szZONE_EFF, matTrans, pTarget )`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L823) **return_statement** `return DxEffGroupPlayer::GetInstance().NewEffGroup ( szZONE_EFF, matTrans, pTarget );`


### GLAnyPet::MsgProcess — [L826–854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L826-L854)

`void GLAnyPet::MsgProcess ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L828) **switch_statement** `switch ( nmg->nType )`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L830) **break_statement** `break;`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L830) **call_expression** `MsgGoto ( nmg )`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L830) **case_statement** `case NET_MSG_PET_GOTO_BRD`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L831) **break_statement** `break;`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L831) **call_expression** `MsgUpdateMoveState ( nmg )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L831) **case_statement** `case NET_MSG_PET_REQ_UPDATE_MOVE_STATE_BRD`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L832) **break_statement** `break;`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L832) **call_expression** `MsgStop ( nmg )`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L832) **case_statement** `case NET_MSG_PET_STOP_BRD`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L835) **break_statement** `break;`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L835) **call_expression** `MsgSkillChange_A ( nmg )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L835) **case_statement** `case NET_MSG_PET_REQ_SKILLCHANGE_A_BRD`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L836) **break_statement** `break;`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L836) **call_expression** `MsgSkillChange_B ( nmg )`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L836) **case_statement** `case NET_MSG_PET_REQ_SKILLCHANGE_B_BRD`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L838) **break_statement** `break;`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L838) **call_expression** `MsgRename ( nmg )`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L838) **case_statement** `case NET_MSG_PET_REQ_RENAME_BRD`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L839) **break_statement** `break;`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L839) **call_expression** `MsgChangeColor ( nmg )`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L839) **case_statement** `case NET_MSG_PET_REQ_CHANGE_COLOR_BRD`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L840) **break_statement** `break;`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L840) **call_expression** `MsgChangeStyle ( nmg )`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L840) **case_statement** `case NET_MSG_PET_REQ_CHANGE_STYLE_BRD`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L841) **break_statement** `break;`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L841) **call_expression** `MsgChangeAccessory ( nmg )`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L841) **case_statement** `case NET_MSG_PET_REQ_SLOT_EX_HOLD_BRD`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L842) **break_statement** `break;`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L842) **call_expression** `MsgLearnSkill ( nmg )`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L842) **case_statement** `case NET_MSG_PET_REQ_LEARNSKILL_BRD`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L843) **break_statement** `break;`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L843) **call_expression** `MsgFunny ( nmg )`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L843) **case_statement** `case NET_MSG_PET_REQ_FUNNY_BRD`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L844) **break_statement** `break;`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L844) **call_expression** `MsgRemoveSlotItem ( nmg )`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L844) **case_statement** `case NET_MSG_PET_REMOVE_SLOTITEM_BRD`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L845) **break_statement** `break;`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L845) **call_expression** `MsgAttack ( nmg )`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L845) **case_statement** `case NET_MSG_PET_ATTACK_BRD`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L846) **break_statement** `break;`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L846) **call_expression** `MsgSad ( nmg )`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L846) **case_statement** `case NET_MSG_PET_SAD_BRD`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L847) **break_statement** `break;`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L847) **call_expression** `MsgAccessoryDelete ( nmg )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L847) **case_statement** `case NET_MSG_PET_ACCESSORY_DELETE_BRD`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L848) **break_statement** `break;`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L848) **call_expression** `MsgPetSkinPack ( nmg )`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L848) **case_statement** `case NET_MSG_PET_PETSKINPACKOPEN_BRD`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L850) **case_statement** `default`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L851) **call_expression** `CDebugSet::ToListView ( "<string>", nmg->nType )`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L852) **break_statement** `break;`


### GLAnyPet::GetSkinAABB — [L856–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L856-L860)

`void GLAnyPet::GetSkinAABB( D3DXVECTOR3& vMin, D3DXVECTOR3& vMax )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L858) **if_statement** `if( m_pSkinChar )`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L859) **call_expression** `m_pSkinChar->GetAABBBox( vMax, vMin )`


### GLAnyPet::GetSkinScale — [L862–866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L862-L866)

`float GLAnyPet::GetSkinScale()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L864) **if_statement** `if( !m_pSkinChar )`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L864) **return_statement** `return 1.0f;`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L864) **unary_expression** `!m_pSkinChar`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L865) **call_expression** `m_pSkinChar->GetScale()`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L865) **return_statement** `return m_pSkinChar->GetScale();`


### GLAnyPet::GetSkinHeight — [L868–872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L868-L872)

`float GLAnyPet::GetSkinHeight()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L870) **if_statement** `if( !m_pSkinChar )`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L870) **return_statement** `return 20.0f;`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L870) **unary_expression** `!m_pSkinChar`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L871) **return_statement** `return m_pSkinChar->m_fHeight;`


## Call-name cross-reference candidates
- [`ASSIGN`](../../../symbols/9e.md#sym-9eacaacf77cf16a79c7c37d50b06b15d12fad19e): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L83)
- [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L100)
- [`D3DXMatrixRotationY`](../../../symbols/85.md#sym-85ea85ca4ea35a7c6a8c94fbce8c0c527cace533): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L95), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L257), [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L818)
- [`D3DXMatrixScaling`](../../../symbols/59.md#sym-593bcfbd947b9bb10aba3fcb068f6e48515def71): [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L309)
- [`D3DXMatrixTranslation`](../../../symbols/0a.md#sym-0a102867bd768b96147070d652c9a8e22bb71b8f): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L93), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L255), [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L775), [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L808)
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L21), [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L22), [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L23), [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L26), [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L451), [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L452)
- [`D3DXVec3Normalize`](../../../symbols/5b.md#sym-5b88d5675080e19eff283f17bfcd066eda6e660c): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L161), [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L290), [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L679), [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L689), [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L703), [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L717), [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L745)
- [`DXGetThetaYFromDirection`](../../../symbols/d1.md#sym-d159ac66a83533cb93ca3edf4d9c66f818addc3d): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L94), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L256)
- [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.cpp#L42)
