# RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp — part 1

[Back to file index](DxSkyManEtc.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L2) `../G-Logic/glperiod.h` — relative-casefold: [RanSource/Lib_Engine/G-Logic/GLPeriod.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLPeriod.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L4) `DxWeatherMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxWeatherMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L6) `DxViewPort.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L7) `DxEnvironment.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxEnvironment.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L9) `DxSkyMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxSkyMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyMan.h)


## Types, fields, declarations, enumerators and macros
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L13-L14) **preproc_def** `#define new DEBUG_NEW`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L229) **declaration** `LPDIRECT3DSTATEBLOCK9 CCloud::m_pSavedCloudSB = NULL;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L230) **declaration** `LPDIRECT3DSTATEBLOCK9 CCloud::m_pDrawCloudSB = NULL;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L231) **declaration** `LPDIRECT3DSTATEBLOCK9 CCloud::m_pSavedCloudShadowSB = NULL;`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L232) **declaration** `LPDIRECT3DSTATEBLOCK9 CCloud::m_pDrawCloudShadowSB = NULL;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L233) **declaration** `LPDIRECT3DSTATEBLOCK9 CCloud::m_pSavedCloudBaseSB = NULL;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L234) **declaration** `LPDIRECT3DSTATEBLOCK9 CCloud::m_pDrawCloudBaseSB = NULL;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L236) **declaration** `const DWORD CCloud::VERTEXCOLORTEX::FVF = D3DFVF_XYZ\|D3DFVF_DIFFUSE\|D3DFVF_TEX1;`


## Conditional compilation and directives
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L12) `#ifdef _DEBUG`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L13) `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L14) `#endif`


## Function list
- [L22–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L22-L36) `void DxSkyMan::LightingCheckReset ()` → [`LightingCheckReset`](../../../symbols/33.md#sym-331373173127ff8463b872ec160ac15af02fd369)
- [L38–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L38-L91) `void DxSkyMan::LightingRender ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`LightingRender`](../../../symbols/b0.md#sym-b02fbbc123a23ab59d92d28b8719a6703035374c)
- [L93–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L93-L164) `void DxSkyMan::ThunderRender ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 vPos, float fScale, float fBase, float fFact )` → [`ThunderRender`](../../../symbols/90.md#sym-9012c2a282e60c953d348278037c077707ee63bf)
- [L166–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L166-L223) `void DxSkyMan::ThundersRender ( LPDIRECT3DDEVICEQ pd3dDevice, LIGHTING_OPTION vLighting )` → [`ThundersRender`](../../../symbols/07.md#sym-078f989f41a60fa6e091a10dcfe7ad1c3525d441)
- [L238–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L238-L248) `CCloud::CCloud() : m_pCloudTex(NULL), m_pCloudShadowTex(NULL), m_pSrcTex(NULL), m_pSrcTex_45(NULL), m_dwVertexNum(12), m_dwFacesNum(14)` → [`CCloud`](../../../symbols/83.md#sym-83d0c8d96a749cb82ae704ddf0d103b855a6b1dc)
- [L250–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L250-L252) `CCloud::~CCloud()` → [`~CCloud`](../../../symbols/a2.md#sym-a2458b2cfcd188fb4df54b571b716ff0f88dec90)
- [L253–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L253-L259) `HRESULT CCloud::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L261–458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L261-L458) `HRESULT CCloud::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L460–476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L460-L476) `HRESULT CCloud::InvalidateDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L478–484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L478-L484) `HRESULT CCloud::DeleteDeviceObjects()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L486–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L486-L489) `HRESULT CCloud::FrameMove ( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L491–579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L491-L579) `HRESULT CCloud::Render ( LPDIRECT3DDEVICEQ pd3dDevice, BOOL bReflect )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L581–586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L581-L586) `void CCloud::SetData ( float fElapsedTime, D3DXVECTOR3 vSkyCenter, float fWeatherRate )` → [`SetData`](../../../symbols/6a.md#sym-6a82d43ca75ef70c93a1820be4b687a728b8bdbd)
- [L588–643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L588-L643) `void CCloud::CloudRender_Reflect ( LPDIRECT3DDEVICEQ pd3dDevice, CLOUD_OPTION& sCloud )` → [`CloudRender_Reflect`](../../../symbols/cd.md#sym-cd79aa32face8a136522bc23b44371ffd8529051)
- [L645–686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L645-L686) `void CCloud::CloudRender_Base ( LPDIRECT3DDEVICEQ pd3dDevice, CLOUD_OPTION& sCloud )` → [`CloudRender_Base`](../../../symbols/49.md#sym-496cf0929d6329e7d83053354627015cf422ee16)
- [L688–732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L688-L732) `void CCloud::CloudRender_Part ( LPDIRECT3DDEVICEQ pd3dDevice, CLOUD_OPTION& sCloud, D3DXVECTOR2* pTex )` → [`CloudRender_Part`](../../../symbols/c4.md#sym-c484e820fca14085ffd485a254e9927dd270a401)
- [L734–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L734-L778) `void CCloud::CloudShadowRender_Part ( LPDIRECT3DDEVICEQ pd3dDevice, CLOUD_OPTION& sCloud, D3DXVECTOR2* pTex, DWORD dwColor )` → [`CloudShadowRender_Part`](../../../symbols/85.md#sym-85be25d32c154ba0398e5f69c61afdf80b79796f)
- [L780–833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L780-L833) `void CCloud::CloudyRender_Part ( LPDIRECT3DDEVICEQ pd3dDevice, CLOUD_OPTION& sCloud, DWORD dwColor )` → [`CloudyRender_Part`](../../../symbols/53.md#sym-532f3cf7cf08ca0f37ba0b53c1dae38ff2405976)
- [L835–873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L835-L873) `DWORD CCloud::GetSkyColor ()` → [`GetSkyColor`](../../../symbols/65.md#sym-6528105baca98e349c192167952f07cde8e2a1a2)


### DxSkyMan::LightingCheckReset — [L22–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L22-L36)

`void DxSkyMan::LightingCheckReset ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L24) **if_statement** `if ( m_bLightingUSE )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L24) **return_statement** `return;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L25) **if_statement** `if ( !m_bLightingNow )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L25) **return_statement** `return;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L25) **unary_expression** `!m_bLightingNow`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L27) **call_expression** `DxViewPort::GetInstance()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L27) **call_expression** `DxViewPort::GetInstance().GetLookatPt()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L27) **init_declarator** `& vLookatPt = DxViewPort::GetInstance().GetLookatPt()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L28) **call_expression** `DxViewPort::GetInstance()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L28) **call_expression** `DxViewPort::GetInstance().GetLookDir_Y0()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L28) **init_declarator** `vDirect = DxViewPort::GetInstance().GetLookDir_Y0()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L30) **assignment_expression** `m_vLightingPos = D3DXVECTOR3 ( (RANDOM_NUM+(vDirect.x*3.f))*2000.f, vLookatPt.y+1400.f, (RANDOM_NUM+(vDirect.z*3.f))*2000.f )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L30) **binary_expression** `(RANDOM_NUM+(vDirect.x*3.f))*2000.f`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L30) **binary_expression** `(RANDOM_NUM+(vDirect.z*3.f))*2000.f`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L30) **binary_expression** `RANDOM_NUM+(vDirect.x*3.f)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L30) **binary_expression** `RANDOM_NUM+(vDirect.z*3.f)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L30) **binary_expression** `vDirect.x*3.f`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L30) **binary_expression** `vDirect.z*3.f`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L30) **binary_expression** `vLookatPt.y+1400.f`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L30) **call_expression** `D3DXVECTOR3 ( (RANDOM_NUM+(vDirect.x*3.f))*2000.f, vLookatPt.y+1400.f, (RANDOM_NUM+(vDirect.z*3.f))*2000.f )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L31) **assignment_expression** `m_cLightingColor = (((DWORD)(RANDOM_POS*255.f))<<16) + (((DWORD)(RANDOM_POS*150.f))<<8) + (DWORD)(RANDOM_POS*255.f)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L31) **binary_expression** `(((DWORD)(RANDOM_POS*255.f))<<16) + (((DWORD)(RANDOM_POS*150.f))<<8)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L31) **binary_expression** `(((DWORD)(RANDOM_POS*255.f))<<16) + (((DWORD)(RANDOM_POS*150.f))<<8) + (DWORD)(RANDOM_POS*255.f)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L31) **binary_expression** `((DWORD)(RANDOM_POS*150.f))<<8`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L31) **binary_expression** `((DWORD)(RANDOM_POS*255.f))<<16`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L31) **binary_expression** `RANDOM_POS*150.f`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L31) **binary_expression** `RANDOM_POS*255.f`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L31) **call_expression** `(DWORD)(RANDOM_POS*150.f)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L31) **call_expression** `(DWORD)(RANDOM_POS*255.f)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L33) **assignment_expression** `m_bLightingUSE = TRUE`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L34) **assignment_expression** `m_fLightingTime = 0.f`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L35) **assignment_expression** `m_nLightningNUM = rand()%2`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L35) **binary_expression** `rand()%2`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L35) **call_expression** `rand()`


### DxSkyMan::LightingRender — [L38–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L38-L91)

`void DxSkyMan::LightingRender ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L40) **call_expression** `DxWeatherMan::GetInstance()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L40) **call_expression** `DxWeatherMan::GetInstance()->GetRain()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L40) **call_expression** `DxWeatherMan::GetInstance()->GetRain()->GetApplyRate()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L40) **init_declarator** `fRainRate = DxWeatherMan::GetInstance()->GetRain()->GetApplyRate()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L43) **call_expression** `D3DXMatrixIdentity ( &matIdentity )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L44) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, &m_matWorld )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L46) **init_declarator** `fWidth = 1000.f`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L47) **init_declarator** `fHeight = 1000.f`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L49) **assignment_expression** `matLocal = DxBillboardLookAtHeight ( &m_vLightingPos, DxViewPort::GetInstance().GetMatView() )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L49) **call_expression** `DxBillboardLookAtHeight ( &m_vLightingPos, DxViewPort::GetInstance().GetMatView() )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L49) **call_expression** `DxViewPort::GetInstance()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L49) **call_expression** `DxViewPort::GetInstance().GetMatView()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L52) **assignment_expression** `vLocal = D3DXVECTOR3 ( -fWidth, fHeight*0.5f, 0.f )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L52) **binary_expression** `fHeight*0.5f`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L52) **call_expression** `D3DXVECTOR3 ( -fWidth, fHeight*0.5f, 0.f )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L52) **unary_expression** `-fWidth`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L53) **call_expression** `D3DXVec3TransformCoord ( &m_sVertices[0].vPos, &vLocal, &matLocal )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L54) **assignment_expression** `vLocal = D3DXVECTOR3 ( fWidth, fHeight*0.5f, 0.f )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L54) **binary_expression** `fHeight*0.5f`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L54) **call_expression** `D3DXVECTOR3 ( fWidth, fHeight*0.5f, 0.f )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L55) **call_expression** `D3DXVec3TransformCoord ( &m_sVertices[1].vPos, &vLocal, &matLocal )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L56) **assignment_expression** `vLocal = D3DXVECTOR3 ( -fWidth, -fHeight*2.0f, 0.f )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L56) **binary_expression** `-fHeight*2.0f`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L56) **call_expression** `D3DXVECTOR3 ( -fWidth, -fHeight*2.0f, 0.f )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L56) **unary_expression** `-fHeight`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L56) **unary_expression** `-fWidth`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L57) **call_expression** `D3DXVec3TransformCoord ( &m_sVertices[2].vPos, &vLocal, &matLocal )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L58) **assignment_expression** `vLocal = D3DXVECTOR3 ( fWidth, -fHeight*2.0f, 0.f )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L58) **binary_expression** `-fHeight*2.0f`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L58) **call_expression** `D3DXVECTOR3 ( fWidth, -fHeight*2.0f, 0.f )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L58) **unary_expression** `-fHeight`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L59) **call_expression** `D3DXVec3TransformCoord ( &m_sVertices[3].vPos, &vLocal, &matLocal )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L61) **binary_expression** `((RANDOM_POS*0.5f)+0.5f)*255.f`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L61) **binary_expression** `(RANDOM_POS*0.5f)+0.5f`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L61) **binary_expression** `RANDOM_POS*0.5f`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L61) **call_expression** `(DWORD)( ((RANDOM_POS*0.5f)+0.5f)*255.f )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L61) **init_declarator** `dwAlpha = (DWORD)( ((RANDOM_POS*0.5f)+0.5f)*255.f )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L62) **assignment_expression** `dwAlpha = (dwAlpha<<24) + m_cThunderColor`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L62) **binary_expression** `(dwAlpha<<24) + m_cThunderColor`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L62) **binary_expression** `dwAlpha<<24`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L64) **assignment_expression** `m_sVertices[0].dwColor = dwAlpha`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L65) **assignment_expression** `m_sVertices[1].dwColor = dwAlpha`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L66) **assignment_expression** `m_sVertices[2].dwColor = dwAlpha`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L67) **assignment_expression** `m_sVertices[3].dwColor = dwAlpha`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L71) **assignment_expression** `fTexUV = 0.f`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L71) **binary_expression** `m_nLightningNUM == 0`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L71) **if_statement** `if ( m_nLightningNUM == 0 )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L72) **assignment_expression** `fTexUV = 0.5f`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L72) **binary_expression** `m_nLightningNUM == 1`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L72) **if_statement** `if ( m_nLightningNUM == 1 )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L74) **assignment_expression** `m_sVertices[0].vTex = D3DXVECTOR2 ( fTexUV, 0.f )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L74) **call_expression** `D3DXVECTOR2 ( fTexUV, 0.f )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L75) **assignment_expression** `m_sVertices[1].vTex = D3DXVECTOR2 ( fTexUV+0.5f, 0.f )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L75) **binary_expression** `fTexUV+0.5f`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L75) **call_expression** `D3DXVECTOR2 ( fTexUV+0.5f, 0.f )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L76) **assignment_expression** `m_sVertices[2].vTex = D3DXVECTOR2 ( fTexUV, 1.f )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L76) **call_expression** `D3DXVECTOR2 ( fTexUV, 1.f )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L77) **assignment_expression** `m_sVertices[3].vTex = D3DXVECTOR2 ( fTexUV+0.5f, 1.f )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L77) **binary_expression** `fTexUV+0.5f`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L77) **call_expression** `D3DXVECTOR2 ( fTexUV+0.5f, 1.f )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L79) **call_expression** `m_pSavedCloudShadowSB->Capture()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L80) **call_expression** `m_pDrawCloudShadowSB->Apply()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L82) **call_expression** `pd3dDevice->SetTexture ( 0, m_pLightingTex )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L84) **call_expression** `pd3dDevice->SetFVF ( VERTEXCOLORTEX::FVF )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L86) **call_expression** `pd3dDevice->DrawPrimitiveUP ( D3DPT_TRIANGLESTRIP, 2, m_sVertices, sizeof(VERTEXCOLORTEX) )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L86) **sizeof_expression** `sizeof(VERTEXCOLORTEX)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L88) **call_expression** `m_pSavedCloudShadowSB->Apply()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L90) **call_expression** `ThunderRender ( pd3dDevice, m_vLightingPos, 4000.f, 0.5f, 0.5f )`


