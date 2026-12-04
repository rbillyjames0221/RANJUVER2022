# RanSource/Lib_Client/G-Logic/GLLandManClient.cpp — part 1

[Back to file index](GLLandManClient.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L2) `./GLLandManClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLLandManClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L3) `./GLItemMan.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L4) `./GLGaeaClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L5) `./GLLandMark.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLLandMark.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMark.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L6) `../Lib_ClientUI/Interface/InnerInterface.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/InnerInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterface.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L8) `../Lib_ClientUI/Interface/NameDisplayMan.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/NameDisplayMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplayMan.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L9) `../Lib_ClientUI/Interface/ItemShopIconMan.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/ItemShopIconMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ItemShopIconMan.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L10) `../../Lib_Engine/DxCommon/DxViewPort.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L12) `../../Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L13) `../../Lib_Engine/DxSound/DxSoundLib.h` — relative-exact: [RanSource/Lib_Engine/DxSound/DxSoundLib.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/DxSoundLib.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L14) `../../Lib_Engine/Meshs/DxSimpleMeshMan.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSimpleMeshMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSimpleMeshMan.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L15) `../../Lib_Engine/Utils/RANPARAM.h` — relative-exact: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L17) `../../Lib_Engine/DxEffect/Single/DxEffExtra.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Single/DxEffExtra.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffExtra.h)


## Types, fields, declarations, enumerators and macros
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L20-L21) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L19) `#ifdef _DEBUG`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L20) `#define new DEBUG_NEW`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L21) `#endif`