### DxSkyMan::ThunderRender — [L93–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L93-L164)

`void DxSkyMan::ThunderRender ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 vPos, float fScale, float fBase, float fFact )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L95) **call_expression** `DxWeatherMan::GetInstance()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L95) **call_expression** `DxWeatherMan::GetInstance()->GetRain()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L95) **call_expression** `DxWeatherMan::GetInstance()->GetRain()->GetApplyRate()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L95) **init_declarator** `fRainRate = DxWeatherMan::GetInstance()->GetRain()->GetApplyRate()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L98) **call_expression** `D3DXMatrixIdentity ( &matIdentity )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L99) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, &m_matWorld )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L101) **init_declarator** `fWidth = fScale`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L102) **binary_expression** `fScale*0.3f`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L102) **init_declarator** `fHeight = fScale*0.3f`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L104) **assignment_expression** `matLocal = DxBillboardLookAt ( &vPos, DxViewPort::GetInstance().GetMatView() )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L104) **call_expression** `DxBillboardLookAt ( &vPos, DxViewPort::GetInstance().GetMatView() )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L104) **call_expression** `DxViewPort::GetInstance()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L104) **call_expression** `DxViewPort::GetInstance().GetMatView()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L107) **assignment_expression** `vLocal = D3DXVECTOR3 ( -fWidth, fHeight, 0.f )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L107) **call_expression** `D3DXVECTOR3 ( -fWidth, fHeight, 0.f )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L107) **unary_expression** `-fWidth`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L108) **call_expression** `D3DXVec3TransformCoord ( &m_sVerticesTex2[0].vPos, &vLocal, &matLocal )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L109) **assignment_expression** `vLocal = D3DXVECTOR3 ( fWidth, fHeight, 0.f )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L109) **call_expression** `D3DXVECTOR3 ( fWidth, fHeight, 0.f )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L110) **call_expression** `D3DXVec3TransformCoord ( &m_sVerticesTex2[1].vPos, &vLocal, &matLocal )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L111) **assignment_expression** `vLocal = D3DXVECTOR3 ( -fWidth, -fHeight, 0.f )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L111) **call_expression** `D3DXVECTOR3 ( -fWidth, -fHeight, 0.f )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L111) **unary_expression** `-fHeight`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L111) **unary_expression** `-fWidth`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L112) **call_expression** `D3DXVec3TransformCoord ( &m_sVerticesTex2[2].vPos, &vLocal, &matLocal )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L113) **assignment_expression** `vLocal = D3DXVECTOR3 ( fWidth, -fHeight, 0.f )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L113) **call_expression** `D3DXVECTOR3 ( fWidth, -fHeight, 0.f )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L113) **unary_expression** `-fHeight`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L114) **call_expression** `D3DXVec3TransformCoord ( &m_sVerticesTex2[3].vPos, &vLocal, &matLocal )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L116) **binary_expression** `RANDOM_POS*fFact`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L116) **binary_expression** `fBase + (RANDOM_POS*fFact)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L116) **init_declarator** `fAlpha = fBase + (RANDOM_POS*fFact)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L117) **assignment_expression** `fAlpha = fAlpha * fRainRate`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L117) **binary_expression** `fAlpha * fRainRate`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L118) **binary_expression** `((m_cThunderColor&0xff0000)>>16)*fAlpha`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L118) **binary_expression** `(m_cThunderColor&0xff0000)>>16`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L118) **binary_expression** `m_cThunderColor&0xff0000`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L118) **call_expression** `(DWORD)(((m_cThunderColor&0xff0000)>>16)*fAlpha)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L118) **init_declarator** `dwColorR = (DWORD)(((m_cThunderColor&0xff0000)>>16)*fAlpha)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L119) **binary_expression** `((m_cThunderColor&0xff00)>>8)*fAlpha`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L119) **binary_expression** `(m_cThunderColor&0xff00)>>8`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L119) **binary_expression** `m_cThunderColor&0xff00`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L119) **call_expression** `(DWORD)(((m_cThunderColor&0xff00)>>8)*fAlpha)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L119) **init_declarator** `dwColorG = (DWORD)(((m_cThunderColor&0xff00)>>8)*fAlpha)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L120) **binary_expression** `(m_cThunderColor&0xff)*fAlpha`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L120) **binary_expression** `m_cThunderColor&0xff`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L120) **call_expression** `(DWORD)((m_cThunderColor&0xff)*fAlpha)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L120) **init_declarator** `dwColorB = (DWORD)((m_cThunderColor&0xff)*fAlpha)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L121) **assignment_expression** `dwColorR = (dwColorR<<16) + (dwColorG<<8) + dwColorB`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L121) **binary_expression** `(dwColorR<<16) + (dwColorG<<8)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L121) **binary_expression** `(dwColorR<<16) + (dwColorG<<8) + dwColorB`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L121) **binary_expression** `dwColorG<<8`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L121) **binary_expression** `dwColorR<<16`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L123) **assignment_expression** `m_sVerticesTex2[0].dwColor = dwColorR`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L124) **assignment_expression** `m_sVerticesTex2[1].dwColor = dwColorR`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L125) **assignment_expression** `m_sVerticesTex2[2].dwColor = dwColorR`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L126) **assignment_expression** `m_sVerticesTex2[3].dwColor = dwColorR`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L128) **assignment_expression** `m_sVerticesTex2[0].vTex02 = D3DXVECTOR2 ( 0.f, 0.f )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L128) **call_expression** `D3DXVECTOR2 ( 0.f, 0.f )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L129) **assignment_expression** `m_sVerticesTex2[1].vTex02 = D3DXVECTOR2 ( 0.5f, 0.f )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L129) **call_expression** `D3DXVECTOR2 ( 0.5f, 0.f )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L130) **assignment_expression** `m_sVerticesTex2[2].vTex02 = D3DXVECTOR2 ( 0.f, 0.5f )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L130) **call_expression** `D3DXVECTOR2 ( 0.f, 0.5f )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L131) **assignment_expression** `m_sVerticesTex2[3].vTex02 = D3DXVECTOR2 ( 0.5f, 0.5f )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L131) **call_expression** `D3DXVECTOR2 ( 0.5f, 0.5f )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L133) **assignment_expression** `m_sVerticesTex2[0].vTex02 += m_vThunderUV`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L134) **assignment_expression** `m_sVerticesTex2[1].vTex02 += m_vThunderUV`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L135) **assignment_expression** `m_sVerticesTex2[2].vTex02 += m_vThunderUV`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L136) **assignment_expression** `m_sVerticesTex2[3].vTex02 += m_vThunderUV`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L138) **call_expression** `m_pSavedThunderSB->Capture()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L139) **call_expression** `m_pDrawThunderSB->Apply()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L141) **call_expression** `pd3dDevice->SetTexture ( 0, m_pThunderTex_C )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L142) **call_expression** `pd3dDevice->SetTexture ( 1, m_pThunderTex )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L144) **call_expression** `pd3dDevice->SetFVF ( VERTEXCOLORTEX2::FVF )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L146) **call_expression** `pd3dDevice->DrawPrimitiveUP ( D3DPT_TRIANGLESTRIP, 2, m_sVerticesTex2, sizeof(VERTEXCOLORTEX2) )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L146) **sizeof_expression** `sizeof(VERTEXCOLORTEX2)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L148) **call_expression** `m_pSavedThunderSB->Apply()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L150) **call_expression** `pd3dDevice->SetTexture ( 1, NULL )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L152) **binary_expression** `m_sLighting_1.emTex < EMLT_NONE0`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L152) **if_statement** `if ( m_sLighting_1.emTex < EMLT_NONE0 )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L154) **call_expression** `ThundersRender ( pd3dDevice, m_sLighting_1 )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L156) **binary_expression** `m_sLighting_2.emTex < EMLT_NONE0`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L156) **if_statement** `if ( m_sLighting_2.emTex < EMLT_NONE0 )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L158) **call_expression** `ThundersRender ( pd3dDevice, m_sLighting_2 )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L160) **binary_expression** `m_sLighting_3.emTex < EMLT_NONE0`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L160) **if_statement** `if ( m_sLighting_3.emTex < EMLT_NONE0 )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L162) **call_expression** `ThundersRender ( pd3dDevice, m_sLighting_3 )`


### DxSkyMan::ThundersRender — [L166–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L166-L223)

`void DxSkyMan::ThundersRender ( LPDIRECT3DDEVICEQ pd3dDevice, LIGHTING_OPTION vLighting )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L168) **init_declarator** `nSprite = vLighting.m_iSprite`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L169) **cast_expression** `(int) (vLighting.emTex)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L169) **init_declarator** `nUV = (int) (vLighting.emTex)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L171) **binary_expression** `(nSprite>=4) \|\| (nSprite<0)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L171) **binary_expression** `nSprite<0`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L171) **binary_expression** `nSprite>=4`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L171) **if_statement** `if ( (nSprite>=4) \|\| (nSprite<0) )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L171) **return_statement** `return;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L173) **binary_expression** `2000.f*0.2f`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L173) **init_declarator** `fWidth = 2000.f*0.2f`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L174) **binary_expression** `2000.f*0.01f`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L174) **init_declarator** `fHeight = 2000.f*0.01f`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L176) **call_expression** `DxWeatherMan::GetInstance()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L176) **call_expression** `DxWeatherMan::GetInstance()->GetRain()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L176) **call_expression** `DxWeatherMan::GetInstance()->GetRain()->GetApplyRate()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L176) **init_declarator** `fRainRate = DxWeatherMan::GetInstance()->GetRain()->GetApplyRate()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L177) **call_expression** `DxBillboardLookAt ( &vLighting.vPos, DxViewPort::GetInstance().GetMatView() )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L177) **call_expression** `DxViewPort::GetInstance()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L177) **call_expression** `DxViewPort::GetInstance().GetMatView()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L177) **init_declarator** `matLocal = DxBillboardLookAt ( &vLighting.vPos, DxViewPort::GetInstance().GetMatView() )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L180) **assignment_expression** `vLocal = D3DXVECTOR3 ( -fWidth, fHeight, 0.f )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L180) **call_expression** `D3DXVECTOR3 ( -fWidth, fHeight, 0.f )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L180) **unary_expression** `-fWidth`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L181) **call_expression** `D3DXVec3TransformCoord ( &m_sVertices[0].vPos, &vLocal, &matLocal )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L182) **assignment_expression** `vLocal = D3DXVECTOR3 ( fWidth, fHeight, 0.f )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L182) **call_expression** `D3DXVECTOR3 ( fWidth, fHeight, 0.f )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L183) **call_expression** `D3DXVec3TransformCoord ( &m_sVertices[1].vPos, &vLocal, &matLocal )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L184) **assignment_expression** `vLocal = D3DXVECTOR3 ( -fWidth, -fHeight, 0.f )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L184) **call_expression** `D3DXVECTOR3 ( -fWidth, -fHeight, 0.f )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L184) **unary_expression** `-fHeight`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L184) **unary_expression** `-fWidth`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L185) **call_expression** `D3DXVec3TransformCoord ( &m_sVertices[2].vPos, &vLocal, &matLocal )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L186) **assignment_expression** `vLocal = D3DXVECTOR3 ( fWidth, -fHeight, 0.f )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L186) **call_expression** `D3DXVECTOR3 ( fWidth, -fHeight, 0.f )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L186) **unary_expression** `-fHeight`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L187) **call_expression** `D3DXVec3TransformCoord ( &m_sVertices[3].vPos, &vLocal, &matLocal )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L189) **init_declarator** `fAlpha = 0.4f`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L190) **assignment_expression** `fAlpha = fAlpha * fRainRate`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L190) **binary_expression** `fAlpha * fRainRate`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L191) **binary_expression** `((m_cThunderColor&0xff0000)>>16)*fAlpha`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L191) **binary_expression** `(m_cThunderColor&0xff0000)>>16`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L191) **binary_expression** `m_cThunderColor&0xff0000`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L191) **call_expression** `(DWORD)(((m_cThunderColor&0xff0000)>>16)*fAlpha)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L191) **init_declarator** `dwColorR = (DWORD)(((m_cThunderColor&0xff0000)>>16)*fAlpha)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L192) **binary_expression** `((m_cThunderColor&0xff00)>>8)*fAlpha`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L192) **binary_expression** `(m_cThunderColor&0xff00)>>8`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L192) **binary_expression** `m_cThunderColor&0xff00`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L192) **call_expression** `(DWORD)(((m_cThunderColor&0xff00)>>8)*fAlpha)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L192) **init_declarator** `dwColorG = (DWORD)(((m_cThunderColor&0xff00)>>8)*fAlpha)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L193) **binary_expression** `(m_cThunderColor&0xff)*fAlpha`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L193) **binary_expression** `m_cThunderColor&0xff`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L193) **call_expression** `(DWORD)((m_cThunderColor&0xff)*fAlpha)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L193) **init_declarator** `dwColorB = (DWORD)((m_cThunderColor&0xff)*fAlpha)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L194) **assignment_expression** `dwColorR = (dwColorR<<16) + (dwColorG<<8) + dwColorB`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L194) **binary_expression** `(dwColorR<<16) + (dwColorG<<8)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L194) **binary_expression** `(dwColorR<<16) + (dwColorG<<8) + dwColorB`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L194) **binary_expression** `dwColorG<<8`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L194) **binary_expression** `dwColorR<<16`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L196) **assignment_expression** `m_sVertices[0].dwColor = dwColorR`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L197) **assignment_expression** `m_sVertices[1].dwColor = dwColorR`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L198) **assignment_expression** `m_sVertices[2].dwColor = dwColorR`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L199) **assignment_expression** `m_sVertices[3].dwColor = dwColorR`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L201) **assignment_expression** `m_sVertices[0].vTex.x = nSprite / 4.f`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L201) **binary_expression** `nSprite / 4.f`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L202) **assignment_expression** `m_sVertices[0].vTex.y = nUV/4.f`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L202) **binary_expression** `nUV/4.f`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L204) **assignment_expression** `m_sVertices[1].vTex.x = (nSprite+1) / 4.f`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L204) **binary_expression** `(nSprite+1) / 4.f`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L204) **binary_expression** `nSprite+1`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L205) **assignment_expression** `m_sVertices[1].vTex.y = nUV/4.f`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L205) **binary_expression** `nUV/4.f`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L207) **assignment_expression** `m_sVertices[2].vTex.x = nSprite / 4.f`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L207) **binary_expression** `nSprite / 4.f`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L208) **assignment_expression** `m_sVertices[2].vTex.y = (nUV+1)/4.f`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L208) **binary_expression** `(nUV+1)/4.f`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L208) **binary_expression** `nUV+1`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L210) **assignment_expression** `m_sVertices[3].vTex.x = (nSprite+1) / 4.f`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L210) **binary_expression** `(nSprite+1) / 4.f`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L210) **binary_expression** `nSprite+1`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L211) **assignment_expression** `m_sVertices[3].vTex.y = (nUV+1)/4.f`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L211) **binary_expression** `(nUV+1)/4.f`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L211) **binary_expression** `nUV+1`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L213) **call_expression** `m_pSavedCloudSB->Capture()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L214) **call_expression** `m_pDrawCloudSB->Apply()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L216) **call_expression** `pd3dDevice->SetTexture ( 0, m_pThundersTex )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L218) **call_expression** `pd3dDevice->SetFVF ( VERTEXCOLORTEX::FVF )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L220) **call_expression** `pd3dDevice->DrawPrimitiveUP ( D3DPT_TRIANGLESTRIP, 2, m_sVertices, sizeof(VERTEXCOLORTEX) )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L220) **sizeof_expression** `sizeof(VERTEXCOLORTEX)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L222) **call_expression** `m_pSavedCloudSB->Apply()`