## Function list
- [L23–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L23-L48) `GLLandManClient::GLLandManClient(void) : m_fAge(0.0f) , m_pd3dDevice(NULL) , m_bPeaceZone(FALSE) , m_bClubBattle(false) , m_bClubBattleHall(false) , m_fCommission(0.0f) , m_bClubDeathMatch(false) , m_bClubDeathMatchHall(false) , m_dwGuidClub(0) , m_dwGuidClubMarkVer(0) , m_bPVPTyrannyMap(false) /*pvp tyranny, Juver, 2017/08/25 */ , m_bPVPSchoolWarsMap(false) /*school wars, Juver, 2018/01/19 */ , m_bPVPCaptureTheFlagMap(false) /*pvp capture the flag, Juver, 2018/01/24 */` → [`GLLandManClient`](../../../symbols/f4.md#sym-f42b06ada44718e9494f2c6d5e35834c705b3975)
- [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L50-L53) `GLLandManClient::~GLLandManClient(void)` → [`~GLLandManClient`](../../../symbols/be.md#sym-beda47c2e3c3284851167f4f651d3bd3a2f367d1)
- [L55–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L55-L59) `GLLandManClient& GLLandManClient::GetInstance()` → [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L61–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L61-L97) `BOOL GLLandManClient::LoadFile ( const char *szFile )` → [`LoadFile`](../../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e)
- [L99–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L99-L173) `HRESULT GLLandManClient::Create ( const char* szSetFileName, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 &vBasicPos, SNATIVEID* pMapID, BOOL bPeaceZone )` → [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L175–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L175-L210) `void GLLandManClient::CleanUp ()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L212–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L212-L215) `HRESULT GLLandManClient::ActiveMap ()` → [`ActiveMap`](../../../symbols/be.md#sym-be6ad9d5e6a431425413e716b6767d6645489c4a)
- [L217–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L217-L221) `void GLLandManClient::SETITEM_PICKDELAY ( DWORD dwGlobID )` → [`SETITEM_PICKDELAY`](../../../symbols/26.md#sym-261e50f5aa048df921248726e862450ec2ed287a)
- [L223–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L223-L227) `void GLLandManClient::SETMONEY_PICKDELAY ( DWORD dwGlobID )` → [`SETMONEY_PICKDELAY`](../../../symbols/14.md#sym-143636fef84b9bd37e41b431f19ecff01a379301)
- [L229–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L229-L234) `BOOL GLLandManClient::ISITEM_PICKDELAY ( DWORD dwGlobID )` → [`ISITEM_PICKDELAY`](../../../symbols/6c.md#sym-6ca7de995eabd46cedf93b610bb02737e6c768c4)
- [L236–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L236-L241) `BOOL GLLandManClient::ISMONEY_PICKDELAY ( DWORD dwGlobID )` → [`ISMONEY_PICKDELAY`](../../../symbols/f8.md#sym-f85dd6616b28a484f6ee770c3492977912f482cc)
- [L243–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L243-L251) `HRESULT GLLandManClient::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L253–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L253-L304) `HRESULT GLLandManClient::RestoreDeviceObjects()` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L306–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L306-L357) `HRESULT GLLandManClient::InvalidateDeviceObjects()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L359–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L359-L367) `HRESULT GLLandManClient::DeleteDeviceObjects()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L370–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L370-L389) `HRESULT GLLandManClient::ClientUpdate(D3DXVECTOR3 myPos, D3DXVECTOR3 myDir,DWORD myPassenger,DWORD myID )` → [`ClientUpdate`](../../../symbols/02.md#sym-02e56a9aa2a358770f8336d839ae6ee1b9e7e4ae)
- [L391–416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L391-L416) `HRESULT GLLandManClient::ClientUpdate()` → [`ClientUpdate`](../../../symbols/02.md#sym-02e56a9aa2a358770f8336d839ae6ee1b9e7e4ae)
- [L418–524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L418-L524) `HRESULT GLLandManClient::FrameMove ( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L526–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L526-L534) `HRESULT GLLandManClient::Render ( CLIPVOLUME &CV )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L536–829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L536-L829) `HRESULT GLLandManClient::Render_MobItem ( CLIPVOLUME &CV )` → [`Render_MobItem`](../../../symbols/0a.md#sym-0a4c732e5f0db3b3165826d945a5c1576601e85c)
- [L831–838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L831-L838) `HRESULT GLLandManClient::Render_EFF ( CLIPVOLUME &CV )` → [`Render_EFF`](../../../symbols/a5.md#sym-a538a48dcb5c518f9de44463151d4767d39a72a1)
- [L840–843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L840-L843) `void GLLandManClient::RenderPickAlpha()` → [`RenderPickAlpha`](../../../symbols/45.md#sym-45a2523644b065a38d69c48a6fe1df87b172166b)
- [L846–1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L846-L1026) `BOOL GLLandManClient::DropItem ( SDROP_CLIENT_ITEM *pItemDrop )` → [`DropItem`](../../../symbols/06.md#sym-064fba9964dc509761edc40dfa22125dd30f94cc)
- [L1028–1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1028-L1093) `BOOL GLLandManClient::DropMoney ( LONGLONG lnAmount, D3DXVECTOR3 vPos, DWORD dwGlobID, float fAge )` → [`DropMoney`](../../../symbols/53.md#sym-5380b0ede73e59f2b4ab410f8f056329ce4085c4)
- [L1095–1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1095-L1129) `BOOL GLLandManClient::CreateAnyPet ( PSDROPPET pDropPet )` → [`CreateAnyPet`](../../../symbols/61.md#sym-6132366fca2c9c7745882bf8a50356d31e938f44)
- [L1131–1152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1131-L1152) `BOOL GLLandManClient::DropPet ( PSDROPPET pDropPet )` → [`DropPet`](../../../symbols/f0.md#sym-f056b7c4aa2b6bcfd24255c23b9395e43bace10f)
- [L1154–1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1154-L1180) `BOOL GLLandManClient::DropOutPet ( DWORD dwGUID )` → [`DropOutPet`](../../../symbols/37.md#sym-37bba5690fcfaa93407ec7b79facb389b91c4cca)
- [L1182–1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1182-L1203) `BOOL GLLandManClient::CreateAnySummon ( PSDROPSUMMON pDropSummon )` → [`CreateAnySummon`](../../../symbols/2b.md#sym-2bde68c9d399a4f930f2e678cb1208f3783353f8)
- [L1205–1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1205-L1226) `BOOL GLLandManClient::DropSummon ( PSDROPSUMMON pDropSummon )` → [`DropSummon`](../../../symbols/85.md#sym-85d70039a110743be6fc0392945c298e27c8ba99)
- [L1228–1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1228-L1254) `BOOL GLLandManClient::DropOutSummon ( DWORD dwGUID )` → [`DropOutSummon`](../../../symbols/31.md#sym-3120eda9af476fc8f2104e056543b4d60a147982)
- [L1256–1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1256-L1307) `BOOL GLLandManClient::DropCrow ( SDROP_CROW *pCrowDrop )` → [`DropCrow`](../../../symbols/6d.md#sym-6d97c900471506bdc559369f1c2ec612dcf265a0)
- [L1309–1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1309-L1342) `BOOL GLLandManClient::DropMaterial ( SDROP_MATERIAL *pCrowDrop )` → [`DropMaterial`](../../../symbols/98.md#sym-9871ce6e3b3f2291378c003d899ece03b8132707)
- [L1344–1391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1344-L1391) `BOOL GLLandManClient::DropChar ( SDROP_CHAR *pCharDrop )` → [`DropChar`](../../../symbols/98.md#sym-983776523773594f9bc1853288e334a78dd9db5d)
- [L1393–1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1393-L1424) `BOOL GLLandManClient::DropOutItem ( DWORD dwGlobID )` → [`DropOutItem`](../../../symbols/26.md#sym-26824d3f9d4ba140144164934f378b51bffd6fae)
- [L1426–1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1426-L1461) `BOOL GLLandManClient::DropOutMoney ( DWORD dwGlobID )` → [`DropOutMoney`](../../../symbols/73.md#sym-735da7648df3a5b77796208fa9be052ea407ca30)
- [L1463–1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1463-L1493) `BOOL GLLandManClient::DropOutCrow ( DWORD dwGlobID )` → [`DropOutCrow`](../../../symbols/b4.md#sym-b48daedc1cc45a85589c2e78d6e7ce69eb3e504c)
- [L1495–1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1495-L1520) `BOOL GLLandManClient::DropOutMaterial ( DWORD dwGlobID )` → [`DropOutMaterial`](../../../symbols/f5.md#sym-f5deadf0324cc307c7e96d173174eebbec3f5b61)
- [L1522–1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1522-L1579) `BOOL GLLandManClient::DropOutChar ( DWORD dwGlobID )` → [`DropOutChar`](../../../symbols/e5.md#sym-e5dff6ba8da1bc8b3a9cddfe8766d5d24f840207)
- [L1581–1587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1581-L1587) `PGLCHARCLIENT GLLandManClient::FindChar ( std::string strName )` → [`FindChar`](../../../symbols/ba.md#sym-baaba205e487f95d97a503bb0f0d90753ee902d3)
- [L1589–1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1589-L1595) `PGLCHARCLIENT GLLandManClient::FindChar ( DWORD dwID )` → [`FindChar`](../../../symbols/ba.md#sym-baaba205e487f95d97a503bb0f0d90753ee902d3)
- [L1597–1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1597-L1629) `WORD GLLandManClient::GetTargetBodyRadius ( const STARGETID &sTargetID )` → [`GetTargetBodyRadius`](../../../symbols/2b.md#sym-2baddcc940f1260f5ce694a9d03e400f5a3d22f4)
- [L1631–1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1631-L1667) `HRESULT GLLandManClient::ClearDropObj ()` → [`ClearDropObj`](../../../symbols/fa.md#sym-fa5601b6fff5b0032fa07624611fb2d98986fc1c)
- [L1669–1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1669-L1681) `void GLLandManClient::DisplayAllUser ()` → [`DisplayAllUser`](../../../symbols/1f.md#sym-1f4cc19cbc794b6d20ecb413fb27e5ed6b6eaf65)
- [L1683–1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1683-L1696) `BOOL GLLandManClient::ChangeCharMap ( char* szOldName, char* szNewName )` → [`ChangeCharMap`](../../../symbols/ed.md#sym-edc6e34bb26962840cc9d0a2a374dab305f92153)
- [L1698–1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L1698-L1713) `BOOL GLLandManClient::ResetClientObjects ()` → [`ResetClientObjects`](../../../symbols/5f.md#sym-5f3df5bc16ef2f8534586ffa40e565ec6732a571)


### GLLandManClient::GLLandManClient — [L23–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L23-L48)

`GLLandManClient::GLLandManClient(void) : m_fAge(0.0f) , m_pd3dDevice(NULL) , m_bPeaceZone(FALSE) , m_bClubBattle(false) , m_bClubBattleHall(false) , m_fCommission(0.0f) , m_bClubDeathMatch(false) , m_bClubDeathMatchHall(false) , m_dwGuidClub(0) , m_dwGuidClubMarkVer(0) , m_bPVPTyrannyMap(false) /*pvp tyranny, Juver, 2017/08/25 */ , m_bPVPSchoolWarsMap(false) /*school wars, Juver, 2018/01/19 */ , m_bPVPCaptureTheFlagMap(false) /*pvp capture the flag, Juver, 2018/01/24 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L41) **binary_expression** `sizeof(PITEMDROP)*MAXITEM`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L41) **call_expression** `SecureZeroMemory( m_ItemArray, sizeof(PITEMDROP)*MAXITEM )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L41) **sizeof_expression** `sizeof(PITEMDROP)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L42) **binary_expression** `sizeof(PMONEYDROP)*MAXMONEY`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L42) **call_expression** `SecureZeroMemory( m_MoneyArray, sizeof(PMONEYDROP)*MAXMONEY )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L42) **sizeof_expression** `sizeof(PMONEYDROP)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L43) **binary_expression** `sizeof(PGLCROWCLIENT)*MAXCROW`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L43) **call_expression** `SecureZeroMemory( m_CROWArray, sizeof(PGLCROWCLIENT)*MAXCROW )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L43) **sizeof_expression** `sizeof(PGLCROWCLIENT)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L44) **binary_expression** `sizeof(PGLMATERIALCLIENT)*MAXCROW`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L44) **call_expression** `SecureZeroMemory( m_MaterialArray, sizeof(PGLMATERIALCLIENT)*MAXCROW )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L44) **sizeof_expression** `sizeof(PGLMATERIALCLIENT)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L46) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L46) **call_expression** `memset( m_szGuidClubName, 0, sizeof(char) * (CHAR_SZNAME) )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L46) **sizeof_expression** `sizeof(char)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L47) **assignment_expression** `m_dwCOUNT = 0`


### GLLandManClient::~GLLandManClient — [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L50-L53)

`GLLandManClient::~GLLandManClient(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L52) **call_expression** `CleanUp ()`


### GLLandManClient::GetInstance — [L55–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L55-L59)

`GLLandManClient& GLLandManClient::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L58) **return_statement** `return Instance;`


### GLLandManClient::LoadFile — [L61–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L61-L97)

`BOOL GLLandManClient::LoadFile ( const char *szFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L63) **call_expression** `GASSERT(szFile)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L64) **call_expression** `GASSERT(m_pd3dDevice)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L65) **init_declarator** `hr = S_OK`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L68) **call_expression** `CleanUp ()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L70) **init_declarator** `bOk(FALSE)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L72) **assignment_expression** `bOk = GLLevelFile::LoadFile ( szFile, FALSE, m_pd3dDevice )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L72) **call_expression** `GLLevelFile::LoadFile ( szFile, FALSE, m_pd3dDevice )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L73) **if_statement** `if ( !bOk )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L73) **return_statement** `return FALSE;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L73) **unary_expression** `!bOk`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L75) **assignment_expression** `bOk = m_LandMan.LoadFile ( m_sLevelHead.m_strWldFile.c_str(), m_pd3dDevice, TRUE )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L75) **call_expression** `m_LandMan.LoadFile ( m_sLevelHead.m_strWldFile.c_str(), m_pd3dDevice, TRUE )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L75) **call_expression** `m_sLevelHead.m_strWldFile.c_str()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L76) **if_statement** `if ( !bOk )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L76) **return_statement** `return FALSE;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L76) **unary_expression** `!bOk`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L78) **binary_expression** `m_LandMan.GetMapID().dwID == 0`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L78) **call_expression** `m_LandMan.GetMapID()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L78) **if_statement** `if( m_LandMan.GetMapID().dwID == 0 )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L80) **call_expression** `m_LandMan.SetMapID( m_sMapID )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L84) **assignment_expression** `m_vMax = D3DXVECTOR3(+10000,0,+10000)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L84) **call_expression** `D3DXVECTOR3(+10000,0,+10000)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L85) **assignment_expression** `m_vMin = D3DXVECTOR3(-10000,0,-10000)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L85) **call_expression** `D3DXVECTOR3(-10000,0,-10000)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L87) **call_expression** `m_LandMan.GetNaviMesh ()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L87) **init_declarator** `* pNaviMesh = m_LandMan.GetNaviMesh ()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L88) **call_expression** `pNaviMesh->GetAABB ( m_vMax, m_vMin )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L88) **if_statement** `if ( pNaviMesh )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L90) **assignment_expression** `hr = m_LandTree.SetState ( m_vMax.x, m_vMax.z, m_vMin.x, m_vMin.z, m_sLevelHead.m_eDivision )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L90) **call_expression** `m_LandTree.SetState ( m_vMax.x, m_vMax.z, m_vMin.x, m_vMin.z, m_sLevelHead.m_eDivision )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L91) **call_expression** `FAILED(hr)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L91) **if_statement** `if ( FAILED(hr) )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L91) **return_statement** `return hr;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L93) **assignment_expression** `hr = m_LandTree.MakeTree ()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L93) **call_expression** `m_LandTree.MakeTree ()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L94) **call_expression** `FAILED(hr)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L94) **if_statement** `if ( FAILED(hr) )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L94) **return_statement** `return hr;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L96) **return_statement** `return TRUE;`


### GLLandManClient::Create — [L99–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L99-L173)

`HRESULT GLLandManClient::Create ( const char* szSetFileName, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 &vBasicPos, SNATIVEID* pMapID, BOOL bPeaceZone )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L101) **call_expression** `GASSERT(szSetFileName)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L102) **call_expression** `GASSERT(pd3dDevice)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L103) **init_declarator** `hr = S_OK`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L105) **assignment_expression** `m_pd3dDevice = pd3dDevice`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L108) **call_expression** `CleanUp ()`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L110) **assignment_expression** `m_strFileName = szSetFileName`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L114) **binary_expression** `bPeaceZone!=FALSE`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L114) **call_expression** `SetMapID ( *pMapID, bPeaceZone!=FALSE )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L114) **if_statement** `if ( pMapID )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L118) **assignment_expression** `hr = LoadFile ( szSetFileName )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L118) **call_expression** `LoadFile ( szSetFileName )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L119) **call_expression** `FAILED(hr)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L119) **if_statement** `if ( FAILED(hr) )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L119) **return_statement** `return hr;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L121) **call_expression** `GLGaeaClient::GetInstance()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L121) **call_expression** `GLGaeaClient::GetInstance().FindMapNode ( m_sMapID )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L121) **init_declarator** `* pMapNode = GLGaeaClient::GetInstance().FindMapNode ( m_sMapID )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L122) **if_statement** `if ( pMapNode )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L124) **call_expression** `m_LandMan.SetBgmFile ( pMapNode->strBGM.c_str() )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L124) **call_expression** `pMapNode->strBGM.c_str()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L125) **call_expression** `SetClubBattleZone( pMapNode->bClubBattleZone )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L132) **call_expression** `m_LandMan.LoadBasicPos ( m_pd3dDevice, vBasicPos )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L134) **assignment_expression** `m_bPeaceZone = bPeaceZone`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L138) **call_expression** `m_MobSchMan.GetMobDesc()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L138) **init_declarator** `& setMobDesc = m_MobSchMan.GetMobDesc()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L139) **call_expression** `setMobDesc.begin()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L139) **init_declarator** `iter = setMobDesc.begin()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L140) **call_expression** `setMobDesc.end()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L140) **init_declarator** `iter_end = setMobDesc.end()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L142) **binary_expression** `iter!=iter_end`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L142) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L142) **update_expression** `++iter`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L144) **assignment_expression** `sMobID.dwID = (*iter)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L147) **call_expression** `GLCrowDataMan::GetInstance()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L147) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( sMobID )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L147) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( sMobID )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L148) **if_statement** `if( !pCrowData )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L148) **unary_expression** `!pCrowData`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L150) **call_expression** `CDebugSet::ToLogFile ( "<string>", sMobID.wMainID, sMobID.wSubID )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L153) **if_statement** `if ( pCrowData )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L155) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L155) **call_expression** `DxSkinCharDataContainer::GetInstance().LoadData ( pCrowData->GetSkinObjFile(), m_pd3dDevice, FALSE )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L155) **call_expression** `pCrowData->GetSkinObjFile()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L155) **init_declarator** `* pCharData = DxSkinCharDataContainer::GetInstance().LoadData ( pCrowData->GetSkinObjFile(), m_pd3dDevice, FALSE )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L156) **if_statement** `if( !pCharData )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L156) **unary_expression** `!pCharData`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L158) **call_expression** `pCrowData->GetSkinObjFile()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L158) **call_expression** `strlen( pCrowData->GetSkinObjFile() )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L158) **if_statement** `if( strlen( pCrowData->GetSkinObjFile() ) )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L160) **call_expression** `CDebugSet::ToLogFile ( "<string>", pCrowData->GetSkinObjFile() )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L160) **call_expression** `pCrowData->GetSkinObjFile()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L166) **assignment_expression** `hr = InitDeviceObjects ( m_pd3dDevice )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L166) **call_expression** `InitDeviceObjects ( m_pd3dDevice )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L167) **call_expression** `FAILED(hr)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L167) **if_statement** `if ( FAILED(hr) )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L167) **return_statement** `return hr;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L169) **assignment_expression** `hr = RestoreDeviceObjects ()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L169) **call_expression** `RestoreDeviceObjects ()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L170) **call_expression** `FAILED(hr)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L170) **if_statement** `if ( FAILED(hr) )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L170) **return_statement** `return hr;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L172) **return_statement** `return S_OK;`