### CCloud::CCloud — [L238–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L238-L248)

`CCloud::CCloud() : m_pCloudTex(NULL), m_pCloudShadowTex(NULL), m_pSrcTex(NULL), m_pSrcTex_45(NULL), m_dwVertexNum(12), m_dwFacesNum(14)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L246) **call_expression** `StringCchCopy( m_szCloudTex, MAX_PATH, "<string>" )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L247) **call_expression** `StringCchCopy( m_szCloudShadowTex, MAX_PATH, "<string>" )`


### CCloud::~CCloud — [L250–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L250-L252)

`CCloud::~CCloud()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CCloud::InitDeviceObjects — [L253–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L253-L259)

`HRESULT CCloud::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L255) **call_expression** `TextureManager::LoadTexture ( m_szCloudTex, pd3dDevice, m_pCloudTex, 0, 0 )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L256) **call_expression** `TextureManager::LoadTexture ( m_szCloudShadowTex, pd3dDevice, m_pCloudShadowTex, 0, 0 )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L258) **return_statement** `return S_OK;`


### CCloud::RestoreDeviceObjects — [L261–458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L261-L458)

`HRESULT CCloud::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L265) **binary_expression** `which<2`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L265) **for_statement** `for( UINT which=0; which<2; which++ )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L265) **init_declarator** `which=0`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L265) **update_expression** `which++`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L267) **call_expression** `pd3dDevice->BeginStateBlock()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L269) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ZWRITEENABLE, FALSE )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L270) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_FOGENABLE, FALSE )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L271) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_LIGHTING, FALSE )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L272) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L273) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_SRCBLEND, D3DBLEND_ONE )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L274) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DESTBLEND, D3DBLEND_ONE )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L276) **call_expression** `pd3dDevice->SetSamplerState ( 0, D3DSAMP_ADDRESSU, D3DTADDRESS_WRAP )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L277) **call_expression** `pd3dDevice->SetSamplerState ( 0, D3DSAMP_ADDRESSV, D3DTADDRESS_WRAP )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L279) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLORARG1, D3DTA_TEXTURE )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L280) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLORARG2, D3DTA_DIFFUSE )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L281) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L283) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_ALPHAOP, D3DTOP_DISABLE )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L285) **binary_expression** `which==0`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L285) **call_expression** `pd3dDevice->EndStateBlock( &m_pSavedCloudSB )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L285) **if_statement** `if( which==0 )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L286) **call_expression** `pd3dDevice->EndStateBlock( &m_pDrawCloudSB )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L289) **binary_expression** `which<2`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L289) **for_statement** `for( UINT which=0; which<2; which++ )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L289) **init_declarator** `which=0`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L289) **update_expression** `which++`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L291) **call_expression** `pd3dDevice->BeginStateBlock()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L293) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ZWRITEENABLE, FALSE )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L294) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_FOGENABLE, FALSE )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L295) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_LIGHTING, FALSE )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L296) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L297) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_SRCBLEND, D3DBLEND_SRCALPHA )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L298) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DESTBLEND, D3DBLEND_INVSRCALPHA )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L300) **call_expression** `pd3dDevice->SetSamplerState ( 0, D3DSAMP_ADDRESSU, D3DTADDRESS_WRAP )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L301) **call_expression** `pd3dDevice->SetSamplerState ( 0, D3DSAMP_ADDRESSV, D3DTADDRESS_WRAP )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L303) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLORARG1, D3DTA_TEXTURE )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L304) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLORARG2, D3DTA_DIFFUSE )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L305) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLOROP, D3DTOP_SELECTARG2 )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L307) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L308) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L309) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_ALPHAOP, D3DTOP_MODULATE )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L311) **binary_expression** `which==0`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L311) **call_expression** `pd3dDevice->EndStateBlock( &m_pSavedCloudShadowSB )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L311) **if_statement** `if( which==0 )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L312) **call_expression** `pd3dDevice->EndStateBlock( &m_pDrawCloudShadowSB )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L315) **binary_expression** `which<2`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L315) **for_statement** `for( UINT which=0; which<2; which++ )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L315) **init_declarator** `which=0`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L315) **update_expression** `which++`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L317) **call_expression** `pd3dDevice->BeginStateBlock()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L319) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ZWRITEENABLE, FALSE )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L320) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_FOGENABLE, FALSE )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L321) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_LIGHTING, FALSE )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L322) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L323) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_BLENDOP, D3DBLENDOP_REVSUBTRACT )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L324) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_SRCBLEND, D3DBLEND_ONE )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L325) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DESTBLEND, D3DBLEND_ONE )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L327) **call_expression** `pd3dDevice->SetSamplerState ( 0, D3DSAMP_ADDRESSU, D3DTADDRESS_WRAP )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L328) **call_expression** `pd3dDevice->SetSamplerState ( 0, D3DSAMP_ADDRESSV, D3DTADDRESS_WRAP )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L330) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLORARG2, D3DTA_DIFFUSE )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L331) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLOROP, D3DTOP_SELECTARG2 )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L333) **binary_expression** `which==0`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L333) **call_expression** `pd3dDevice->EndStateBlock( &m_pSavedCloudBaseSB )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L333) **if_statement** `if( which==0 )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L334) **call_expression** `pd3dDevice->EndStateBlock( &m_pDrawCloudBaseSB )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L337) **assignment_expression** `m_sCloud_1.fScale = 2.0f`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L338) **assignment_expression** `m_sCloud_1.vWind = D3DXVECTOR2 ( 0.0f, 0.0f )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L338) **call_expression** `D3DXVECTOR2 ( 0.0f, 0.0f )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L340) **assignment_expression** `m_sCloud_2.fScale = 4.f`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L341) **assignment_expression** `m_sCloud_2.vWind = D3DXVECTOR2 ( 0.3f, 0.3f )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L341) **call_expression** `D3DXVECTOR2 ( 0.3f, 0.3f )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L343) **assignment_expression** `m_sCloud_3.fScale = 8.f`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L344) **assignment_expression** `m_sCloud_3.vWind = D3DXVECTOR2 ( 0.7f, 0.7f )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L344) **call_expression** `D3DXVECTOR2 ( 0.7f, 0.7f )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L346) **assignment_expression** `m_sCloud_4.fScale = 16.f`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L347) **assignment_expression** `m_sCloud_4.vWind = D3DXVECTOR2 ( 0.6f, 1.0f )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L347) **call_expression** `D3DXVECTOR2 ( 0.6f, 1.0f )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L349) **call_expression** `SAFE_DELETE_ARRAY ( m_pSrcTex )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L350) **assignment_expression** `m_pSrcTex = new D3DXVECTOR2[m_dwVertexNum]`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L350) **new_expression** `new D3DXVECTOR2[m_dwVertexNum]`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L352) **call_expression** `SAFE_DELETE_ARRAY ( m_pSrcTex_45 )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L353) **assignment_expression** `m_pSrcTex_45 = new D3DXVECTOR2[m_dwVertexNum]`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L353) **new_expression** `new D3DXVECTOR2[m_dwVertexNum]`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L356) **call_expression** `SAFE_RELEASE ( m_pCloudVB )`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L357) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L357) **binary_expression** `m_dwVertexNum*sizeof(VERTEXCOLORTEX)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L357) **sizeof_expression** `sizeof(VERTEXCOLORTEX)`
- [L357–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L357-L358) **assignment_expression** `hr = pd3dDevice->CreateVertexBuffer ( m_dwVertexNum*sizeof(VERTEXCOLORTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, VERTEXCOLORTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pCloudVB, NULL )`
- [L357–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L357-L358) **call_expression** `pd3dDevice->CreateVertexBuffer ( m_dwVertexNum*sizeof(VERTEXCOLORTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, VERTEXCOLORTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pCloudVB, NULL )`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L359) **call_expression** `FAILED(hr)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L359) **if_statement** `if( FAILED(hr) )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L361) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L362) **return_statement** `return E_FAIL;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L365) **init_declarator** `fLengthS = 0.1f`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L366) **init_declarator** `fLengthL = 1.0f`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L368) **assignment_expression** `hr = m_pCloudVB->Lock ( 0, 0, (VOID**)&pVertices, 0L )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L368) **call_expression** `m_pCloudVB->Lock ( 0, 0, (VOID**)&pVertices, 0L )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L368) **cast_expression** `(VOID**)&pVertices`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L369) **call_expression** `FAILED(hr)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L369) **if_statement** `if( FAILED(hr) )`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L371) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L372) **return_statement** `return E_FAIL;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L375) **assignment_expression** `pVertices[0].vPos = D3DXVECTOR3 ( -fLengthS, 0.0f, -fLengthL )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L375) **call_expression** `D3DXVECTOR3 ( -fLengthS, 0.0f, -fLengthL )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L375) **unary_expression** `-fLengthL`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L375) **unary_expression** `-fLengthS`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L376) **assignment_expression** `pVertices[1].vPos = D3DXVECTOR3 ( fLengthS, 0.0f, -fLengthL )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L376) **call_expression** `D3DXVECTOR3 ( fLengthS, 0.0f, -fLengthL )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L376) **unary_expression** `-fLengthL`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L378) **assignment_expression** `pVertices[2].vPos = D3DXVECTOR3 ( -fLengthL, 0.0f, -fLengthS )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L378) **call_expression** `D3DXVECTOR3 ( -fLengthL, 0.0f, -fLengthS )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L378) **unary_expression** `-fLengthL`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L378) **unary_expression** `-fLengthS`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L379) **assignment_expression** `pVertices[3].vPos = D3DXVECTOR3 ( -fLengthS, 1.0f, -fLengthS )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L379) **call_expression** `D3DXVECTOR3 ( -fLengthS, 1.0f, -fLengthS )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L379) **unary_expression** `-fLengthS`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L380) **assignment_expression** `pVertices[4].vPos = D3DXVECTOR3 ( fLengthS, 1.0f, -fLengthS )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L380) **call_expression** `D3DXVECTOR3 ( fLengthS, 1.0f, -fLengthS )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L380) **unary_expression** `-fLengthS`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L381) **assignment_expression** `pVertices[5].vPos = D3DXVECTOR3 ( fLengthL, 0.0f, -fLengthS )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L381) **call_expression** `D3DXVECTOR3 ( fLengthL, 0.0f, -fLengthS )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L381) **unary_expression** `-fLengthS`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L383) **assignment_expression** `pVertices[6].vPos = D3DXVECTOR3 ( -fLengthL, 0.0f, fLengthS )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L383) **call_expression** `D3DXVECTOR3 ( -fLengthL, 0.0f, fLengthS )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L383) **unary_expression** `-fLengthL`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L384) **assignment_expression** `pVertices[7].vPos = D3DXVECTOR3 ( -fLengthS, 1.0f, fLengthS )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L384) **call_expression** `D3DXVECTOR3 ( -fLengthS, 1.0f, fLengthS )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L384) **unary_expression** `-fLengthS`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L385) **assignment_expression** `pVertices[8].vPos = D3DXVECTOR3 ( fLengthS, 1.0f, fLengthS )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L385) **call_expression** `D3DXVECTOR3 ( fLengthS, 1.0f, fLengthS )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L386) **assignment_expression** `pVertices[9].vPos = D3DXVECTOR3 ( fLengthL, 0.0f, fLengthS )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L386) **call_expression** `D3DXVECTOR3 ( fLengthL, 0.0f, fLengthS )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L388) **assignment_expression** `pVertices[10].vPos = D3DXVECTOR3 ( -fLengthS, 0.0f, fLengthL )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L388) **call_expression** `D3DXVECTOR3 ( -fLengthS, 0.0f, fLengthL )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L388) **unary_expression** `-fLengthS`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L389) **assignment_expression** `pVertices[11].vPos = D3DXVECTOR3 ( fLengthS, 0.0f, fLengthL )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L389) **call_expression** `D3DXVECTOR3 ( fLengthS, 0.0f, fLengthL )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L393) **binary_expression** `D3DX_PI*0.25f`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L393) **call_expression** `D3DXMatrixRotationY ( &matRotate, D3DX_PI*0.25f )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L395) **binary_expression** `(RANDOM_POS*2.f)+1.f`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L395) **binary_expression** `RANDOM_POS*2.f`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L395) **init_declarator** `fHana = (RANDOM_POS*2.f)+1.f`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L396) **assignment_expression** `fHana = 1.f`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L398) **binary_expression** `i<m_dwVertexNum`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L398) **for_statement** `for ( DWORD i=0; i<m_dwVertexNum; ++i )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L398) **init_declarator** `i=0`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L398) **update_expression** `++i`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L400) **assignment_expression** `pVertices[i].cColor = 0x00ffffff`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L401) **assignment_expression** `pVertices[i].vTex = D3DXVECTOR2 ( (pVertices[i].vPos.x+fLengthL)/(fLengthL*2.f), (pVertices[i].vPos.z+fLengthL)/(fLengthL*2.f) )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L401) **binary_expression** `(pVertices[i].vPos.x+fLengthL)/(fLengthL*2.f)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L401) **binary_expression** `(pVertices[i].vPos.z+fLengthL)/(fLengthL*2.f)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L401) **binary_expression** `fLengthL*2.f`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L401) **binary_expression** `pVertices[i].vPos.x+fLengthL`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L401) **binary_expression** `pVertices[i].vPos.z+fLengthL`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L401) **call_expression** `D3DXVECTOR2 ( (pVertices[i].vPos.x+fLengthL)/(fLengthL*2.f), (pVertices[i].vPos.z+fLengthL)/(fLengthL*2.f) )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L402) **assignment_expression** `m_pSrcTex[i] = pVertices[i].vTex`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L404) **call_expression** `D3DXVec3TransformCoord ( &vRotate, &pVertices[i].vPos, &matRotate )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L405) **assignment_expression** `m_pSrcTex_45[i] = D3DXVECTOR2 ( (vRotate.x+fLengthL)/(fLengthL*2.f), (vRotate.z+fLengthL)/(fLengthL*2.f*fHana) )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L405) **binary_expression** `(vRotate.x+fLengthL)/(fLengthL*2.f)`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L405) **binary_expression** `(vRotate.z+fLengthL)/(fLengthL*2.f*fHana)`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L405) **binary_expression** `fLengthL*2.f`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L405) **binary_expression** `fLengthL*2.f*fHana`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L405) **binary_expression** `vRotate.x+fLengthL`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L405) **binary_expression** `vRotate.z+fLengthL`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L405) **call_expression** `D3DXVECTOR2 ( (vRotate.x+fLengthL)/(fLengthL*2.f), (vRotate.z+fLengthL)/(fLengthL*2.f*fHana) )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L408) **assignment_expression** `pVertices[3].cColor = 0xffffffff`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L409) **assignment_expression** `pVertices[4].cColor = 0xffffffff`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L410) **assignment_expression** `pVertices[7].cColor = 0xffffffff`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L411) **assignment_expression** `pVertices[8].cColor = 0xffffffff`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L413) **call_expression** `m_pCloudVB->Unlock ()`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L416) **call_expression** `SAFE_RELEASE ( m_pCloudIB )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L417) **assignment_expression** `hr = pd3dDevice->CreateIndexBuffer ( 3*m_dwFacesNum*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pCloudIB, NULL )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L417) **binary_expression** `3*m_dwFacesNum`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L417) **binary_expression** `3*m_dwFacesNum*sizeof(WORD)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L417) **call_expression** `pd3dDevice->CreateIndexBuffer ( 3*m_dwFacesNum*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pCloudIB, NULL )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L417) **sizeof_expression** `sizeof(WORD)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L418) **call_expression** `FAILED(hr)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L418) **if_statement** `if( FAILED(hr) )`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L420) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L421) **return_statement** `return E_FAIL;`
- [L424–440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L424-L440) **init_declarator** `wFACES[]=//3*m_dwFacesNum] = { 0,3,2, 0,1,3, 1,4,3, 1,5,4, 2,3,6, //5 3,7,6, 3,4,7, 4,8,7, 4,5,8, 5,9,8, //10 6,7,10, 7,8,10, 8,11,10, 8,9,11, }`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L442) **assignment_expression** `hr = m_pCloudIB->Lock( 0, 0, (VOID**)&pIndices, 0L )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L442) **call_expression** `m_pCloudIB->Lock( 0, 0, (VOID**)&pIndices, 0L )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L442) **cast_expression** `(VOID**)&pIndices`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L443) **call_expression** `FAILED(hr)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L443) **if_statement** `if( FAILED(hr) )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L445) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L446) **return_statement** `return E_FAIL;`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L449) **binary_expression** `i<m_dwFacesNum`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L449) **for_statement** `for ( DWORD i=0; i<m_dwFacesNum; ++i )`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L449) **init_declarator** `i=0`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L449) **update_expression** `++i`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L451) **assignment_expression** `*pIndices++ = (WORD)(wFACES[i*3+0])`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L451) **binary_expression** `i*3`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L451) **binary_expression** `i*3+0`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L451) **call_expression** `(WORD)(wFACES[i*3+0])`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L451) **update_expression** `pIndices++`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L452) **assignment_expression** `*pIndices++ = (WORD)(wFACES[i*3+1])`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L452) **binary_expression** `i*3`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L452) **binary_expression** `i*3+1`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L452) **call_expression** `(WORD)(wFACES[i*3+1])`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L452) **update_expression** `pIndices++`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L453) **assignment_expression** `*pIndices++ = (WORD)(wFACES[i*3+2])`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L453) **binary_expression** `i*3`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L453) **binary_expression** `i*3+2`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L453) **call_expression** `(WORD)(wFACES[i*3+2])`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L453) **update_expression** `pIndices++`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L455) **call_expression** `m_pCloudIB->Unlock ()`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L457) **return_statement** `return S_OK;`


### CCloud::InvalidateDeviceObjects — [L460–476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L460-L476)

`HRESULT CCloud::InvalidateDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L462) **call_expression** `SAFE_RELEASE( m_pSavedCloudSB )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L463) **call_expression** `SAFE_RELEASE( m_pDrawCloudSB )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L464) **call_expression** `SAFE_RELEASE( m_pSavedCloudShadowSB )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L465) **call_expression** `SAFE_RELEASE( m_pDrawCloudShadowSB )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L466) **call_expression** `SAFE_RELEASE( m_pSavedCloudBaseSB )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L467) **call_expression** `SAFE_RELEASE( m_pDrawCloudBaseSB )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L469) **call_expression** `SAFE_DELETE_ARRAY ( m_pSrcTex )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L470) **call_expression** `SAFE_DELETE_ARRAY ( m_pSrcTex_45 )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L472) **call_expression** `SAFE_RELEASE ( m_pCloudVB )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L473) **call_expression** `SAFE_RELEASE ( m_pCloudIB )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L475) **return_statement** `return S_OK;`


### CCloud::DeleteDeviceObjects — [L478–484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L478-L484)

`HRESULT CCloud::DeleteDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L480) **call_expression** `TextureManager::ReleaseTexture( m_szCloudTex, m_pCloudTex )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L481) **call_expression** `TextureManager::ReleaseTexture( m_szCloudShadowTex, m_pCloudShadowTex )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L483) **return_statement** `return S_OK;`