### GLLandManClient::CleanUp — [L175–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L175-L210)

`void GLLandManClient::CleanUp ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L177) **init_declarator** `i=0`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L179) **assignment_expression** `i=0`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L179) **binary_expression** `i<MAXITEM`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L179) **call_expression** `DropOutItem (i)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L179) **for_statement** `for ( i=0; i<MAXITEM; i++ )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L179) **update_expression** `i++`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L180) **assignment_expression** `i=0`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L180) **binary_expression** `i<MAXMONEY`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L180) **call_expression** `DropOutMoney (i)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L180) **for_statement** `for ( i=0; i<MAXMONEY; i++ )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L180) **update_expression** `i++`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L181) **assignment_expression** `i=0`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L181) **binary_expression** `i<MAXCROW`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L181) **call_expression** `DropOutCrow (i)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L181) **for_statement** `for ( i=0; i<MAXCROW; i++ )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L181) **update_expression** `i++`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L182) **assignment_expression** `i=0`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L182) **binary_expression** `i<MAXCROW`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L182) **call_expression** `DropOutMaterial(i)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L182) **for_statement** `for ( i=0; i<MAXCROW; ++i )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L182) **update_expression** `++i`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L185) **call_expression** `m_PCArray.empty()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L185) **if_statement** `if ( !m_PCArray.empty() )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L185) **unary_expression** `!m_PCArray.empty()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L187) **call_expression** `m_PCArray.end()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L187) **init_declarator** `iter_end = (--m_PCArray.end())`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L187) **update_expression** `--m_PCArray.end()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L188) **init_declarator** `dwEndID = (*iter_end).first`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L189) **assignment_expression** `i=0`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L189) **binary_expression** `dwEndID+1`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L189) **binary_expression** `i<dwEndID+1`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L189) **call_expression** `DropOutChar (i)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L189) **for_statement** `for ( i=0; i<dwEndID+1; ++i )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L189) **update_expression** `++i`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L192) **call_expression** `m_PETArray.empty()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L192) **if_statement** `if ( !m_PETArray.empty() )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L192) **unary_expression** `!m_PETArray.empty()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L194) **call_expression** `m_PETArray.end()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L194) **init_declarator** `iter_end = (--m_PETArray.end())`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L194) **update_expression** `--m_PETArray.end()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L195) **init_declarator** `dwEndID = (*iter_end).first`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L196) **assignment_expression** `i=0`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L196) **binary_expression** `dwEndID+1`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L196) **binary_expression** `i<dwEndID+1`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L196) **call_expression** `DropOutPet (i)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L196) **for_statement** `for ( i=0; i<dwEndID+1; ++i )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L196) **update_expression** `++i`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L199) **call_expression** `m_SummonArray.empty()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L199) **if_statement** `if ( !m_SummonArray.empty() )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L199) **unary_expression** `!m_SummonArray.empty()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L201) **call_expression** `m_SummonArray.end()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L201) **init_declarator** `iter_end = (--m_SummonArray.end())`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L201) **update_expression** `--m_SummonArray.end()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L202) **init_declarator** `dwEndID = (*iter_end).first`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L203) **assignment_expression** `i=0`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L203) **binary_expression** `dwEndID+1`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L203) **binary_expression** `i<dwEndID+1`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L203) **call_expression** `DropOutSummon (i)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L203) **for_statement** `for ( i=0; i<dwEndID+1; ++i )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L203) **update_expression** `++i`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L206) **call_expression** `InvalidateDeviceObjects ()`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L207) **call_expression** `DeleteDeviceObjects ()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L209) **call_expression** `m_LandMan.CleanUp ()`


### GLLandManClient::ActiveMap — [L212–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L212-L215)

`HRESULT GLLandManClient::ActiveMap ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L214) **call_expression** `m_LandMan.ActiveMap()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L214) **return_statement** `return m_LandMan.ActiveMap();`


### GLLandManClient::SETITEM_PICKDELAY — [L217–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L217-L221)

`void GLLandManClient::SETITEM_PICKDELAY ( DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L219) **call_expression** `GetItem ( dwGlobID )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L219) **init_declarator** `pItem = GetItem ( dwGlobID )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L220) **assignment_expression** `pItem->fNextMsgDelay = GLCONST_CHAR::fFIELD_NEXTPICK`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L220) **if_statement** `if ( pItem )`


### GLLandManClient::SETMONEY_PICKDELAY — [L223–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L223-L227)

`void GLLandManClient::SETMONEY_PICKDELAY ( DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L225) **call_expression** `GetMoney ( dwGlobID )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L225) **init_declarator** `pMoney = GetMoney ( dwGlobID )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L226) **assignment_expression** `pMoney->fNextMsgDelay = GLCONST_CHAR::fFIELD_NEXTPICK`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L226) **if_statement** `if ( pMoney )`


### GLLandManClient::ISITEM_PICKDELAY — [L229–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L229-L234)

`BOOL GLLandManClient::ISITEM_PICKDELAY ( DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L233) **return_statement** `return FALSE;`


### GLLandManClient::ISMONEY_PICKDELAY — [L236–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L236-L241)

`BOOL GLLandManClient::ISMONEY_PICKDELAY ( DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L240) **return_statement** `return FALSE;`


### GLLandManClient::InitDeviceObjects — [L243–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L243-L251)

`HRESULT GLLandManClient::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L245) **assignment_expression** `m_pd3dDevice = pd3dDevice`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L246) **call_expression** `m_LandMan.InitDeviceObjects ( m_pd3dDevice )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L248) **call_expression** `GLLevelFile::InitDeviceObjects ( m_pd3dDevice )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L250) **return_statement** `return S_OK;`


### GLLandManClient::RestoreDeviceObjects — [L253–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L253-L304)

`HRESULT GLLandManClient::RestoreDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L255) **call_expression** `m_LandMan.RestoreDeviceObjects ( m_pd3dDevice )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L256) **call_expression** `GLLevelFile::RestoreDeviceObjects ( m_pd3dDevice )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L258) **init_declarator** `*pCharCur = m_GlobPCList.m_pHead`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L259) **assignment_expression** `pCharCur = pCharCur->pNext`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L259) **for_statement** `for ( ; pCharCur; pCharCur = pCharCur->pNext )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L261) **init_declarator** `pChar = pCharCur->Data`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L262) **continue_statement** `continue;`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L262) **if_statement** `if( !pChar )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L262) **unary_expression** `!pChar`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L264) **call_expression** `pChar->RestoreDeviceObjects ( m_pd3dDevice )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L267) **init_declarator** `*pCrowCur = m_GlobCROWList.m_pHead`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L268) **assignment_expression** `pCrowCur = pCrowCur->pNext`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L268) **for_statement** `for ( ; pCrowCur; pCrowCur = pCrowCur->pNext )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L270) **init_declarator** `pCrow = pCrowCur->Data`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L271) **continue_statement** `continue;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L271) **if_statement** `if( !pCrow )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L271) **unary_expression** `!pCrow`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L273) **call_expression** `pCrow->RestoreDeviceObjects ( m_pd3dDevice )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L276) **init_declarator** `* pMaterialCur = m_GlobMaterialList.m_pHead`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L277) **assignment_expression** `pMaterialCur = pMaterialCur->pNext`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L277) **for_statement** `for ( ; pMaterialCur; pMaterialCur = pMaterialCur->pNext )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L279) **init_declarator** `pMaterial = pMaterialCur->Data`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L280) **continue_statement** `continue;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L280) **if_statement** `if( !pMaterial )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L280) **unary_expression** `!pMaterial`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L282) **call_expression** `pMaterial->RestoreDeviceObjects ( m_pd3dDevice )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L285) **init_declarator** `*pPetCur = m_GlobAnyPetList.m_pHead`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L286) **assignment_expression** `pPetCur = pPetCur->pNext`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L286) **for_statement** `for ( ; pPetCur; pPetCur = pPetCur->pNext )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L288) **init_declarator** `pAnypet = pPetCur->Data`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L289) **continue_statement** `continue;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L289) **if_statement** `if( !pAnypet )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L289) **unary_expression** `!pAnypet`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L291) **call_expression** `pAnypet->RestoreDeviceObjects ( m_pd3dDevice )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L294) **init_declarator** `*pSummonCur = m_GlobAnySummonList.m_pHead`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L295) **assignment_expression** `pSummonCur = pSummonCur->pNext`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L295) **for_statement** `for ( ; pSummonCur; pSummonCur = pSummonCur->pNext )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L297) **init_declarator** `pAnySummon = pSummonCur->Data`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L298) **continue_statement** `continue;`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L298) **if_statement** `if( !pAnySummon )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L298) **unary_expression** `!pAnySummon`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L300) **call_expression** `pAnySummon->RestoreDeviceObjects ( m_pd3dDevice )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L303) **return_statement** `return S_OK;`


### GLLandManClient::InvalidateDeviceObjects — [L306–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L306-L357)

`HRESULT GLLandManClient::InvalidateDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L308) **call_expression** `m_LandMan.InvalidateDeviceObjects ()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L309) **call_expression** `GLLevelFile::InvalidateDeviceObjects ()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L311) **init_declarator** `*pCharCur = m_GlobPCList.m_pHead`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L312) **assignment_expression** `pCharCur = pCharCur->pNext`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L312) **for_statement** `for ( ; pCharCur; pCharCur = pCharCur->pNext )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L314) **init_declarator** `pChar = pCharCur->Data`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L315) **continue_statement** `continue;`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L315) **if_statement** `if( !pChar )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L315) **unary_expression** `!pChar`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L317) **call_expression** `pChar->InvalidateDeviceObjects ()`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L320) **init_declarator** `*pCrowCur = m_GlobCROWList.m_pHead`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L321) **assignment_expression** `pCrowCur = pCrowCur->pNext`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L321) **for_statement** `for ( ; pCrowCur; pCrowCur = pCrowCur->pNext )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L323) **init_declarator** `pCrow = pCrowCur->Data`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L324) **continue_statement** `continue;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L324) **if_statement** `if( !pCrow )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L324) **unary_expression** `!pCrow`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L326) **call_expression** `pCrow->InvalidateDeviceObjects ()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L329) **init_declarator** `*pMaterialCur = m_GlobMaterialList.m_pHead`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L330) **assignment_expression** `pMaterialCur = pMaterialCur->pNext`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L330) **for_statement** `for ( ; pMaterialCur; pMaterialCur = pMaterialCur->pNext )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L332) **init_declarator** `pMaterial = pMaterialCur->Data`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L333) **continue_statement** `continue;`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L333) **if_statement** `if( !pMaterial )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L333) **unary_expression** `!pMaterial`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L335) **call_expression** `pMaterial->InvalidateDeviceObjects ()`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L338) **init_declarator** `*pPetCur = m_GlobAnyPetList.m_pHead`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L339) **assignment_expression** `pPetCur = pPetCur->pNext`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L339) **for_statement** `for ( ; pPetCur; pPetCur = pPetCur->pNext )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L341) **init_declarator** `pAnypet = pPetCur->Data`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L342) **continue_statement** `continue;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L342) **if_statement** `if( !pAnypet )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L342) **unary_expression** `!pAnypet`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L344) **call_expression** `pAnypet->InvalidateDeviceObjects ()`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L347) **init_declarator** `*pSummonCur = m_GlobAnySummonList.m_pHead`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L348) **assignment_expression** `pSummonCur = pSummonCur->pNext`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L348) **for_statement** `for ( ; pSummonCur; pSummonCur = pSummonCur->pNext )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L350) **init_declarator** `pAnySummon = pSummonCur->Data`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L351) **continue_statement** `continue;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L351) **if_statement** `if( !pAnySummon )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L351) **unary_expression** `!pAnySummon`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L353) **call_expression** `pAnySummon->InvalidateDeviceObjects ()`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L356) **return_statement** `return S_OK;`


### GLLandManClient::DeleteDeviceObjects — [L359–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L359-L367)