### CCloud::FrameMove — [L486–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L486-L489)

`HRESULT CCloud::FrameMove ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L488) **return_statement** `return S_OK;`


### CCloud::Render — [L491–579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L491-L579)

`HRESULT CCloud::Render ( LPDIRECT3DDEVICEQ pd3dDevice, BOOL bReflect )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L497) **init_declarator** `fFogScaleXZ = 100000.f`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L498) **init_declarator** `fFogScaleY = 12000.f`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L499) **call_expression** `D3DXMatrixScaling ( &matScale, fFogScaleXZ, fFogScaleY, fFogScaleXZ )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L500) **call_expression** `D3DXMatrixMultiply ( &matWorld, &matScale, &DxSkyMan::m_matWorld )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L501) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, &matWorld )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L503) **call_expression** `CloudRender_Part ( pd3dDevice, m_sCloud_3, m_pSrcTex )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L503) **if_statement** `if ( bReflect )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L504) **call_expression** `CloudRender_Part ( pd3dDevice, m_sCloud_2, m_pSrcTex )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L506) **assignment_expression** `matScale._42 -= 20.f`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L507) **call_expression** `D3DXMatrixMultiply ( &matWorld, &matScale, &DxSkyMan::m_matWorld )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L508) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, &matWorld )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L509) **call_expression** `CloudRender_Part ( pd3dDevice, m_sCloud_3, m_pSrcTex_45 )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L509) **if_statement** `if ( !bReflect )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L509) **unary_expression** `!bReflect`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L511) **call_expression** `GLPeriod::GetInstance()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L511) **call_expression** `GLPeriod::GetInstance().GetBlendFact()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L511) **init_declarator** `fBlendFact = GLPeriod::GetInstance().GetBlendFact()`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L512) **binary_expression** `(fBlendFact*100.f)+40.f`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L512) **binary_expression** `fBlendFact*100.f`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L512) **call_expression** `(DWORD)((fBlendFact*100.f)+40.f)`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L512) **init_declarator** `dwCloudyColor = (DWORD)((fBlendFact*100.f)+40.f)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L514) **assignment_expression** `matScale._42 -= 100.f`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L515) **call_expression** `D3DXMatrixMultiply ( &matWorld, &matScale, &DxSkyMan::m_matWorld )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L516) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, &matWorld )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L517) **if_statement** `if ( bReflect )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L519) **assignment_expression** `dwCloudyColor = (DWORD)((fBlendFact*100.f)+40.f)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L519) **binary_expression** `(fBlendFact*100.f)+40.f`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L519) **binary_expression** `fBlendFact*100.f`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L519) **call_expression** `(DWORD)((fBlendFact*100.f)+40.f)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L520) **call_expression** `CloudShadowRender_Part ( pd3dDevice, m_sCloud_3, m_pSrcTex, dwCloudyColor )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L524) **assignment_expression** `dwCloudyColor = (DWORD)((fBlendFact*100.f)+40.f)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L524) **binary_expression** `(fBlendFact*100.f)+40.f`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L524) **binary_expression** `fBlendFact*100.f`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L524) **call_expression** `(DWORD)((fBlendFact*100.f)+40.f)`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L525) **call_expression** `CloudShadowRender_Part ( pd3dDevice, m_sCloud_2, m_pSrcTex, dwCloudyColor )`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L528) **assignment_expression** `matScale._42 -= 20.f`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L529) **call_expression** `D3DXMatrixMultiply ( &matWorld, &matScale, &DxSkyMan::m_matWorld )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L530) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, &matWorld )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L531) **call_expression** `CloudShadowRender_Part ( pd3dDevice, m_sCloud_3, m_pSrcTex_45, dwCloudyColor )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L531) **if_statement** `if ( !bReflect )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L531) **unary_expression** `!bReflect`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L533) **binary_expression** `fBlendFact-0.5f`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L533) **binary_expression** `fabsf(fBlendFact-0.5f)*2.f`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L533) **call_expression** `fabsf(fBlendFact-0.5f)`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L533) **init_declarator** `fFact = fabsf(fBlendFact-0.5f)*2.f`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L534) **binary_expression** `1.f - fFact`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L534) **init_declarator** `fSrcFact = 1.f - fFact`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L540) **binary_expression** `m_fWeatherRate>0.f`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L540) **if_statement** `if ( (m_fWeatherRate>0.f) )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L543) **binary_expression** `fBlendFact-0.5f`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L543) **binary_expression** `fabsf(fBlendFact-0.5f)*2.f`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L543) **call_expression** `fabsf(fBlendFact-0.5f)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L543) **init_declarator** `fFact = fabsf(fBlendFact-0.5f)*2.f`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L544) **binary_expression** `1.f - fFact`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L544) **init_declarator** `fSrcFact = 1.f - fFact`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L546) **assignment_expression** `fSrcFact = fSrcFact - m_fWeatherRate`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L546) **binary_expression** `fSrcFact - m_fWeatherRate`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L547) **assignment_expression** `fSrcFact = 0.f`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L547) **binary_expression** `fSrcFact < 0.f`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L547) **if_statement** `if ( fSrcFact < 0.f )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L549) **binary_expression** `GLPeriod::GetInstance().GetHour() < 12`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L549) **call_expression** `GLPeriod::GetInstance()`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L549) **call_expression** `GLPeriod::GetInstance().GetHour()`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L549) **if_statement** `if ( GLPeriod::GetInstance().GetHour() < 12 ) // 새벽녁`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L551) **assignment_expression** `dwColorR = (DWORD)(255.f*fSrcFact)`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L551) **binary_expression** `255.f*fSrcFact`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L551) **call_expression** `(DWORD)(255.f*fSrcFact)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L552) **assignment_expression** `dwColorG = (DWORD)(255.f*fSrcFact)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L552) **binary_expression** `255.f*fSrcFact`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L552) **call_expression** `(DWORD)(255.f*fSrcFact)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L553) **assignment_expression** `dwColorB = (DWORD)(0.f*fSrcFact)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L553) **binary_expression** `0.f*fSrcFact`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L553) **call_expression** `(DWORD)(0.f*fSrcFact)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L557) **assignment_expression** `dwColorR = (DWORD)(255.f*fSrcFact)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L557) **binary_expression** `255.f*fSrcFact`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L557) **call_expression** `(DWORD)(255.f*fSrcFact)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L558) **assignment_expression** `dwColorG = (DWORD)(255.f*fSrcFact)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L558) **binary_expression** `255.f*fSrcFact`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L558) **call_expression** `(DWORD)(255.f*fSrcFact)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L559) **assignment_expression** `dwColorB = (DWORD)(0.f*fSrcFact)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L559) **binary_expression** `0.f*fSrcFact`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L559) **call_expression** `(DWORD)(0.f*fSrcFact)`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L562) **assignment_expression** `dwColorR += 100`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L563) **assignment_expression** `dwColorG += 100`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L564) **assignment_expression** `dwColorB += 100`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L566) **assignment_expression** `dwColorR = 255`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L566) **binary_expression** `dwColorR > 255`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L566) **if_statement** `if ( dwColorR > 255 )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L567) **assignment_expression** `dwColorG = 255`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L567) **binary_expression** `dwColorG > 255`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L567) **if_statement** `if ( dwColorG > 255 )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L568) **assignment_expression** `dwColorB = 255`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L568) **binary_expression** `dwColorB > 255`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L568) **if_statement** `if ( dwColorB > 255 )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L570) **assignment_expression** `matScale._42 -= 30.f`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L571) **call_expression** `D3DXMatrixMultiply ( &matWorld, &matScale, &DxSkyMan::m_matWorld )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L572) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, &matWorld )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L573) **assignment_expression** `dwCloudyColor = (dwColorR<<16) + (dwColorG<<8) + dwColorB`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L573) **binary_expression** `(dwColorR<<16) + (dwColorG<<8)`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L573) **binary_expression** `(dwColorR<<16) + (dwColorG<<8) + dwColorB`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L573) **binary_expression** `dwColorG<<8`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L573) **binary_expression** `dwColorR<<16`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L574) **call_expression** `CloudyRender_Part ( pd3dDevice, m_sCloud_2, dwCloudyColor )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L574) **if_statement** `if ( bReflect )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L575) **call_expression** `CloudyRender_Part ( pd3dDevice, m_sCloud_1, dwCloudyColor )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L578) **return_statement** `return S_OK;`