`HRESULT GLLandManClient::DeleteDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L361) **call_expression** `LANDMARK::vecLANDMARK_DISP.clear()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L362) **call_expression** `ClearDropObj ()`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L363) **call_expression** `m_LandMan.DeleteDeviceObjects ()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L364) **call_expression** `GLLevelFile::DeleteDeviceObjects ()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L366) **return_statement** `return S_OK;`


### GLLandManClient::ClientUpdate — [L370–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L370-L389)

`HRESULT GLLandManClient::ClientUpdate(D3DXVECTOR3 myPos, D3DXVECTOR3 myDir,DWORD myPassenger,DWORD myID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L372) **call_expression** `GLGaeaClient::GetInstance()`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L372) **call_expression** `GLGaeaClient::GetInstance().GetChar( myPassenger )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L372) **init_declarator** `pChar = GLGaeaClient::GetInstance().GetChar( myPassenger )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L373) **if_statement** `if( !pChar )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L373) **return_statement** `return S_FALSE;`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L373) **unary_expression** `!pChar`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L375) **call_expression** `GLGaeaClient::GetInstance()`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L375) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L375) **init_declarator** `* pCharacter = GLGaeaClient::GetInstance().GetCharacter()`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L376) **if_statement** `if ( pCharacter )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L378) **binary_expression** `pChar->m_sVehicle.m_dwDriverID == myID`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L378) **if_statement** `if ( pChar->m_sVehicle.m_dwDriverID == myID )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L380) **call_expression** `pChar->SetPosition( pCharacter->GetPosition() )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L380) **call_expression** `pCharacter->GetPosition()`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L381) **call_expression** `pChar->SetDirection ( myPos )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L382) **binary_expression** `pCharacter->GetACTION() != GLAT_DIE`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L382) **binary_expression** `pCharacter->GetACTION() != GLAT_FALLING`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L382) **binary_expression** `pCharacter->GetACTION() != GLAT_FALLING && pCharacter->GetACTION() != GLAT_DIE`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L382) **call_expression** `pCharacter->GetACTION()`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L382) **if_statement** `if ( pCharacter->GetACTION() != GLAT_FALLING && pCharacter->GetACTION() != GLAT_DIE )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L383) **call_expression** `pChar->SetACTION(pCharacter->GetACTION())`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L383) **call_expression** `pCharacter->GetACTION()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L385) **return_statement** `return S_OK;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L388) **return_statement** `return S_FALSE;`


### GLLandManClient::ClientUpdate — [L391–416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L391-L416)

`HRESULT GLLandManClient::ClientUpdate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L393) **init_declarator** `*pCharCur = m_GlobPCList.m_pHead`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L394) **assignment_expression** `pCharCur = pCharCur->pNext`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L394) **for_statement** `for ( ; pCharCur; pCharCur = pCharCur->pNext )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L396) **init_declarator** `pChar = pCharCur->Data`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L397) **continue_statement** `continue;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L397) **if_statement** `if( !pChar )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L397) **unary_expression** `!pChar`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L399) **if_statement** `if ( pChar->m_bPassenger )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L401) **binary_expression** `pChar->m_sVehicle.m_dwDriverID != 0`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L401) **if_statement** `if ( pChar->m_sVehicle.m_dwDriverID != 0 )`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L403) **call_expression** `GLGaeaClient::GetInstance()`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L403) **call_expression** `GLGaeaClient::GetInstance().GetChar( pChar->m_sVehicle.m_dwDriverID )`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L403) **init_declarator** `pCharDriver = GLGaeaClient::GetInstance().GetChar( pChar->m_sVehicle.m_dwDriverID )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L404) **continue_statement** `continue;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L404) **if_statement** `if( !pCharDriver )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L404) **unary_expression** `!pCharDriver`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L405) **binary_expression** `pCharDriver->GetPosition() == pChar->GetPosition()`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L405) **call_expression** `pChar->GetPosition()`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L405) **call_expression** `pCharDriver->GetPosition()`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L405) **continue_statement** `continue;`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L405) **if_statement** `if ( pCharDriver->GetPosition() == pChar->GetPosition() )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L406) **call_expression** `pChar->SetDirection( pCharDriver->GetPosition() )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L406) **call_expression** `pCharDriver->GetPosition()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L407) **binary_expression** `pChar->GetACTION() != GLAT_DIE`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L407) **binary_expression** `pChar->GetACTION() != GLAT_FALLING`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L407) **binary_expression** `pChar->GetACTION() != GLAT_FALLING && pChar->GetACTION() != GLAT_DIE`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L407) **call_expression** `pChar->GetACTION()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L407) **if_statement** `if ( pChar->GetACTION() != GLAT_FALLING && pChar->GetACTION() != GLAT_DIE )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L408) **call_expression** `pChar->SetACTION(pCharDriver->GetACTION())`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L408) **call_expression** `pCharDriver->GetACTION()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L410) **return_statement** `return S_OK;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L415) **return_statement** `return S_FALSE;`


### GLLandManClient::FrameMove — [L418–524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L418-L524)