### CCloud::SetData — [L581–586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L581-L586)

`void CCloud::SetData ( float fElapsedTime, D3DXVECTOR3 vSkyCenter, float fWeatherRate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L583) **assignment_expression** `m_fElapsedTime = fElapsedTime`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L584) **assignment_expression** `m_vSkyCenter = vSkyCenter`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L585) **assignment_expression** `m_fWeatherRate = fWeatherRate`


### CCloud::CloudRender_Reflect — [L588–643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L588-L643)

`void CCloud::CloudRender_Reflect ( LPDIRECT3DDEVICEQ pd3dDevice, CLOUD_OPTION& sCloud )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L593) **call_expression** `D3DXMatrixIdentity ( &matScale )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L594) **init_declarator** `fFogScaleXZ = 100000.f`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L595) **init_declarator** `fFogScaleY = 12000.f`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L596) **call_expression** `D3DXMatrixScaling ( &matScale, fFogScaleXZ, fFogScaleY, fFogScaleXZ )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L598) **assignment_expression** `matScale._41 = m_vSkyCenter.x`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L599) **assignment_expression** `matScale._42 = m_vSkyCenter.y`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L600) **assignment_expression** `matScale._43 = m_vSkyCenter.z`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L602) **call_expression** `D3DXMatrixMultiply ( &matWorld, &matScale, &DxSkyMan::m_matWorld )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L603) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, &matWorld )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L608) **binary_expression** `255.f*0.5f`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L608) **call_expression** `(DWORD)(255.f*0.5f)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L608) **init_declarator** `dwColor = (DWORD)(255.f*0.5f)`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L609) **assignment_expression** `dwColor = 0xff000000 + (dwColor<<16) + (dwColor<<8) + dwColor`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L609) **binary_expression** `0xff000000 + (dwColor<<16)`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L609) **binary_expression** `0xff000000 + (dwColor<<16) + (dwColor<<8)`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L609) **binary_expression** `0xff000000 + (dwColor<<16) + (dwColor<<8) + dwColor`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L609) **binary_expression** `dwColor<<16`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L609) **binary_expression** `dwColor<<8`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L611) **assignment_expression** `hr = m_pCloudVB->Lock ( 0, 0, (VOID**)&pVertices, 0L )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L611) **call_expression** `m_pCloudVB->Lock ( 0, 0, (VOID**)&pVertices, 0L )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L611) **cast_expression** `(VOID**)&pVertices`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L612) **call_expression** `FAILED(hr)`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L612) **if_statement** `if( FAILED(hr) )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L614) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L615) **return_statement** `return;`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L618) **binary_expression** `i<m_dwVertexNum`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L618) **for_statement** `for ( DWORD i=0; i<m_dwVertexNum; i++ )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L618) **init_declarator** `i=0`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L618) **update_expression** `i++`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L620) **assignment_expression** `pVertices[i].cColor = 0x00000000`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L621) **assignment_expression** `pVertices[i].vTex = m_pSrcTex[i]*sCloud.fScale`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L621) **binary_expression** `m_pSrcTex[i]*sCloud.fScale`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L624) **assignment_expression** `pVertices[3].cColor = dwColor`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L625) **assignment_expression** `pVertices[4].cColor = dwColor`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L626) **assignment_expression** `pVertices[7].cColor = dwColor`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L627) **assignment_expression** `pVertices[8].cColor = dwColor`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L629) **call_expression** `m_pCloudVB->Unlock ()`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L631) **call_expression** `m_pSavedCloudSB->Capture()`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L632) **call_expression** `m_pDrawCloudSB->Apply()`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L634) **call_expression** `pd3dDevice->SetFVF ( VERTEXCOLORTEX::FVF )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L635) **call_expression** `pd3dDevice->SetStreamSource ( 0, m_pCloudVB, 0, sizeof(VERTEXCOLORTEX) )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L635) **sizeof_expression** `sizeof(VERTEXCOLORTEX)`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L636) **call_expression** `pd3dDevice->SetIndices ( m_pCloudIB )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L638) **call_expression** `pd3dDevice->SetTexture ( 0, m_pCloudShadowTex )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L640) **call_expression** `pd3dDevice->DrawIndexedPrimitive( D3DPT_TRIANGLELIST, 0, 0, m_dwVertexNum, 0, m_dwFacesNum )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L642) **call_expression** `m_pSavedCloudSB->Apply()`


### CCloud::CloudRender_Base — [L645–686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L645-L686)

`void CCloud::CloudRender_Base ( LPDIRECT3DDEVICEQ pd3dDevice, CLOUD_OPTION& sCloud )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L651) **binary_expression** `255.f*0.5f`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L651) **call_expression** `(DWORD)(255.f*0.5f)`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L651) **init_declarator** `dwColor = (DWORD)(255.f*0.5f)`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L652) **assignment_expression** `dwColor = 0xff000000 + (dwColor<<16) + (dwColor<<8) + dwColor`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L652) **binary_expression** `0xff000000 + (dwColor<<16)`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L652) **binary_expression** `0xff000000 + (dwColor<<16) + (dwColor<<8)`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L652) **binary_expression** `0xff000000 + (dwColor<<16) + (dwColor<<8) + dwColor`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L652) **binary_expression** `dwColor<<16`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L652) **binary_expression** `dwColor<<8`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L654) **assignment_expression** `hr = m_pCloudVB->Lock ( 0, 0, (VOID**)&pVertices, 0L )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L654) **call_expression** `m_pCloudVB->Lock ( 0, 0, (VOID**)&pVertices, 0L )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L654) **cast_expression** `(VOID**)&pVertices`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L655) **call_expression** `FAILED(hr)`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L655) **if_statement** `if( FAILED(hr) )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L657) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L658) **return_statement** `return;`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L661) **binary_expression** `i<m_dwVertexNum`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L661) **for_statement** `for ( DWORD i=0; i<m_dwVertexNum; i++ )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L661) **init_declarator** `i=0`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L661) **update_expression** `i++`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L663) **assignment_expression** `pVertices[i].cColor = 0x00000000`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L664) **assignment_expression** `pVertices[i].vTex = m_pSrcTex[i]*sCloud.fScale`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L664) **binary_expression** `m_pSrcTex[i]*sCloud.fScale`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L667) **assignment_expression** `pVertices[3].cColor = dwColor`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L668) **assignment_expression** `pVertices[4].cColor = dwColor`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L669) **assignment_expression** `pVertices[7].cColor = dwColor`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L670) **assignment_expression** `pVertices[8].cColor = dwColor`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L672) **call_expression** `m_pCloudVB->Unlock ()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L674) **call_expression** `m_pSavedCloudSB->Capture()`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L675) **call_expression** `m_pDrawCloudSB->Apply()`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L677) **call_expression** `pd3dDevice->SetFVF ( VERTEXCOLORTEX::FVF )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L678) **call_expression** `pd3dDevice->SetStreamSource ( 0, m_pCloudVB, 0, sizeof(VERTEXCOLORTEX) )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L678) **sizeof_expression** `sizeof(VERTEXCOLORTEX)`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L679) **call_expression** `pd3dDevice->SetIndices ( m_pCloudIB )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L681) **call_expression** `pd3dDevice->SetTexture ( 0, m_pCloudShadowTex )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L683) **call_expression** `pd3dDevice->DrawIndexedPrimitive ( D3DPT_TRIANGLELIST, 0, 0, m_dwVertexNum, 0, m_dwFacesNum )`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L685) **call_expression** `m_pSavedCloudSB->Apply()`


### CCloud::CloudRender_Part — [L688–732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L688-L732)

`void CCloud::CloudRender_Part ( LPDIRECT3DDEVICEQ pd3dDevice, CLOUD_OPTION& sCloud, D3DXVECTOR2* pTex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L694) **assignment_expression** `sCloud.vAddMove += sCloud.vWind*m_fElapsedTime*0.001f`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L694) **binary_expression** `sCloud.vWind*m_fElapsedTime`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L694) **binary_expression** `sCloud.vWind*m_fElapsedTime*0.001f`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L696) **call_expression** `GetSkyColor ()`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L696) **init_declarator** `dwColor = GetSkyColor ()`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L698) **assignment_expression** `hr = m_pCloudVB->Lock ( 0, 0, (VOID**)&pVertices, 0L )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L698) **call_expression** `m_pCloudVB->Lock ( 0, 0, (VOID**)&pVertices, 0L )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L698) **cast_expression** `(VOID**)&pVertices`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L699) **call_expression** `FAILED(hr)`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L699) **if_statement** `if( FAILED(hr) )`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L701) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L702) **return_statement** `return;`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L705) **binary_expression** `i<m_dwVertexNum`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L705) **for_statement** `for ( DWORD i=0; i<m_dwVertexNum; i++ )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L705) **init_declarator** `i=0`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L705) **update_expression** `i++`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L707) **assignment_expression** `pVertices[i].cColor = dwColor`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L708) **assignment_expression** `pVertices[i].vTex = (pTex[i]+sCloud.vAddMove)*sCloud.fScale`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L708) **binary_expression** `(pTex[i]+sCloud.vAddMove)*sCloud.fScale`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L708) **binary_expression** `pTex[i]+sCloud.vAddMove`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L712) **assignment_expression** `dwColor += 0xff000000`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L713) **assignment_expression** `pVertices[3].cColor = dwColor`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L714) **assignment_expression** `pVertices[4].cColor = dwColor`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L715) **assignment_expression** `pVertices[7].cColor = dwColor`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L716) **assignment_expression** `pVertices[8].cColor = dwColor`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L718) **call_expression** `m_pCloudVB->Unlock ()`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L720) **call_expression** `m_pSavedCloudShadowSB->Capture()`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L721) **call_expression** `m_pDrawCloudShadowSB->Apply()`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L723) **call_expression** `pd3dDevice->SetFVF ( VERTEXCOLORTEX::FVF )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L724) **call_expression** `pd3dDevice->SetStreamSource ( 0, m_pCloudVB, 0, sizeof(VERTEXCOLORTEX) )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L724) **sizeof_expression** `sizeof(VERTEXCOLORTEX)`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L725) **call_expression** `pd3dDevice->SetIndices ( m_pCloudIB )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L727) **call_expression** `pd3dDevice->SetTexture ( 0, m_pCloudTex )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L729) **call_expression** `pd3dDevice->DrawIndexedPrimitive ( D3DPT_TRIANGLELIST, 0, 0, m_dwVertexNum, 0, m_dwFacesNum )`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L731) **call_expression** `m_pSavedCloudShadowSB->Apply()`


### CCloud::CloudShadowRender_Part — [L734–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L734-L778)

`void CCloud::CloudShadowRender_Part ( LPDIRECT3DDEVICEQ pd3dDevice, CLOUD_OPTION& sCloud, D3DXVECTOR2* pTex, DWORD dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp#L740) **assignment_expression** `sCloud.vAddMove += sCloud.vWind*m_fElapsedTime*0.001f`