`HRESULT GLLandManClient::FrameMove ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L420) **assignment_expression** `m_fAge += fElapsedTime`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L422) **call_expression** `PROFILE_BEGIN("<string>")`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L423) **call_expression** `m_LandMan.FrameMove ( fTime, fElapsedTime )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L424) **call_expression** `PROFILE_END("<string>")`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L426) **call_expression** `GLLevelFile::FrameMove ( fTime, fElapsedTime )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L428) **call_expression** `PROFILE_BEGIN("<string>")`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L429) **init_declarator** `*pCharCur = m_GlobPCList.m_pHead`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L430) **assignment_expression** `pCharCur = pCharCur->pNext`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L430) **for_statement** `for ( ; pCharCur; pCharCur = pCharCur->pNext )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L432) **init_declarator** `pChar = pCharCur->Data`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L433) **continue_statement** `continue;`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L433) **if_statement** `if( !pChar )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L433) **unary_expression** `!pChar`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L435) **call_expression** `pChar->FrameMove ( fTime, fElapsedTime )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L437) **call_expression** `PROFILE_END("<string>")`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L441) **call_expression** `PROFILE_BEGIN("<string>")`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L442) **init_declarator** `*pPetCur = m_GlobAnyPetList.m_pHead`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L443) **assignment_expression** `pPetCur = pPetCur->pNext`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L443) **for_statement** `for ( ; pPetCur; pPetCur = pPetCur->pNext )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L445) **init_declarator** `pAnypet = pPetCur->Data`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L446) **continue_statement** `continue;`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L446) **if_statement** `if( !pAnypet )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L446) **unary_expression** `!pAnypet`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L448) **call_expression** `pAnypet->FrameMove ( fTime, fElapsedTime )`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L450) **call_expression** `PROFILE_END("<string>")`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L454) **call_expression** `PROFILE_BEGIN("<string>")`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L455) **init_declarator** `*pSummonCur = m_GlobAnySummonList.m_pHead`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L456) **assignment_expression** `pSummonCur = pSummonCur->pNext`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L456) **for_statement** `for ( ; pSummonCur; pSummonCur = pSummonCur->pNext )`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L458) **init_declarator** `pAnySummon = pSummonCur->Data`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L459) **continue_statement** `continue;`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L459) **if_statement** `if( !pAnySummon )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L459) **unary_expression** `!pAnySummon`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L461) **call_expression** `pAnySummon->FrameMove ( fTime, fElapsedTime )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L463) **call_expression** `PROFILE_END("<string>")`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L465) **call_expression** `PROFILE_BEGIN("<string>")`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L466) **init_declarator** `*pCrowCur = m_GlobCROWList.m_pHead`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L467) **assignment_expression** `pCrowCur = pCrowCur->pNext`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L467) **for_statement** `for ( ; pCrowCur; pCrowCur = pCrowCur->pNext )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L469) **init_declarator** `pCrow = pCrowCur->Data`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L470) **continue_statement** `continue;`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L470) **if_statement** `if( !pCrow )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L470) **unary_expression** `!pCrow`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L472) **call_expression** `pCrow->FrameMove ( fTime, fElapsedTime )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L474) **call_expression** `PROFILE_END("<string>")`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L476) **call_expression** `PROFILE_BEGIN("<string>")`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L477) **init_declarator** `*pMaterialCur = m_GlobMaterialList.m_pHead`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L478) **assignment_expression** `pMaterialCur = pMaterialCur->pNext`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L478) **for_statement** `for ( ; pMaterialCur; pMaterialCur = pMaterialCur->pNext )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L480) **init_declarator** `pMaterial = pMaterialCur->Data`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L481) **continue_statement** `continue;`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L481) **if_statement** `if( !pMaterial )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L481) **unary_expression** `!pMaterial`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L483) **call_expression** `pMaterial->FrameMove ( fTime, fElapsedTime )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L485) **call_expression** `PROFILE_END("<string>")`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L487) **init_declarator** `* pCurItem = m_GlobItemList.m_pHead`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L488) **assignment_expression** `pCurItem = pCurItem->pNext`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L488) **for_statement** `for ( ; pCurItem; pCurItem = pCurItem->pNext )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L490) **init_declarator** `pItemDrop = pCurItem->Data`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L491) **continue_statement** `continue;`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L491) **if_statement** `if( !pItemDrop )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L491) **unary_expression** `!pItemDrop`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L493) **init_declarator** `sItemDrop = *pItemDrop`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L494) **assignment_expression** `sItemDrop.fNextMsgDelay -= fElapsedTime`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L494) **binary_expression** `sItemDrop.fNextMsgDelay > 0.0f`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L494) **if_statement** `if ( sItemDrop.fNextMsgDelay > 0.0f )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L496) **if_statement** `if ( RANPARAM::bMineEffect )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L498) **init_declarator** `sTARID ( CROW_ITEM, sItemDrop.dwGlobID, sItemDrop.vPos )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L499) **call_expression** `DxEffExtra::GetInstance()`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L499) **call_expression** `DxEffExtra::GetInstance().FindPassiveEffect( GLCONST_CHAR::strMINE_EFFECT.c_str(), sTARID )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L499) **call_expression** `GLCONST_CHAR::strMINE_EFFECT.c_str()`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L499) **init_declarator** `bExisting = DxEffExtra::GetInstance().FindPassiveEffect( GLCONST_CHAR::strMINE_EFFECT.c_str(), sTARID )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L500) **if_statement** `if ( !bExisting )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L500) **unary_expression** `!bExisting`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L501) **call_expression** `DxEffExtra::GetInstance()`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L501) **call_expression** `DxEffExtra::GetInstance().PassiveEffect ( GLCONST_CHAR::strMINE_EFFECT.c_str(), sItemDrop.matWld, sTARID )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L501) **call_expression** `GLCONST_CHAR::strMINE_EFFECT.c_str()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L505) **init_declarator** `* pCurMoney = m_GlobMoneyList.m_pHead`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L506) **assignment_expression** `pCurMoney = pCurMoney->pNext`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L506) **for_statement** `for ( ; pCurMoney; pCurMoney = pCurMoney->pNext )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L508) **init_declarator** `pMoneyDrop = pCurMoney->Data`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L509) **continue_statement** `continue;`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L509) **if_statement** `if( !pMoneyDrop )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L509) **unary_expression** `!pMoneyDrop`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L511) **init_declarator** `&sMoneyDrop = *pMoneyDrop`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L512) **assignment_expression** `sMoneyDrop.fNextMsgDelay -= fElapsedTime`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L512) **binary_expression** `sMoneyDrop.fNextMsgDelay > 0.0f`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L512) **if_statement** `if ( sMoneyDrop.fNextMsgDelay > 0.0f )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L514) **if_statement** `if ( RANPARAM::bMineEffect )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L516) **init_declarator** `sTARID ( CROW_MONEY, sMoneyDrop.dwGlobID, sMoneyDrop.vPos )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L517) **call_expression** `DxEffExtra::GetInstance()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L517) **call_expression** `DxEffExtra::GetInstance().FindPassiveEffect( GLCONST_CHAR::strMINE_EFFECT.c_str(), sTARID )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L517) **call_expression** `GLCONST_CHAR::strMINE_EFFECT.c_str()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L517) **init_declarator** `bExisting = DxEffExtra::GetInstance().FindPassiveEffect( GLCONST_CHAR::strMINE_EFFECT.c_str(), sTARID )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L518) **if_statement** `if ( !bExisting )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L518) **unary_expression** `!bExisting`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L519) **call_expression** `DxEffExtra::GetInstance()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L519) **call_expression** `DxEffExtra::GetInstance().PassiveEffect ( GLCONST_CHAR::strMINE_EFFECT.c_str(), sMoneyDrop.matWld, sTARID )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L519) **call_expression** `GLCONST_CHAR::strMINE_EFFECT.c_str()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L523) **return_statement** `return S_OK;`


### GLLandManClient::Render — [L526–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L526-L534)

`HRESULT GLLandManClient::Render ( CLIPVOLUME &CV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L528) **call_expression** `m_LandMan.Render ( m_pd3dDevice, CV )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L530) **call_expression** `LANDMARK::vecLANDMARK_DISP.clear()`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L531) **call_expression** `GLLevelFile::Render ( NULL, CV )`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L533) **return_statement** `return S_OK;`


### GLLandManClient::Render_MobItem — [L536–829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L536-L829)

`HRESULT GLLandManClient::Render_MobItem ( CLIPVOLUME &CV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L538) **update_expression** `++m_dwCOUNT`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L540) **init_declarator** `bCOLL(FALSE)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L542) **init_declarator** `vPOS(0.f,0.f,0.f)`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L544) **call_expression** `GLGaeaClient::GetInstance()`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L544) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L544) **init_declarator** `&cMYCHAR = *GLGaeaClient::GetInstance().GetCharacter()`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L545) **call_expression** `DxViewPort::GetInstance()`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L545) **call_expression** `DxViewPort::GetInstance().GetFromPt()`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L545) **init_declarator** `vCAMERPOS = DxViewPort::GetInstance().GetFromPt()`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L546) **call_expression** `CInnerInterface::GetInstance()`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L546) **call_expression** `CInnerInterface::GetInstance().GetDispName()`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L546) **init_declarator** `*pDISP_NAME_MAN = CInnerInterface::GetInstance().GetDispName()`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L547) **call_expression** `pDISP_NAME_MAN->SET_COUNT ( m_dwCOUNT )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L547) **if_statement** `if ( pDISP_NAME_MAN )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L552) **call_expression** `sDISP_NAME.INIT ( &cMYCHAR )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L553) **call_expression** `sDISP_NAME.SETTYPEFLAG ( &cMYCHAR )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L554) **call_expression** `pDISP_NAME_MAN->ADD_DISP_NAME ( sDISP_NAME )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L554) **if_statement** `if ( pDISP_NAME_MAN )`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L556) **if_statement** `if ( cMYCHAR.m_bItemShopOpen )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L558) **call_expression** `CInnerInterface::GetInstance()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L558) **call_expression** `CInnerInterface::GetInstance().GetItemShopIconMan()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L558) **init_declarator** `* pShopIconMan = CInnerInterface::GetInstance().GetItemShopIconMan()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L559) **call_expression** `pShopIconMan->SetRender( cMYCHAR.m_dwGaeaID )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L559) **if_statement** `if ( pShopIconMan )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L564) **call_expression** `GLGaeaClient::GetInstance()`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L564) **call_expression** `GLGaeaClient::GetInstance().GetPetClient ()`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L564) **init_declarator** `* pMYPET = GLGaeaClient::GetInstance().GetPetClient ()`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L565) **call_expression** `pMYPET->IsVALID ()`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L565) **if_statement** `if ( pMYPET->IsVALID () )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L567) **call_expression** `COLLISION::IsCollisionVolume( CV,pMYPET->m_vMax,pMYPET->m_vMin )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L567) **if_statement** `if ( COLLISION::IsCollisionVolume( CV,pMYPET->m_vMax,pMYPET->m_vMin ) )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L569) **assignment_expression** `vPOS = pMYPET->GetPosition()`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L569) **call_expression** `pMYPET->GetPosition()`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L570) **assignment_expression** `vPOS.y += 8.0f`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L571) **call_expression** `m_LandMan.IsCollision ( vCAMERPOS, vPOS, vCOLL, bCOLL, pDxFrame, FALSE )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L572) **if_statement** `if ( !bCOLL )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L572) **unary_expression** `!bCOLL`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L575) **call_expression** `sDISP_MYPETNAME.INIT ( pMYPET )`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L576) **call_expression** `sDISP_MYPETNAME.SETTYPEFLAG ( &cMYCHAR, pMYPET )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L577) **call_expression** `cMYCHAR.GetName()`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L577) **call_expression** `pDISP_NAME_MAN->ADD_DISP_NAME ( sDISP_MYPETNAME, cMYCHAR.GetName() )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L577) **if_statement** `if ( pDISP_NAME_MAN )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L584) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L584) **for_statement** `for( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L584) **init_declarator** `i=0`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L584) **update_expression** `++i`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L586) **call_expression** `GLGaeaClient::GetInstance()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L586) **init_declarator** `* pMYSummon = &GLGaeaClient::GetInstance().m_Summon[i]`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L587) **binary_expression** `pMYSummon->IsVALID () && !pMYSummon->IsSTATE( EM_SUMMONACT_WAITING )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L587) **call_expression** `pMYSummon->IsSTATE( EM_SUMMONACT_WAITING )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L587) **call_expression** `pMYSummon->IsVALID ()`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L587) **if_statement** `if ( pMYSummon->IsVALID () && !pMYSummon->IsSTATE( EM_SUMMONACT_WAITING ) )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L587) **unary_expression** `!pMYSummon->IsSTATE( EM_SUMMONACT_WAITING )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L589) **call_expression** `COLLISION::IsCollisionVolume( CV,pMYSummon->m_vMax,pMYSummon->m_vMin )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L589) **if_statement** `if ( COLLISION::IsCollisionVolume( CV,pMYSummon->m_vMax,pMYSummon->m_vMin ) )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L591) **assignment_expression** `vPOS = pMYSummon->GetPosition()`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L591) **call_expression** `pMYSummon->GetPosition()`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L592) **assignment_expression** `vPOS.y += 8.0f`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L593) **call_expression** `m_LandMan.IsCollision ( vCAMERPOS, vPOS, vCOLL, bCOLL, pDxFrame, FALSE )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L594) **if_statement** `if ( !bCOLL )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L594) **unary_expression** `!bCOLL`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L597) **call_expression** `sDISP_MYSummonNAME.INIT ( pMYSummon )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L598) **call_expression** `sDISP_MYSummonNAME.SETTYPEFLAG ( &cMYCHAR, pMYSummon )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L599) **call_expression** `cMYCHAR.GetName()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L599) **call_expression** `pDISP_NAME_MAN->ADD_DISP_NAME ( sDISP_MYSummonNAME, cMYCHAR.GetName() )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L599) **if_statement** `if ( pDISP_NAME_MAN )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L606) **init_declarator** `*pCharCur = m_GlobPCList.m_pHead`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L607) **assignment_expression** `pCharCur = pCharCur->pNext`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L607) **for_statement** `for ( ; pCharCur; pCharCur = pCharCur->pNext )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L609) **init_declarator** `pChar = pCharCur->Data`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L610) **continue_statement** `continue;`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L610) **if_statement** `if( !pChar )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L610) **unary_expression** `!pChar`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L612) **binary_expression** `!GLCONST_CHAR::bBATTLEROYAL \|\| !pChar->IsDie()`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L612) **call_expression** `pChar->IsDie()`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L612) **if_statement** `if( !GLCONST_CHAR::bBATTLEROYAL \|\| !pChar->IsDie() )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L612) **unary_expression** `!GLCONST_CHAR::bBATTLEROYAL`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L612) **unary_expression** `!pChar->IsDie()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L614) **binary_expression** `pChar->IsVisibleDetect() && COLLISION::IsCollisionVolume(CV,pChar->m_vMax,pChar->m_vMin)`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L614) **call_expression** `COLLISION::IsCollisionVolume(CV,pChar->m_vMax,pChar->m_vMin)`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L614) **call_expression** `pChar->IsVisibleDetect()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L614) **if_statement** `if ( pChar->IsVisibleDetect() && COLLISION::IsCollisionVolume(CV,pChar->m_vMax,pChar->m_vMin) )`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L616) **assignment_expression** `vPOS = pChar->GetPosition()`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L616) **call_expression** `pChar->GetPosition()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L617) **assignment_expression** `vPOS.y += 8.0f`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L619) **call_expression** `m_LandMan.IsCollision ( vCAMERPOS, vPOS, vCOLL, bCOLL, pDxFrame, FALSE )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L620) **if_statement** `if ( !bCOLL )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L620) **unary_expression** `!bCOLL`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L623) **call_expression** `sDISP_NAME.INIT ( pChar )`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L624) **call_expression** `sDISP_NAME.SETTYPEFLAG ( &cMYCHAR, pChar )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L625) **call_expression** `pDISP_NAME_MAN->ADD_DISP_NAME ( sDISP_NAME )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L625) **if_statement** `if ( pDISP_NAME_MAN )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L627) **if_statement** `if ( pChar->m_bItemShopOpen )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L629) **call_expression** `CInnerInterface::GetInstance()`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L629) **call_expression** `CInnerInterface::GetInstance().GetItemShopIconMan()`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L629) **init_declarator** `* pShopIconMan = CInnerInterface::GetInstance().GetItemShopIconMan()`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L630) **call_expression** `pShopIconMan->SetRender( pChar->m_dwGaeaID )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L630) **if_statement** `if ( pShopIconMan )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L636) **call_expression** `pChar->Render ( m_pd3dDevice, CV, FALSE )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L637) **call_expression** `pChar->RenderShadow( m_pd3dDevice, CV )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L642) **init_declarator** `*pPetCur = m_GlobAnyPetList.m_pHead`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L643) **assignment_expression** `pPetCur = pPetCur->pNext`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L643) **for_statement** `for ( ; pPetCur; pPetCur = pPetCur->pNext )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L645) **init_declarator** `pPet = pPetCur->Data`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L648) **call_expression** `COLLISION::IsCollisionVolume( CV,pPet->m_vMax,pPet->m_vMin )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L648) **if_statement** `if ( COLLISION::IsCollisionVolume( CV,pPet->m_vMax,pPet->m_vMin ) )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L650) **assignment_expression** `vPOS = pPet->GetPosition ()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L650) **call_expression** `pPet->GetPosition ()`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L651) **assignment_expression** `vPOS.y += 8.0f`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L652) **call_expression** `m_LandMan.IsCollision ( vCAMERPOS, vPOS, vCOLL, bCOLL, pDxFrame, FALSE )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L653) **if_statement** `if ( !bCOLL )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L653) **unary_expression** `!bCOLL`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L656) **call_expression** `sDISP_NAME.INIT ( pPet )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L657) **call_expression** `sDISP_NAME.SETTYPEFLAG ( &cMYCHAR, pPet )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L658) **if_statement** `if ( pDISP_NAME_MAN )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L660) **call_expression** `GLGaeaClient::GetInstance()`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L660) **call_expression** `GLGaeaClient::GetInstance().GetChar( pPet->m_dwOwner )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L660) **init_declarator** `pCHAR = GLGaeaClient::GetInstance().GetChar( pPet->m_dwOwner )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L661) **if_statement** `if( pCHAR )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L663) **call_expression** `pCHAR->GetName()`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L663) **call_expression** `pDISP_NAME_MAN->ADD_DISP_NAME ( sDISP_NAME, pCHAR->GetName() )`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L669) **call_expression** `pPet->Render ( m_pd3dDevice )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L670) **call_expression** `pPet->RenderShadow ( m_pd3dDevice, CV )`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L675) **init_declarator** `*pSummonCur = m_GlobAnySummonList.m_pHead`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L676) **assignment_expression** `pSummonCur = pSummonCur->pNext`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L676) **for_statement** `for ( ; pSummonCur; pSummonCur = pSummonCur->pNext )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L678) **init_declarator** `pSummon = pSummonCur->Data`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L681) **call_expression** `pSummon->IsSTATE( EM_SUMMONACT_WAITING )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L681) **if_statement** `if ( !pSummon->IsSTATE( EM_SUMMONACT_WAITING ) )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L681) **unary_expression** `!pSummon->IsSTATE( EM_SUMMONACT_WAITING )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L684) **call_expression** `COLLISION::IsCollisionVolume( CV,pSummon->m_vMax,pSummon->m_vMin )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L684) **if_statement** `if ( COLLISION::IsCollisionVolume( CV,pSummon->m_vMax,pSummon->m_vMin ) )`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L686) **assignment_expression** `vPOS = pSummon->GetPosition ()`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L686) **call_expression** `pSummon->GetPosition ()`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L687) **assignment_expression** `vPOS.y += 8.0f`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L688) **call_expression** `m_LandMan.IsCollision ( vCAMERPOS, vPOS, vCOLL, bCOLL, pDxFrame, FALSE )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L689) **if_statement** `if ( !bCOLL )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L689) **unary_expression** `!bCOLL`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L692) **call_expression** `sDISP_NAME.INIT ( pSummon )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L693) **call_expression** `sDISP_NAME.SETTYPEFLAG ( &cMYCHAR, pSummon )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L694) **if_statement** `if ( pDISP_NAME_MAN )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L696) **call_expression** `GLGaeaClient::GetInstance()`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L696) **call_expression** `GLGaeaClient::GetInstance().GetChar( pSummon->m_dwOwner )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L696) **init_declarator** `pCHAR = GLGaeaClient::GetInstance().GetChar( pSummon->m_dwOwner )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L697) **if_statement** `if( pCHAR )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L699) **call_expression** `pCHAR->GetName()`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L699) **call_expression** `pDISP_NAME_MAN->ADD_DISP_NAME ( sDISP_NAME, pCHAR->GetName() )`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L706) **call_expression** `pSummon->Render ( m_pd3dDevice )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L707) **call_expression** `pSummon->RenderShadow ( m_pd3dDevice, CV )`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L710) **init_declarator** `*pCrowCur = m_GlobCROWList.m_pHead`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L711) **assignment_expression** `pCrowCur = pCrowCur->pNext`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L711) **for_statement** `for ( ; pCrowCur; pCrowCur = pCrowCur->pNext )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L713) **init_declarator** `pCrow = pCrowCur->Data`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L714) **continue_statement** `continue;`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L714) **if_statement** `if( !pCrow )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L714) **unary_expression** `!pCrow`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L716) **binary_expression** `!pCrow->IsDie() && pCrow->IsVisibleDetect()`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L716) **binary_expression** `!pCrow->IsDie() && pCrow->IsVisibleDetect() && COLLISION::IsCollisionVolume(CV,pCrow->m_vMax,pCrow->m_vMin)`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L716) **call_expression** `COLLISION::IsCollisionVolume(CV,pCrow->m_vMax,pCrow->m_vMin)`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L716) **call_expression** `pCrow->IsDie()`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L716) **call_expression** `pCrow->IsVisibleDetect()`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L716) **if_statement** `if ( !pCrow->IsDie() && pCrow->IsVisibleDetect() && COLLISION::IsCollisionVolume(CV,pCrow->m_vMax,pCrow->m_vMin) )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L716) **unary_expression** `!pCrow->IsDie()`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L718) **assignment_expression** `vPOS = pCrow->GetPosition()`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L718) **call_expression** `pCrow->GetPosition()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L719) **assignment_expression** `vPOS.y += 8.0f`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L720) **call_expression** `m_LandMan.IsCollision ( vCAMERPOS, vPOS, vCOLL, bCOLL, pDxFrame, FALSE )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L721) **if_statement** `if ( !bCOLL )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L721) **unary_expression** `!bCOLL`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L724) **call_expression** `sDISP_NAME.INIT ( pCrow )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L725) **call_expression** `sDISP_NAME.SETTYPEFLAG ( &cMYCHAR, pCrow )`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L726) **call_expression** `pDISP_NAME_MAN->ADD_DISP_NAME ( sDISP_NAME )`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L726) **if_statement** `if ( pDISP_NAME_MAN )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L730) **call_expression** `pCrow->Render ( m_pd3dDevice, CV, FALSE )`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L731) **call_expression** `pCrow->RenderShadow( m_pd3dDevice, CV )`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L734) **init_declarator** `*pMaterialCur = m_GlobMaterialList.m_pHead`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L735) **assignment_expression** `pMaterialCur = pMaterialCur->pNext`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L735) **for_statement** `for ( ; pMaterialCur; pMaterialCur = pMaterialCur->pNext )`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L737) **init_declarator** `pMaterial = pMaterialCur->Data`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L738) **continue_statement** `continue;`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L738) **if_statement** `if( !pMaterial )`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L738) **unary_expression** `!pMaterial`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L740) **binary_expression** `!pMaterial->IsDie() && COLLISION::IsCollisionVolume(CV,pMaterial->m_vMax,pMaterial->m_vMin)`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L740) **call_expression** `COLLISION::IsCollisionVolume(CV,pMaterial->m_vMax,pMaterial->m_vMin)`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L740) **call_expression** `pMaterial->IsDie()`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L740) **if_statement** `if ( !pMaterial->IsDie() && COLLISION::IsCollisionVolume(CV,pMaterial->m_vMax,pMaterial->m_vMin) )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L740) **unary_expression** `!pMaterial->IsDie()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L742) **assignment_expression** `vPOS = pMaterial->GetPosition()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L742) **call_expression** `pMaterial->GetPosition()`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L743) **assignment_expression** `vPOS.y += 8.0f`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L744) **call_expression** `m_LandMan.IsCollision ( vCAMERPOS, vPOS, vCOLL, bCOLL, pDxFrame, FALSE )`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L745) **if_statement** `if ( !bCOLL )`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L745) **unary_expression** `!bCOLL`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L748) **call_expression** `sDISP_NAME.INIT ( pMaterial )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L749) **call_expression** `sDISP_NAME.SETTYPEFLAG ( &cMYCHAR, pMaterial )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L750) **call_expression** `pDISP_NAME_MAN->ADD_DISP_NAME ( sDISP_NAME )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L750) **if_statement** `if ( pDISP_NAME_MAN )`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L754) **call_expression** `pMaterial->Render ( m_pd3dDevice, CV, FALSE )`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L755) **call_expression** `pMaterial->RenderShadow( m_pd3dDevice, CV )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L759) **call_expression** `m_pd3dDevice->GetRenderState ( D3DRS_LIGHTING, &dwOldLighting )`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L760) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_LIGHTING, FALSE )`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L763) **call_expression** `m_pd3dDevice->GetTextureStageState( 0, D3DTSS_COLOROP, &dwOldColorOp )`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L764) **call_expression** `m_pd3dDevice->SetTextureStageState( 0, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L766) **init_declarator** `* pCurItem = m_GlobItemList.m_pHead`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L767) **assignment_expression** `pCurItem = pCurItem->pNext`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L767) **for_statement** `for ( ; pCurItem; pCurItem = pCurItem->pNext )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L769) **init_declarator** `pItemDrop = pCurItem->Data`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L770) **continue_statement** `continue;`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L770) **if_statement** `if( !pItemDrop )`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L770) **unary_expression** `!pItemDrop`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L774) **call_expression** `pItemDrop->IsCollision ( CV )`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L774) **init_declarator** `bCV = pItemDrop->IsCollision ( CV )`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L775) **if_statement** `if ( bCV )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L777) **assignment_expression** `vPOS = pItemDrop->vPos`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L778) **call_expression** `m_LandMan.IsCollision ( vCAMERPOS, vPOS, vCOLL, bCOLL, pDxFrame, FALSE )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L779) **if_statement** `if ( !bCOLL )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L779) **unary_expression** `!bCOLL`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L782) **call_expression** `sDISP_NAME.INIT ( pItemDrop )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L783) **call_expression** `sDISP_NAME.SETTYPEFLAG ( &cMYCHAR, pItemDrop )`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L784) **call_expression** `pDISP_NAME_MAN->ADD_DISP_NAME ( sDISP_NAME )`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L784) **if_statement** `if ( pDISP_NAME_MAN )`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L787) **call_expression** `pItemDrop->RenderItem ( m_pd3dDevice, pItemDrop->matWld, NULL )`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L791) **init_declarator** `* pCurMoney = m_GlobMoneyList.m_pHead`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L792) **assignment_expression** `pCurMoney = pCurMoney->pNext`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L792) **for_statement** `for ( ; pCurMoney; pCurMoney = pCurMoney->pNext )`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L794) **init_declarator** `pMoneyDrop = pCurMoney->Data`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L795) **continue_statement** `continue;`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L795) **if_statement** `if( !pMoneyDrop )`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L795) **unary_expression** `!pMoneyDrop`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L799) **call_expression** `pMoneyDrop->IsCollision ( CV )`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L799) **init_declarator** `bCV = pMoneyDrop->IsCollision ( CV )`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L800) **if_statement** `if ( bCV )`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L802) **assignment_expression** `vPOS = pMoneyDrop->vPos`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L803) **call_expression** `m_LandMan.IsCollision ( vCAMERPOS, vPOS, vCOLL, bCOLL, pDxFrame, FALSE )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L804) **if_statement** `if ( !bCOLL )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L804) **unary_expression** `!bCOLL`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L807) **call_expression** `sDISP_NAME.INIT ( pMoneyDrop )`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L808) **call_expression** `sDISP_NAME.SETTYPEFLAG ( &cMYCHAR, pMoneyDrop )`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L809) **call_expression** `pDISP_NAME_MAN->ADD_DISP_NAME ( sDISP_NAME )`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.cpp#L809) **if_statement** `if ( pDISP_NAME_MAN )`
