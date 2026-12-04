# RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp — part 1

[Back to file index](DxEffectWaterLight.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L6) `../Meshs/DxFrameMesh.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxFrameMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L8) `../DxEffect/DxEffectMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L9) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L10) `./dxeffectwaterlight.h` — relative-casefold: [RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.h)


## Types, fields, declarations, enumerators and macros
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L14-L15) **preproc_def** `#define new DEBUG_NEW`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L17) **declaration** `const DWORD DxEffectWaterLight::VERTEX::FVF = D3DFVF_XYZ\|D3DFVF_NORMAL\|D3DFVF_TEX1;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L18) **declaration** `const DWORD DxEffectWaterLight::WATERVERTEX::FVF = D3DFVF_XYZ\|D3DFVF_DIFFUSE\|D3DFVF_TEX2;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L19) **declaration** `const DWORD DxEffectWaterLight::TYPEID = DEF_EFFECT_WATERLIGHT;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L20) **declaration** `const DWORD DxEffectWaterLight::VERSION = 0x00000101;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L21) **declaration** `const char DxEffectWaterLight::NAME[] = "<string>";`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L22) **declaration** `const DWORD DxEffectWaterLight::FLAG = _EFF_REPLACE;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L66) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectWaterLight::m_pSavedStateBlock = NULL;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L67) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectWaterLight::m_pEffectStateBlock = NULL;`


## Conditional compilation and directives
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L13) `#ifdef _DEBUG`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L14) `#define new DEBUG_NEW`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L15) `#endif`


## Function list
- [L24–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L24-L29) `void DxEffectWaterLight::GetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer )` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L31–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L31-L64) `void DxEffectWaterLight::SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L73–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L73-L108) `DxEffectWaterLight::DxEffectWaterLight() : m_bBaseRender(false), m_fVel(1.f), m_fScale(0.7f), m_vDir(D3DXVECTOR3(1.f,0.f,1.f)), m_vColor(255,255,255), // 컬러 m_iAlphaUp(0), // 알파 값 UP m_iAlphaMiddle(100), // 알파 값 Middle m_iAlphaDown(0), // 알파 값 DOWN m_fMaxX(0.f), m_fMinX(0.f), m_fMaxY(0.f), m_fMinY(0.f), m_fMaxZ(0.f), m_fMinZ(0.f), m_pVB(NULL), m_pIB(NULL), m_dwVertices(0), m_dwFaces(0), m_pDiffVertex(NULL), // 저장 - 디퓨즈..~? m_pDiffNum(0), // 저장 - 디퓨즈..~? m_pddsTexMove(NULL), m_pddsTexRotate(NULL), m_fElapsedTime(0.f), m_fTime(0.f), m_pTexUV(NULL), m_vAddTex1(D3DXVECTOR2(0.f,0.f)), m_vAddTex2(D3DXVECTOR2(0.f,0.f)), m_fHighHeight(0.0f), m_fLowerHeight(0.0f)` → [`DxEffectWaterLight`](../../../symbols/cb.md#sym-cb156da0f85e79be81ecda0ce305db219c0b0638)
- [L110–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L110-L118) `DxEffectWaterLight::~DxEffectWaterLight()` → [`~DxEffectWaterLight`](../../../symbols/a2.md#sym-a224a1be02cf1a915d9fe21d2dfb8b369eab2944)
- [L121–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L121-L146) `HRESULT DxEffectWaterLight::AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToDxFrameChild`](../../../symbols/53.md#sym-5337b44d3f90da77b652a4a8a81542886770914a)
- [L148–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L148-L165) `HRESULT DxEffectWaterLight::AdaptToDxFrame ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToDxFrame`](../../../symbols/69.md#sym-6992f3a9dc72d196c937f018edfee4142436b173)
- [L167–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L167-L181) `HRESULT DxEffectWaterLight::AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToEffList`](../../../symbols/28.md#sym-289344593b5a9a34cce4b7009d856a4015745fad)
- [L183–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L183-L206) `HRESULT DxEffectWaterLight::CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`CreateDevice`](../../../symbols/de.md#sym-de276deff051fa8de7db996639006882912c22cb)
- [L208–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L208-L214) `HRESULT DxEffectWaterLight::ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`ReleaseDevice`](../../../symbols/f9.md#sym-f949418f7280417adfaf7ab0ddc3a64d3d8a5daa)
- [L216–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L216-L225) `HRESULT DxEffectWaterLight::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L227–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L227-L233) `HRESULT DxEffectWaterLight::DeleteDeviceObjects ()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L235–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L235-L241) `HRESULT DxEffectWaterLight::FrameMove ( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L243–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L243-L290) `HRESULT DxEffectWaterLight::Render ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L292–401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L292-L401) `HRESULT DxEffectWaterLight::CloneWaterLight ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs )` → [`CloneWaterLight`](../../../symbols/4e.md#sym-4ebc9b82f4a986b487664dbcabaa09b14efd3b52)
- [L403–431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L403-L431) `HRESULT DxEffectWaterLight::UpdateWater ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`UpdateWater`](../../../symbols/29.md#sym-29091561d438d21e72dea2771fd97541491441d1)
- [L433–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L433-L463) `HRESULT DxEffectWaterLight::ReMakeWaterLight ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`ReMakeWaterLight`](../../../symbols/f9.md#sym-f9f2c19c0336d6a5d6d83d7c4c190e3bf8442369)
- [L465–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L465-L501) `void DxEffectWaterLight::SaveBuffer ( CSerialFile &SFile )` → [`SaveBuffer`](../../../symbols/25.md#sym-2548dab62d65c365a02b6dcd1a7d43ae1883799e)
- [L503–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L503-L594) `void DxEffectWaterLight::LoadBufferSet ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice )` → [`LoadBufferSet`](../../../symbols/0e.md#sym-0e0f2a8897ed1bb85dd2d37cedd550cfd02053b5)
- [L596–675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L596-L675) `void DxEffectWaterLight::LoadBuffer ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice )` → [`LoadBuffer`](../../../symbols/e5.md#sym-e55cb03c22c824b15885b92c98bef547f38ae5c8)
- [L677–766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L677-L766) `HRESULT DxEffectWaterLight::CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice )` → [`CloneData`](../../../symbols/5e.md#sym-5ed6fd017e6d0cc4aff6142221afb592bb7ecff9)
- [L768–793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L768-L793) `HRESULT DxEffectWaterLight::SetBoundBox ( LPD3DXMESH pMesh )` → [`SetBoundBox`](../../../symbols/06.md#sym-0688a755f413232239d8478fa699f1b27d6f68c9)
- [L795–809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L795-L809) `void DxEffectWaterLight::GetAABBSize( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )` → [`GetAABBSize`](../../../symbols/89.md#sym-8957c64d8b540f246f788b13ea31481167306ef6)
- [L812–820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L812-L820) `BOOL DxEffectWaterLight::IsDetectDivision( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )` → [`IsDetectDivision`](../../../symbols/2d.md#sym-2d006c0c2da7b27b8fd5feb142463cbc1b79c503)


### DxEffectWaterLight::GetProperty — [L24–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L24-L29)

`void DxEffectWaterLight::GetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L26) **assignment_expression** `pProp = (PBYTE) &m_Property`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L26) **binary_expression** `(PBYTE) &m_Property`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L27) **assignment_expression** `dwSize = sizeof(WATERLIGHT_PROPERTY)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L27) **sizeof_expression** `sizeof(WATERLIGHT_PROPERTY)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L28) **assignment_expression** `dwVer = VERSION`


### DxEffectWaterLight::SetProperty — [L31–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L31-L64)

`void DxEffectWaterLight::SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L33) **binary_expression** `dwSize==sizeof(WATERLIGHT_PROPERTY_100)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L33) **binary_expression** `dwVer==0x100`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L33) **binary_expression** `dwVer==0x100 && dwSize==sizeof(WATERLIGHT_PROPERTY_100)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L33) **if_statement** `if ( dwVer==0x100 && dwSize==sizeof(WATERLIGHT_PROPERTY_100) )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L33) **sizeof_expression** `sizeof(WATERLIGHT_PROPERTY_100)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L35) **cast_expression** `(WATERLIGHT_PROPERTY_100*)pProp`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L35) **init_declarator** `Property100 = *((WATERLIGHT_PROPERTY_100*)pProp)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L37) **assignment_expression** `m_Property.m_bBaseRender = Property100.m_bBaseRender`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L38) **assignment_expression** `m_Property.m_fScale = Property100.m_fScale`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L39) **assignment_expression** `m_Property.m_fVel = Property100.m_fVel`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L40) **assignment_expression** `m_Property.m_iAlphaDown = Property100.m_iAlphaDown`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L41) **assignment_expression** `m_Property.m_iAlphaMiddle = Property100.m_iAlphaMiddle`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L42) **assignment_expression** `m_Property.m_iAlphaUp = Property100.m_iAlphaUp`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L43) **assignment_expression** `m_Property.m_vColor = Property100.m_vColor`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L44) **assignment_expression** `m_Property.m_vDir = Property100.m_vDir`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L46) **call_expression** `StringCchCopy( m_Property.m_szTexMove, MAX_PATH, Property100.m_szTexMove )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L47) **call_expression** `StringCchCopy( m_Property.m_szTexRotate, MAX_PATH, Property100.m_szTexRotate )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L49) **assignment_expression** `m_Property.m_fMaxX = 0.f`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L50) **assignment_expression** `m_Property.m_fMinX = 0.f`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L51) **assignment_expression** `m_Property.m_fMaxY = 0.f`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L52) **assignment_expression** `m_Property.m_fMinY = 0.f`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L53) **assignment_expression** `m_Property.m_fMaxZ = 0.f`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L54) **assignment_expression** `m_Property.m_fMinZ = 0.f`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L56) **binary_expression** `dwSize==sizeof(WATERLIGHT_PROPERTY)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L56) **binary_expression** `dwVer==VERSION`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L56) **binary_expression** `dwVer==VERSION && dwSize==sizeof(WATERLIGHT_PROPERTY)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L56) **if_statement** `if ( dwVer==VERSION && dwSize==sizeof(WATERLIGHT_PROPERTY) )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L56) **sizeof_expression** `sizeof(WATERLIGHT_PROPERTY)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L58) **call_expression** `memcpy ( &m_Property, pProp, dwSize )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L62) **call_expression** `CDebugSet::ErrorVersion( "<string>", dwVer )`


### DxEffectWaterLight::DxEffectWaterLight — [L73–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L73-L108)

`DxEffectWaterLight::DxEffectWaterLight() : m_bBaseRender(false), m_fVel(1.f), m_fScale(0.7f), m_vDir(D3DXVECTOR3(1.f,0.f,1.f)), m_vColor(255,255,255), // 컬러 m_iAlphaUp(0), // 알파 값 UP m_iAlphaMiddle(100), // 알파 값 Middle m_iAlphaDown(0), // 알파 값 DOWN m_fMaxX(0.f), m_fMinX(0.f), m_fMaxY(0.f), m_fMinY(0.f), m_fMaxZ(0.f), m_fMinZ(0.f), m_pVB(NULL), m_pIB(NULL), m_dwVertices(0), m_dwFaces(0), m_pDiffVertex(NULL), // 저장 - 디퓨즈..~? m_pDiffNum(0), // 저장 - 디퓨즈..~? m_pddsTexMove(NULL), m_pddsTexRotate(NULL), m_fElapsedTime(0.f), m_fTime(0.f), m_pTexUV(NULL), m_vAddTex1(D3DXVECTOR2(0.f,0.f)), m_vAddTex2(D3DXVECTOR2(0.f,0.f)), m_fHighHeight(0.0f), m_fLowerHeight(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L77) **call_expression** `D3DXVECTOR3(1.f,0.f,1.f)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L101) **call_expression** `D3DXVECTOR2(0.f,0.f)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L102) **call_expression** `D3DXVECTOR2(0.f,0.f)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L106) **call_expression** `StringCchCopy( m_szTexMove, MAX_PATH, "<string>" )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L107) **call_expression** `StringCchCopy( m_szTexRotate, MAX_PATH, "<string>" )`


### DxEffectWaterLight::~DxEffectWaterLight — [L110–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L110-L118)

`DxEffectWaterLight::~DxEffectWaterLight()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L112) **call_expression** `SAFE_DELETE_ARRAY(m_szAdaptFrame)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L114) **call_expression** `SAFE_DELETE_ARRAY ( m_pTexUV )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L115) **call_expression** `SAFE_DELETE_ARRAY ( m_pDiffVertex )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L116) **call_expression** `SAFE_RELEASE ( m_pVB )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L117) **call_expression** `SAFE_RELEASE ( m_pIB )`


### DxEffectWaterLight::AdaptToDxFrameChild — [L121–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L121-L146)

`HRESULT DxEffectWaterLight::AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L123) **init_declarator** `hr = S_OK`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L126) **binary_expression** `pframeCur->pmsMeshs != NULL`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L126) **if_statement** `if ( pframeCur->pmsMeshs != NULL )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L128) **assignment_expression** `pmsMeshs = pframeCur->pmsMeshs`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L130) **binary_expression** `pmsMeshs != NULL`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L130) **while_statement** `while ( pmsMeshs != NULL )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L132) **binary_expression** `pmsMeshs->m_pLocalMesh \|\| pmsMeshs->m_pDxOctreeMesh`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L132) **if_statement** `if ( pmsMeshs->m_pLocalMesh \|\| pmsMeshs->m_pDxOctreeMesh )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L134) **call_expression** `CloneWaterLight( pd3dDevice, pmsMeshs )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L136) **if_statement** `if ( pmsMeshs->m_pLocalMesh )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L138) **call_expression** `SetBoundBox ( pmsMeshs->m_pLocalMesh )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L141) **assignment_expression** `pmsMeshs = pmsMeshs->pMeshNext`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L145) **return_statement** `return S_OK;`


### DxEffectWaterLight::AdaptToDxFrame — [L148–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L148-L165)

`HRESULT DxEffectWaterLight::AdaptToDxFrame ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L150) **if_statement** `if ( !pFrame )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L150) **return_statement** `return S_OK;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L150) **unary_expression** `!pFrame`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L152) **assignment_expression** `this->pLocalFrameEffNext = pFrame->pEffect`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L153) **assignment_expression** `pFrame->pEffect = this`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L155) **if_statement** `if ( pFrame->szName )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L157) **call_expression** `SAFE_DELETE_ARRAY(m_szAdaptFrame)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L158) **binary_expression** `strlen(pFrame->szName)+1`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L158) **call_expression** `strlen(pFrame->szName)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L158) **init_declarator** `nStrLen = strlen(pFrame->szName)+1`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L159) **assignment_expression** `m_szAdaptFrame = new char[nStrLen]`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L159) **new_expression** `new char[nStrLen]`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L161) **call_expression** `StringCchCopy( m_szAdaptFrame, nStrLen, pFrame->szName )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L164) **call_expression** `AdaptToDxFrameChild ( pFrame, pd3dDevice )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L164) **return_statement** `return AdaptToDxFrameChild ( pFrame, pd3dDevice );`


### DxEffectWaterLight::AdaptToEffList — [L167–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L167-L181)

`HRESULT DxEffectWaterLight::AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L169) **call_expression** `GASSERT ( pFrame )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L171) **if_statement** `if ( pFrame->szName )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L173) **call_expression** `SAFE_DELETE_ARRAY(m_szAdaptFrame)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L174) **binary_expression** `strlen(pFrame->szName)+1`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L174) **call_expression** `strlen(pFrame->szName)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L174) **init_declarator** `nStrLen = strlen(pFrame->szName)+1`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L175) **assignment_expression** `m_szAdaptFrame = new char[strlen(pFrame->szName)+1]`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L175) **binary_expression** `strlen(pFrame->szName)+1`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L175) **call_expression** `strlen(pFrame->szName)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L175) **new_expression** `new char[strlen(pFrame->szName)+1]`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L177) **call_expression** `StringCchCopy( m_szAdaptFrame, nStrLen, pFrame->szName )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L180) **return_statement** `return S_OK;`


### DxEffectWaterLight::CreateDevice — [L183–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L183-L206)

`HRESULT DxEffectWaterLight::CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L185) **binary_expression** `which<2`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L185) **for_statement** `for( UINT which=0; which<2; which++ )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L185) **init_declarator** `which=0`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L185) **update_expression** `which++`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L187) **call_expression** `pd3dDevice->BeginStateBlock()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L189) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_LIGHTING, FALSE )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L191) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_FOGCOLOR, 0x00000000 )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L192) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L193) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_SRCBLEND, D3DBLEND_SRCALPHA )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L194) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DESTBLEND, D3DBLEND_ONE )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L196) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L197) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L199) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2 )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L201) **binary_expression** `which==0`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L201) **call_expression** `pd3dDevice->EndStateBlock( &m_pSavedStateBlock )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L201) **if_statement** `if( which==0 )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L202) **call_expression** `pd3dDevice->EndStateBlock( &m_pEffectStateBlock )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L205) **return_statement** `return S_OK;`


### DxEffectWaterLight::ReleaseDevice — [L208–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L208-L214)

`HRESULT DxEffectWaterLight::ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L210) **call_expression** `SAFE_RELEASE( m_pSavedStateBlock )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L211) **call_expression** `SAFE_RELEASE( m_pEffectStateBlock )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L213) **return_statement** `return S_OK;`


### DxEffectWaterLight::InitDeviceObjects — [L216–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L216-L225)

`HRESULT DxEffectWaterLight::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L220) **call_expression** `TextureManager::LoadTexture ( m_szTexMove, pd3dDevice, m_pddsTexMove, 0, 0 )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L222) **call_expression** `TextureManager::LoadTexture ( m_szTexRotate, pd3dDevice, m_pddsTexRotate, 0, 0 )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L224) **return_statement** `return S_OK;`


### DxEffectWaterLight::DeleteDeviceObjects — [L227–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L227-L233)

`HRESULT DxEffectWaterLight::DeleteDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L229) **call_expression** `TextureManager::ReleaseTexture( m_szTexMove, m_pddsTexMove )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L230) **call_expression** `TextureManager::ReleaseTexture( m_szTexRotate, m_pddsTexRotate )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L232) **return_statement** `return S_OK;`


### DxEffectWaterLight::FrameMove — [L235–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L235-L241)

`HRESULT DxEffectWaterLight::FrameMove ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L237) **assignment_expression** `m_fElapsedTime += fElapsedTime`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L238) **assignment_expression** `m_fTime = fTime`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L240) **return_statement** `return S_OK;`


### DxEffectWaterLight::Render — [L243–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L243-L290)

`HRESULT DxEffectWaterLight::Render ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L245) **call_expression** `PROFILE_BEGIN("<string>")`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L247) **if_statement** `if ( m_pVB )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L250) **binary_expression** `m_fElapsedTime > 0.05f`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L250) **if_statement** `if ( m_fElapsedTime > 0.05f )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L252) **call_expression** `UpdateWater ( pd3dDevice )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L254) **assignment_expression** `m_fElapsedTime = 0.0f`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L258) **assignment_expression** `dwFVFSize = D3DXGetFVFVertexSize ( WATERVERTEX::FVF )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L258) **call_expression** `D3DXGetFVFVertexSize ( WATERVERTEX::FVF )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L261) **call_expression** `D3DXMatrixIdentity( &matIdentity )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L262) **call_expression** `pd3dDevice->SetTransform( D3DTS_WORLD, &matIdentity )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L265) **call_expression** `pd3dDevice->SetTexture( 0, m_pddsTexMove )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L266) **call_expression** `pd3dDevice->SetTexture( 1, m_pddsTexRotate )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L270) **call_expression** `m_pSavedStateBlock->Capture()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L273) **call_expression** `m_pEffectStateBlock->Apply()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L275) **call_expression** `pd3dDevice->SetIndices ( m_pIB )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L276) **call_expression** `pd3dDevice->SetStreamSource ( 0, m_pVB, 0, dwFVFSize )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L277) **call_expression** `pd3dDevice->SetFVF ( WATERVERTEX::FVF )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L279) **call_expression** `pd3dDevice->DrawIndexedPrimitive ( D3DPT_TRIANGLELIST, 0, 0, m_dwVertices, 0, m_dwFaces )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L282) **call_expression** `m_pSavedStateBlock->Apply()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L284) **call_expression** `pd3dDevice->SetTexture ( 1, NULL )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L287) **call_expression** `PROFILE_END("<string>")`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L289) **return_statement** `return S_OK;`


### DxEffectWaterLight::CloneWaterLight — [L292–401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L292-L401)

`HRESULT DxEffectWaterLight::CloneWaterLight ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L296) **if_statement** `if ( pmsMeshs->m_pLocalMesh )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L298) **assignment_expression** `m_dwVertices = pmsMeshs->m_pLocalMesh->GetNumVertices ( )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L298) **call_expression** `pmsMeshs->m_pLocalMesh->GetNumVertices ( )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L299) **assignment_expression** `m_dwFaces = pmsMeshs->m_pLocalMesh->GetNumFaces ( )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L299) **call_expression** `pmsMeshs->m_pLocalMesh->GetNumFaces ( )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L303) **assignment_expression** `m_dwVertices = pmsMeshs->m_pDxOctreeMesh->m_dwNumVertices`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L304) **assignment_expression** `m_dwFaces = pmsMeshs->m_pDxOctreeMesh->m_dwNumFaces`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L312) **call_expression** `SAFE_RELEASE ( m_pVB )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L313) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L313) **binary_expression** `m_dwVertices*sizeof(WATERVERTEX)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L313) **sizeof_expression** `sizeof(WATERVERTEX)`
- [L313–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L313-L314) **call_expression** `pd3dDevice->CreateVertexBuffer ( m_dwVertices*sizeof(WATERVERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, WATERVERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pVB, NULL )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L316) **call_expression** `SAFE_RELEASE ( m_pIB )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L317) **binary_expression** `m_dwFaces*3`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L317) **binary_expression** `m_dwFaces*3* sizeof(WORD)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L317) **sizeof_expression** `sizeof(WORD)`
- [L317–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L317-L318) **call_expression** `pd3dDevice->CreateIndexBuffer( m_dwFaces*3* sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L321) **if_statement** `if ( pmsMeshs->m_pLocalMesh )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L323) **call_expression** `pmsMeshs->m_pLocalMesh->LockVertexBuffer ( 0L, (VOID**)&pSrcVertices )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L323) **cast_expression** `(VOID**)&pSrcVertices`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L324) **call_expression** `pmsMeshs->m_pLocalMesh->LockIndexBuffer ( 0L, (VOID**)&pSrcIndices )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L324) **cast_expression** `(VOID**)&pSrcIndices`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L328) **call_expression** `pmsMeshs->m_pDxOctreeMesh->LockVertexBuffer ( (VOID**)&pSrcVertices )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L328) **cast_expression** `(VOID**)&pSrcVertices`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L329) **call_expression** `pmsMeshs->m_pDxOctreeMesh->LockIndexBuffer( (VOID**)&pSrcIndices )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L329) **cast_expression** `(VOID**)&pSrcIndices`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L337) **assignment_expression** `m_fHighHeight = m_fLowerHeight = pSrcVertices[0].Pos.y`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L337) **assignment_expression** `m_fLowerHeight = pSrcVertices[0].Pos.y`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L340) **binary_expression** `i<m_dwVertices`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L340) **for_statement** `for ( DWORD i=0; i<m_dwVertices; i++ )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L340) **init_declarator** `i=0`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L340) **update_expression** `i++`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L342) **binary_expression** `m_fHighHeight < pSrcVertices[i].Pos.y`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L342) **if_statement** `if ( m_fHighHeight < pSrcVertices[i].Pos.y )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L343) **assignment_expression** `m_fHighHeight = pSrcVertices[i].Pos.y`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L344) **binary_expression** `m_fLowerHeight > pSrcVertices[i].Pos.y`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L344) **if_statement** `if ( m_fLowerHeight > pSrcVertices[i].Pos.y )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L345) **assignment_expression** `m_fLowerHeight = pSrcVertices[i].Pos.y`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L347) **binary_expression** `m_fHighHeight - m_fLowerHeight`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L347) **init_declarator** `fDis = m_fHighHeight - m_fLowerHeight`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L348) **assignment_expression** `m_fMiddleHeight = m_fLowerHeight + fDis/2.f`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L348) **binary_expression** `fDis/2.f`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L348) **binary_expression** `m_fLowerHeight + fDis/2.f`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L350) **call_expression** `SAFE_DELETE_ARRAY ( m_pTexUV )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L351) **assignment_expression** `m_pTexUV = new D3DXVECTOR2[m_dwVertices]`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L351) **new_expression** `new D3DXVECTOR2[m_dwVertices]`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L354) **assignment_expression** `m_fScale = 0.001f`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L354) **binary_expression** `m_fScale <= 0.001f`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L354) **if_statement** `if ( m_fScale <= 0.001f )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L358) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pDestVertices, D3DLOCK_NOOVERWRITE )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L358) **cast_expression** `(VOID**)&pDestVertices`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L359) **binary_expression** `i<m_dwVertices`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L359) **for_statement** `for ( DWORD i=0; i<m_dwVertices; i++ )`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L359) **init_declarator** `i=0`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L359) **update_expression** `i++`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L362) **binary_expression** `pSrcVertices->Pos.y-m_fMiddleHeight`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L362) **binary_expression** `pSrcVertices->Pos.y-m_fMiddleHeight >= 0.f`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L362) **if_statement** `if ( pSrcVertices->Pos.y-m_fMiddleHeight >= 0.f )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L363) **assignment_expression** `fTempAlpha = ( (m_fHighHeight-pSrcVertices->Pos.y) / (fDis/2.f)) * (m_iAlphaMiddle - m_iAlphaUp) + m_iAlphaUp`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L363) **binary_expression** `( (m_fHighHeight-pSrcVertices->Pos.y) / (fDis/2.f)) * (m_iAlphaMiddle - m_iAlphaUp)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L363) **binary_expression** `( (m_fHighHeight-pSrcVertices->Pos.y) / (fDis/2.f)) * (m_iAlphaMiddle - m_iAlphaUp) + m_iAlphaUp`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L363) **binary_expression** `(m_fHighHeight-pSrcVertices->Pos.y) / (fDis/2.f)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L363) **binary_expression** `fDis/2.f`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L363) **binary_expression** `m_fHighHeight-pSrcVertices->Pos.y`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L363) **binary_expression** `m_iAlphaMiddle - m_iAlphaUp`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L365) **assignment_expression** `fTempAlpha = ( (m_fLowerHeight-pSrcVertices->Pos.y) / (fDis/2.f)) * (m_iAlphaMiddle - m_iAlphaDown) + m_iAlphaDown`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L365) **binary_expression** `( (m_fLowerHeight-pSrcVertices->Pos.y) / (fDis/2.f)) * (m_iAlphaMiddle - m_iAlphaDown)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L365) **binary_expression** `( (m_fLowerHeight-pSrcVertices->Pos.y) / (fDis/2.f)) * (m_iAlphaMiddle - m_iAlphaDown) + m_iAlphaDown`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L365) **binary_expression** `(m_fLowerHeight-pSrcVertices->Pos.y) / (fDis/2.f)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L365) **binary_expression** `fDis/2.f`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L365) **binary_expression** `m_fLowerHeight-pSrcVertices->Pos.y`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L365) **binary_expression** `m_iAlphaMiddle - m_iAlphaDown`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L367) **assignment_expression** `fTempAlpha = fabsf(fTempAlpha)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L367) **call_expression** `fabsf(fTempAlpha)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L369) **assignment_expression** `pDestVertices->Pos = pSrcVertices->Pos`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L370) **assignment_expression** `pDestVertices->Diff = D3DCOLOR_ARGB ( (int)fTempAlpha, (int)m_vColor.x, (int)m_vColor.y, (int)m_vColor.z )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L370) **call_expression** `D3DCOLOR_ARGB ( (int)fTempAlpha, (int)m_vColor.x, (int)m_vColor.y, (int)m_vColor.z )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L370) **cast_expression** `(int)fTempAlpha`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L370) **cast_expression** `(int)m_vColor.x`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L370) **cast_expression** `(int)m_vColor.y`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L370) **cast_expression** `(int)m_vColor.z`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L371) **assignment_expression** `pDestVertices->Tex1 = D3DXVECTOR2((pSrcVertices->Pos.x+pSrcVertices->Pos.y)*0.01f/m_fScale,(pSrcVertices->Pos.z+pSrcVertices->Pos.y)*0.01f)/m_fScale`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L371) **binary_expression** `(pSrcVertices->Pos.x+pSrcVertices->Pos.y)*0.01f`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L371) **binary_expression** `(pSrcVertices->Pos.x+pSrcVertices->Pos.y)*0.01f/m_fScale`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L371) **binary_expression** `(pSrcVertices->Pos.z+pSrcVertices->Pos.y)*0.01f`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L371) **binary_expression** `D3DXVECTOR2((pSrcVertices->Pos.x+pSrcVertices->Pos.y)*0.01f/m_fScale,(pSrcVertices->Pos.z+pSrcVertices->Pos.y)*0.01f)/m_fScale`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L371) **binary_expression** `pSrcVertices->Pos.x+pSrcVertices->Pos.y`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L371) **binary_expression** `pSrcVertices->Pos.z+pSrcVertices->Pos.y`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L371) **call_expression** `D3DXVECTOR2((pSrcVertices->Pos.x+pSrcVertices->Pos.y)*0.01f/m_fScale,(pSrcVertices->Pos.z+pSrcVertices->Pos.y)*0.01f)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L372) **assignment_expression** `pDestVertices->Tex2 = pDestVertices->Tex1`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L373) **assignment_expression** `m_pTexUV[i] = pDestVertices->Tex1`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L374) **update_expression** `pDestVertices++`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L375) **update_expression** `pSrcVertices++`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L377) **call_expression** `m_pVB->Unlock ()`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L383) **init_declarator** `* TempIndex = pSrcIndices`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L384) **call_expression** `m_pIB->Lock ( 0, 0, (VOID**)&pDestIndices, 0 )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L384) **cast_expression** `(VOID**)&pDestIndices`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L385) **binary_expression** `m_dwFaces*3`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L385) **binary_expression** `m_dwFaces*3*sizeof(WORD)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L385) **call_expression** `memcpy ( pDestIndices, pSrcIndices, m_dwFaces*3*sizeof(WORD) )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L385) **sizeof_expression** `sizeof(WORD)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L386) **call_expression** `m_pIB->Unlock ()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L389) **if_statement** `if ( pmsMeshs->m_pLocalMesh )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L391) **call_expression** `pmsMeshs->m_pLocalMesh->UnlockVertexBuffer ()`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L392) **call_expression** `pmsMeshs->m_pLocalMesh->UnlockIndexBuffer ()`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L396) **call_expression** `pmsMeshs->m_pDxOctreeMesh->UnlockVertexBuffer()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L397) **call_expression** `pmsMeshs->m_pDxOctreeMesh->UnlockIndexBuffer()`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L400) **return_statement** `return S_OK;`


### DxEffectWaterLight::UpdateWater — [L403–431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L403-L431)

`HRESULT DxEffectWaterLight::UpdateWater ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L406) **assignment_expression** `m_vAddTex1 += D3DXVECTOR2 ( -sinf(m_fTime)*m_fElapsedTime*0.1f*m_fVel, -cosf(m_fTime)*m_fElapsedTime*0.1f*m_fVel )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L406) **binary_expression** `-cosf(m_fTime)*m_fElapsedTime`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L406) **binary_expression** `-cosf(m_fTime)*m_fElapsedTime*0.1f`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L406) **binary_expression** `-cosf(m_fTime)*m_fElapsedTime*0.1f*m_fVel`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L406) **binary_expression** `-sinf(m_fTime)*m_fElapsedTime`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L406) **binary_expression** `-sinf(m_fTime)*m_fElapsedTime*0.1f`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L406) **binary_expression** `-sinf(m_fTime)*m_fElapsedTime*0.1f*m_fVel`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L406) **call_expression** `D3DXVECTOR2 ( -sinf(m_fTime)*m_fElapsedTime*0.1f*m_fVel, -cosf(m_fTime)*m_fElapsedTime*0.1f*m_fVel )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L406) **call_expression** `cosf(m_fTime)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L406) **call_expression** `sinf(m_fTime)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L406) **unary_expression** `-cosf(m_fTime)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L406) **unary_expression** `-sinf(m_fTime)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L407) **assignment_expression** `m_vAddTex2 += D3DXVECTOR2 ( sinf(m_fTime)*m_fElapsedTime*0.1f*m_fVel, cosf(m_fTime)*m_fElapsedTime*0.1f*m_fVel )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L407) **binary_expression** `cosf(m_fTime)*m_fElapsedTime`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L407) **binary_expression** `cosf(m_fTime)*m_fElapsedTime*0.1f`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L407) **binary_expression** `cosf(m_fTime)*m_fElapsedTime*0.1f*m_fVel`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L407) **binary_expression** `sinf(m_fTime)*m_fElapsedTime`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L407) **binary_expression** `sinf(m_fTime)*m_fElapsedTime*0.1f`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L407) **binary_expression** `sinf(m_fTime)*m_fElapsedTime*0.1f*m_fVel`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L407) **call_expression** `D3DXVECTOR2 ( sinf(m_fTime)*m_fElapsedTime*0.1f*m_fVel, cosf(m_fTime)*m_fElapsedTime*0.1f*m_fVel )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L407) **call_expression** `cosf(m_fTime)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L407) **call_expression** `sinf(m_fTime)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L409) **assignment_expression** `m_vAddTex1.x -= 1.f`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L409) **binary_expression** `m_vAddTex1.x > 1.f`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L409) **if_statement** `if ( m_vAddTex1.x > 1.f )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L410) **assignment_expression** `m_vAddTex1.x += 1.f`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L410) **binary_expression** `m_vAddTex1.x < -1.f`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L410) **if_statement** `if ( m_vAddTex1.x < -1.f )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L411) **assignment_expression** `m_vAddTex1.y -= 1.f`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L411) **binary_expression** `m_vAddTex1.y > 1.f`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L411) **if_statement** `if ( m_vAddTex1.y > 1.f )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L412) **assignment_expression** `m_vAddTex1.y += 1.f`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L412) **binary_expression** `m_vAddTex1.y < -1.f`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L412) **if_statement** `if ( m_vAddTex1.y < -1.f )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L413) **assignment_expression** `m_vAddTex2.x -= 1.f`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L413) **binary_expression** `m_vAddTex2.x > 1.f`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L413) **if_statement** `if ( m_vAddTex2.x > 1.f )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L414) **assignment_expression** `m_vAddTex2.x += 1.f`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L414) **binary_expression** `m_vAddTex2.x < -1.f`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L414) **if_statement** `if ( m_vAddTex2.x < -1.f )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L415) **assignment_expression** `m_vAddTex2.y -= 1.f`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L415) **binary_expression** `m_vAddTex2.y > 1.f`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L415) **if_statement** `if ( m_vAddTex2.y > 1.f )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L416) **assignment_expression** `m_vAddTex2.y += 1.f`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L416) **binary_expression** `m_vAddTex2.y < -1.f`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L416) **if_statement** `if ( m_vAddTex2.y < -1.f )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L422) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pVertices, 0L )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L422) **cast_expression** `(VOID**)&pVertices`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L423) **binary_expression** `i<m_dwVertices`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L423) **for_statement** `for ( DWORD i=0; i<m_dwVertices; i++ )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L423) **init_declarator** `i=0`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L423) **update_expression** `i++`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L425) **assignment_expression** `pVertices[i].Tex1 = m_pTexUV[i] + m_vAddTex1`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L425) **binary_expression** `m_pTexUV[i] + m_vAddTex1`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L426) **assignment_expression** `pVertices[i].Tex2 = m_pTexUV[i] + m_vAddTex2`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L426) **binary_expression** `m_pTexUV[i] + m_vAddTex2`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L428) **call_expression** `m_pVB->Unlock ()`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L430) **return_statement** `return S_OK;`


### DxEffectWaterLight::ReMakeWaterLight — [L433–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L433-L463)

`HRESULT DxEffectWaterLight::ReMakeWaterLight ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L438) **assignment_expression** `m_fScale = 0.001f`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L438) **binary_expression** `m_fScale <= 0.001f`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L438) **if_statement** `if ( m_fScale <= 0.001f )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L442) **binary_expression** `m_fHighHeight - m_fLowerHeight`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L442) **init_declarator** `fDis = m_fHighHeight - m_fLowerHeight`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L443) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pVertices, 0L )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L443) **cast_expression** `(VOID**)&pVertices`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L444) **binary_expression** `i<m_dwVertices`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L444) **for_statement** `for ( DWORD i=0; i<m_dwVertices; i++ )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L444) **init_declarator** `i=0`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L444) **update_expression** `i++`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L447) **binary_expression** `pVertices->Pos.y-m_fMiddleHeight`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L447) **binary_expression** `pVertices->Pos.y-m_fMiddleHeight >= 0.f`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L447) **if_statement** `if ( pVertices->Pos.y-m_fMiddleHeight >= 0.f )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L448) **assignment_expression** `fTempAlpha = ( (m_fHighHeight-pVertices->Pos.y) / (fDis/2.f)) * (m_iAlphaMiddle - m_iAlphaUp) + m_iAlphaUp`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L448) **binary_expression** `( (m_fHighHeight-pVertices->Pos.y) / (fDis/2.f)) * (m_iAlphaMiddle - m_iAlphaUp)`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L448) **binary_expression** `( (m_fHighHeight-pVertices->Pos.y) / (fDis/2.f)) * (m_iAlphaMiddle - m_iAlphaUp) + m_iAlphaUp`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L448) **binary_expression** `(m_fHighHeight-pVertices->Pos.y) / (fDis/2.f)`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L448) **binary_expression** `fDis/2.f`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L448) **binary_expression** `m_fHighHeight-pVertices->Pos.y`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L448) **binary_expression** `m_iAlphaMiddle - m_iAlphaUp`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L450) **assignment_expression** `fTempAlpha = ( (m_fLowerHeight-pVertices->Pos.y) / (fDis/2.f)) * (m_iAlphaMiddle - m_iAlphaDown) + m_iAlphaDown`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L450) **binary_expression** `( (m_fLowerHeight-pVertices->Pos.y) / (fDis/2.f)) * (m_iAlphaMiddle - m_iAlphaDown)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L450) **binary_expression** `( (m_fLowerHeight-pVertices->Pos.y) / (fDis/2.f)) * (m_iAlphaMiddle - m_iAlphaDown) + m_iAlphaDown`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L450) **binary_expression** `(m_fLowerHeight-pVertices->Pos.y) / (fDis/2.f)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L450) **binary_expression** `fDis/2.f`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L450) **binary_expression** `m_fLowerHeight-pVertices->Pos.y`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L450) **binary_expression** `m_iAlphaMiddle - m_iAlphaDown`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L452) **assignment_expression** `fTempAlpha = fabsf(fTempAlpha)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L452) **call_expression** `fabsf(fTempAlpha)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L454) **assignment_expression** `pVertices->Diff = D3DCOLOR_ARGB ( (int)fTempAlpha, (int)m_vColor.x, (int)m_vColor.y, (int)m_vColor.z )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L454) **call_expression** `D3DCOLOR_ARGB ( (int)fTempAlpha, (int)m_vColor.x, (int)m_vColor.y, (int)m_vColor.z )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L454) **cast_expression** `(int)fTempAlpha`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L454) **cast_expression** `(int)m_vColor.x`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L454) **cast_expression** `(int)m_vColor.y`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L454) **cast_expression** `(int)m_vColor.z`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L455) **assignment_expression** `pVertices->Tex1 = D3DXVECTOR2((pVertices->Pos.x+pVertices->Pos.y)*0.01f/m_fScale,(pVertices->Pos.z+pVertices->Pos.y)*0.01f)/m_fScale`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L455) **binary_expression** `(pVertices->Pos.x+pVertices->Pos.y)*0.01f`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L455) **binary_expression** `(pVertices->Pos.x+pVertices->Pos.y)*0.01f/m_fScale`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L455) **binary_expression** `(pVertices->Pos.z+pVertices->Pos.y)*0.01f`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L455) **binary_expression** `D3DXVECTOR2((pVertices->Pos.x+pVertices->Pos.y)*0.01f/m_fScale,(pVertices->Pos.z+pVertices->Pos.y)*0.01f)/m_fScale`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L455) **binary_expression** `pVertices->Pos.x+pVertices->Pos.y`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L455) **binary_expression** `pVertices->Pos.z+pVertices->Pos.y`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L455) **call_expression** `D3DXVECTOR2((pVertices->Pos.x+pVertices->Pos.y)*0.01f/m_fScale,(pVertices->Pos.z+pVertices->Pos.y)*0.01f)`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L456) **assignment_expression** `pVertices->Tex2 = pVertices->Tex1`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L457) **assignment_expression** `m_pTexUV[i] = pVertices->Tex1`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L458) **update_expression** `pVertices++`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L460) **call_expression** `m_pVB->Unlock ()`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L462) **return_statement** `return S_OK;`


### DxEffectWaterLight::SaveBuffer — [L465–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L465-L501)

`void DxEffectWaterLight::SaveBuffer ( CSerialFile &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L468) **binary_expression** `sizeof(DWORD)+sizeof(DWORD)`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L468) **binary_expression** `sizeof(DWORD)+sizeof(DWORD)+sizeof(DWORD)`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L468) **sizeof_expression** `sizeof(DWORD)`
- [L468–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L468-L469) **binary_expression** `sizeof(DWORD)+sizeof(DWORD)+sizeof(DWORD) +sizeof(DWORD)`
- [L468–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L468-L469) **binary_expression** `sizeof(DWORD)+sizeof(DWORD)+sizeof(DWORD) +sizeof(DWORD)+sizeof(DIFFVERTEX)*m_pDiffNum`
- [L468–470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L468-L470) **binary_expression** `sizeof(DWORD)+sizeof(DWORD)+sizeof(DWORD) +sizeof(DWORD)+sizeof(DIFFVERTEX)*m_pDiffNum +sizeof(DWORD)`
- [L468–470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L468-L470) **binary_expression** `sizeof(DWORD)+sizeof(DWORD)+sizeof(DWORD) +sizeof(DWORD)+sizeof(DIFFVERTEX)*m_pDiffNum +sizeof(DWORD)+sizeof(WATERVERTEX)*m_dwVertices`
- [L468–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L468-L471) **binary_expression** `sizeof(DWORD)+sizeof(DWORD)+sizeof(DWORD) +sizeof(DWORD)+sizeof(DIFFVERTEX)*m_pDiffNum +sizeof(DWORD)+sizeof(WATERVERTEX)*m_dwVertices +sizeof(DWORD)`
- [L468–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L468-L471) **binary_expression** `sizeof(DWORD)+sizeof(DWORD)+sizeof(DWORD) +sizeof(DWORD)+sizeof(DIFFVERTEX)*m_pDiffNum +sizeof(DWORD)+sizeof(WATERVERTEX)*m_dwVertices +sizeof(DWORD)+sizeof(WORD)*m_dwFaces*3`
- [L468–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L468-L472) **binary_expression** `SFile << sizeof(DWORD)+sizeof(DWORD)+sizeof(DWORD) +sizeof(DWORD)+sizeof(DIFFVERTEX)*m_pDiffNum +sizeof(DWORD)+sizeof(WATERVERTEX)*m_dwVertices +sizeof(DWORD)+sizeof(WORD)*m_dwFaces*3 +sizeof(D3DXVECTOR2)*m_dwVertices`
- [L468–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L468-L472) **binary_expression** `sizeof(DWORD)+sizeof(DWORD)+sizeof(DWORD) +sizeof(DWORD)+sizeof(DIFFVERTEX)*m_pDiffNum +sizeof(DWORD)+sizeof(WATERVERTEX)*m_dwVertices +sizeof(DWORD)+sizeof(WORD)*m_dwFaces*3 +sizeof(D3DXVECTOR2)*m_dwVertices`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L469) **binary_expression** `sizeof(DIFFVERTEX)*m_pDiffNum`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L469) **sizeof_expression** `sizeof(DIFFVERTEX)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L469) **sizeof_expression** `sizeof(DWORD)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L470) **binary_expression** `sizeof(WATERVERTEX)*m_dwVertices`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L470) **sizeof_expression** `sizeof(DWORD)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L470) **sizeof_expression** `sizeof(WATERVERTEX)`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L471) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L471) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L471) **sizeof_expression** `sizeof(DWORD)`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L471) **sizeof_expression** `sizeof(WORD)`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L472) **binary_expression** `sizeof(D3DXVECTOR2)*m_dwVertices`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L472) **sizeof_expression** `sizeof(D3DXVECTOR2)`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L476) **binary_expression** `SFile << m_fHighHeight`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L477) **binary_expression** `SFile << m_fMiddleHeight`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L478) **binary_expression** `SFile << m_fLowerHeight`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L481) **binary_expression** `SFile << m_pDiffNum`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L482) **if_statement** `if ( m_pDiffVertex )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L483) **binary_expression** `sizeof(DIFFVERTEX)*m_pDiffNum`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L483) **call_expression** `SFile.WriteBuffer ( m_pDiffVertex, sizeof(DIFFVERTEX)*m_pDiffNum )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L483) **sizeof_expression** `sizeof(DIFFVERTEX)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L486) **binary_expression** `SFile << m_dwVertices`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L488) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pbPoints, D3DLOCK_NOOVERWRITE )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L488) **cast_expression** `(VOID**)&pbPoints`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L489) **binary_expression** `sizeof(WATERVERTEX)*m_dwVertices`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L489) **call_expression** `SFile.WriteBuffer ( pbPoints, sizeof(WATERVERTEX)*m_dwVertices )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L489) **sizeof_expression** `sizeof(WATERVERTEX)`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L490) **call_expression** `m_pVB->Unlock ()`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L493) **binary_expression** `SFile << m_dwFaces`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L494) **call_expression** `m_pIB->Lock( 0, 0, (VOID**)&pbPoints, NULL )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L494) **cast_expression** `(VOID**)&pbPoints`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L495) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L495) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L495) **call_expression** `SFile.WriteBuffer ( pbPoints, sizeof(WORD)*m_dwFaces*3 )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L495) **sizeof_expression** `sizeof(WORD)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L496) **call_expression** `m_pIB->Unlock ()`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L499) **binary_expression** `sizeof(D3DXVECTOR2)*m_dwVertices`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L499) **call_expression** `SFile.WriteBuffer ( m_pTexUV, sizeof(D3DXVECTOR2)*m_dwVertices )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L499) **sizeof_expression** `sizeof(D3DXVECTOR2)`


### DxEffectWaterLight::LoadBufferSet — [L503–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L503-L594)

`void DxEffectWaterLight::LoadBufferSet ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L511) **binary_expression** `SFile >> dwBuffSize`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L513) **binary_expression** `dwVer > VERSION`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L513) **if_statement** `if ( dwVer > VERSION )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L515) **call_expression** `CDebugSet::ErrorVersion( "<string>", SFile.GetFileName(), dwVer )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L515) **call_expression** `SFile.GetFileName()`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L516) **call_expression** `SFile.GetfTell()`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L516) **init_declarator** `dwCur = SFile.GetfTell()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L517) **binary_expression** `dwCur+dwBuffSize`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L517) **call_expression** `SFile.SetOffSet ( dwCur+dwBuffSize )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L518) **return_statement** `return;`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L526) **binary_expression** `SFile >> m_fHighHeight`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L527) **binary_expression** `SFile >> m_fMiddleHeight`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L528) **binary_expression** `SFile >> m_fLowerHeight`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L531) **binary_expression** `SFile >> m_pDiffNum`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L532) **call_expression** `SAFE_DELETE_ARRAY ( m_pDiffVertex )`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L533) **binary_expression** `m_pDiffNum >= 1`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L533) **if_statement** `if ( m_pDiffNum >= 1 )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L535) **assignment_expression** `m_pDiffVertex = new DIFFVERTEX[m_pDiffNum]`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L535) **new_expression** `new DIFFVERTEX[m_pDiffNum]`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L536) **binary_expression** `sizeof(DIFFVERTEX)*m_pDiffNum`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L536) **call_expression** `SFile.ReadBuffer ( m_pDiffVertex, sizeof(DIFFVERTEX)*m_pDiffNum )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L536) **sizeof_expression** `sizeof(DIFFVERTEX)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L541) **binary_expression** `SFile >> dwBuffSize`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L542) **binary_expression** `dwBuffSize >= 1`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L542) **if_statement** `if ( dwBuffSize >= 1 )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L544) **assignment_expression** `pTemp = new WATERVERTEX[dwBuffSize]`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L544) **new_expression** `new WATERVERTEX[dwBuffSize]`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L545) **binary_expression** `sizeof(WATERVERTEX)*dwBuffSize`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L545) **call_expression** `SFile.ReadBuffer ( pTemp, sizeof(WATERVERTEX)*dwBuffSize )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L545) **sizeof_expression** `sizeof(WATERVERTEX)`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L550) **assignment_expression** `m_dwVertices = dwBuffSize`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L554) **call_expression** `SAFE_RELEASE ( m_pVB )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L555) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L555) **binary_expression** `m_dwVertices*sizeof(WATERVERTEX)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L555) **call_expression** `pd3dDevice->CreateVertexBuffer ( m_dwVertices*sizeof(WATERVERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, WATERVERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pVB, NULL )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L555) **sizeof_expression** `sizeof(WATERVERTEX)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L557) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pDestTemp, D3DLOCK_NOOVERWRITE )`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L557) **cast_expression** `(VOID**)&pDestTemp`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L558) **binary_expression** `sizeof(WATERVERTEX)*dwBuffSize`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L558) **call_expression** `memcpy ( pDestTemp, pTemp, sizeof(WATERVERTEX)*dwBuffSize )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L558) **sizeof_expression** `sizeof(WATERVERTEX)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L559) **call_expression** `m_pVB->Unlock ()`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L561) **call_expression** `SAFE_DELETE_ARRAY(pTemp)`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L566) **binary_expression** `SFile >> dwBuffSize`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L567) **binary_expression** `dwBuffSize >= 1`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L567) **if_statement** `if ( dwBuffSize >= 1 )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L569) **assignment_expression** `pIndices = new WORD[dwBuffSize*3]`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L569) **binary_expression** `dwBuffSize*3`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L569) **new_expression** `new WORD[dwBuffSize*3]`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L570) **binary_expression** `sizeof(WORD)*dwBuffSize`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L570) **binary_expression** `sizeof(WORD)*dwBuffSize*3`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L570) **call_expression** `SFile.ReadBuffer ( pIndices, sizeof(WORD)*dwBuffSize*3 )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L570) **sizeof_expression** `sizeof(WORD)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L575) **assignment_expression** `m_dwFaces = dwBuffSize`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L579) **call_expression** `SAFE_RELEASE ( m_pIB )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L580) **binary_expression** `m_dwFaces*3`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L580) **binary_expression** `m_dwFaces*3*sizeof(WORD)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L580) **call_expression** `pd3dDevice->CreateIndexBuffer ( m_dwFaces*3*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L580) **sizeof_expression** `sizeof(WORD)`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L582) **call_expression** `m_pIB->Lock( 0, 0, (VOID**)&pDestIndices, NULL )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L582) **cast_expression** `(VOID**)&pDestIndices`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L583) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L583) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L583) **call_expression** `memcpy ( pDestIndices, pIndices, sizeof(WORD)*m_dwFaces*3 )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L583) **sizeof_expression** `sizeof(WORD)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L584) **call_expression** `m_pIB->Unlock ()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L586) **call_expression** `SAFE_DELETE_ARRAY(pIndices)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L591) **call_expression** `SAFE_DELETE_ARRAY ( m_pTexUV )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L592) **assignment_expression** `m_pTexUV = new D3DXVECTOR2[m_dwVertices]`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L592) **new_expression** `new D3DXVECTOR2[m_dwVertices]`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L593) **binary_expression** `sizeof(D3DXVECTOR2)*m_dwVertices`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L593) **call_expression** `SFile.ReadBuffer ( m_pTexUV, sizeof(D3DXVECTOR2)*m_dwVertices )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L593) **sizeof_expression** `sizeof(D3DXVECTOR2)`


### DxEffectWaterLight::LoadBuffer — [L596–675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L596-L675)

`void DxEffectWaterLight::LoadBuffer ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L602) **binary_expression** `SFile >> dwBuffSize`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L604) **binary_expression** `dwVer > VERSION`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L604) **if_statement** `if ( dwVer > VERSION )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L606) **call_expression** `CDebugSet::ErrorVersion( "<string>", SFile.GetFileName(), dwVer )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L606) **call_expression** `SFile.GetFileName()`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L607) **call_expression** `SFile.GetfTell()`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L607) **init_declarator** `dwCur = SFile.GetfTell()`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L608) **binary_expression** `dwCur+dwBuffSize`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L608) **call_expression** `SFile.SetOffSet ( dwCur+dwBuffSize )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L609) **return_statement** `return;`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L613) **binary_expression** `SFile >> m_fHighHeight`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L614) **binary_expression** `SFile >> m_fMiddleHeight`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L615) **binary_expression** `SFile >> m_fLowerHeight`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L618) **binary_expression** `SFile >> m_pDiffNum`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L619) **if_statement** `if ( m_pDiffNum )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L621) **call_expression** `SAFE_DELETE_ARRAY ( m_pDiffVertex )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L622) **assignment_expression** `m_pDiffVertex = new DIFFVERTEX[m_pDiffNum]`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L622) **new_expression** `new DIFFVERTEX[m_pDiffNum]`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L623) **binary_expression** `sizeof(DIFFVERTEX)*m_pDiffNum`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L623) **call_expression** `SFile.ReadBuffer ( m_pDiffVertex, sizeof(DIFFVERTEX)*m_pDiffNum )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L623) **sizeof_expression** `sizeof(DIFFVERTEX)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L628) **binary_expression** `SFile >> dwBuffSize`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L629) **assignment_expression** `pbBuff = new BYTE[sizeof(WATERVERTEX)*dwBuffSize]`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L629) **binary_expression** `sizeof(WATERVERTEX)*dwBuffSize`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L629) **new_expression** `new BYTE[sizeof(WATERVERTEX)*dwBuffSize]`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L629) **sizeof_expression** `sizeof(WATERVERTEX)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L630) **binary_expression** `sizeof(WATERVERTEX)*dwBuffSize`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L630) **call_expression** `SFile.ReadBuffer ( pbBuff, sizeof(WATERVERTEX)*dwBuffSize )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L630) **sizeof_expression** `sizeof(WATERVERTEX)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L634) **assignment_expression** `m_dwVertices = dwBuffSize`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L638) **call_expression** `SAFE_RELEASE ( m_pVB )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L639) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L639) **binary_expression** `m_dwVertices*sizeof(WATERVERTEX)`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L639) **call_expression** `pd3dDevice->CreateVertexBuffer ( m_dwVertices*sizeof(WATERVERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, WATERVERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pVB, NULL )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L639) **sizeof_expression** `sizeof(WATERVERTEX)`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L641) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pbPoints, D3DLOCK_NOOVERWRITE )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L641) **cast_expression** `(VOID**)&pbPoints`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L642) **binary_expression** `sizeof(WATERVERTEX)*dwBuffSize`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L642) **call_expression** `memcpy ( pbPoints, pbBuff, sizeof(WATERVERTEX)*dwBuffSize )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L642) **sizeof_expression** `sizeof(WATERVERTEX)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L643) **call_expression** `m_pVB->Unlock ()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L645) **call_expression** `SAFE_DELETE(pbBuff)`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L650) **binary_expression** `SFile >> dwBuffSize`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L651) **assignment_expression** `pbBuff = new BYTE[sizeof(WORD)*dwBuffSize*3]`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L651) **binary_expression** `sizeof(WORD)*dwBuffSize`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L651) **binary_expression** `sizeof(WORD)*dwBuffSize*3`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L651) **new_expression** `new BYTE[sizeof(WORD)*dwBuffSize*3]`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L651) **sizeof_expression** `sizeof(WORD)`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L652) **binary_expression** `sizeof(WORD)*dwBuffSize`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L652) **binary_expression** `sizeof(WORD)*dwBuffSize*3`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L652) **call_expression** `SFile.ReadBuffer ( pbBuff, sizeof(WORD)*dwBuffSize*3 )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L652) **sizeof_expression** `sizeof(WORD)`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L656) **assignment_expression** `m_dwFaces = dwBuffSize`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L660) **call_expression** `SAFE_RELEASE ( m_pIB )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L661) **binary_expression** `m_dwFaces*3`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L661) **binary_expression** `m_dwFaces*3*sizeof(WORD)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L661) **call_expression** `pd3dDevice->CreateIndexBuffer ( m_dwFaces*3*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L661) **sizeof_expression** `sizeof(WORD)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L663) **call_expression** `m_pIB->Lock( 0, 0, (VOID**)&pbPoints, NULL )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L663) **cast_expression** `(VOID**)&pbPoints`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L664) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L664) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L664) **call_expression** `memcpy ( pbPoints, pbBuff, sizeof(WORD)*m_dwFaces*3 )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L664) **sizeof_expression** `sizeof(WORD)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L665) **call_expression** `m_pIB->Unlock ()`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L667) **call_expression** `SAFE_DELETE(pbBuff)`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L672) **call_expression** `SAFE_DELETE_ARRAY ( m_pTexUV )`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L673) **assignment_expression** `m_pTexUV = new D3DXVECTOR2[m_dwVertices]`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L673) **new_expression** `new D3DXVECTOR2[m_dwVertices]`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L674) **binary_expression** `sizeof(D3DXVECTOR2)*m_dwVertices`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L674) **call_expression** `SFile.ReadBuffer ( m_pTexUV, sizeof(D3DXVECTOR2)*m_dwVertices )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L674) **sizeof_expression** `sizeof(D3DXVECTOR2)`


### DxEffectWaterLight::CloneData — [L677–766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L677-L766)

`HRESULT DxEffectWaterLight::CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L681) **cast_expression** `(DxEffectWaterLight*) pSrcEffect`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L681) **init_declarator** `* pSrcWater = (DxEffectWaterLight*) pSrcEffect`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L682) **call_expression** `GASSERT(pSrcWater->m_pVB)`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L683) **call_expression** `GASSERT(pSrcWater->m_pIB)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L684) **call_expression** `GASSERT(pd3dDevice)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L686) **assignment_expression** `m_fHighHeight = pSrcWater->m_fHighHeight`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L687) **assignment_expression** `m_fMiddleHeight = pSrcWater->m_fMiddleHeight`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L688) **assignment_expression** `m_fLowerHeight = pSrcWater->m_fLowerHeight`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L690) **assignment_expression** `m_pDiffNum = pSrcWater->m_pDiffNum`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L692) **if_statement** `if ( pSrcWater->m_pDiffVertex )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L694) **call_expression** `SAFE_DELETE_ARRAY(m_pDiffVertex)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L695) **assignment_expression** `m_pDiffVertex = new DIFFVERTEX[m_pDiffNum]`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L695) **new_expression** `new DIFFVERTEX[m_pDiffNum]`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L696) **binary_expression** `sizeof(DIFFVERTEX)*m_pDiffNum`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L696) **call_expression** `memcpy ( m_pDiffVertex, pSrcWater->m_pDiffVertex, sizeof(DIFFVERTEX)*m_pDiffNum )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L696) **sizeof_expression** `sizeof(DIFFVERTEX)`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L699) **assignment_expression** `m_dwVertices = pSrcWater->m_dwVertices`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L700) **assignment_expression** `m_dwFaces = pSrcWater->m_dwFaces`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L702) **call_expression** `SAFE_RELEASE(m_pVB)`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L703) **call_expression** `SAFE_RELEASE(m_pIB)`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L709) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L709) **binary_expression** `m_dwVertices*sizeof(WATERVERTEX)`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L709) **call_expression** `pd3dDevice->CreateVertexBuffer ( m_dwVertices*sizeof(WATERVERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, WATERVERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pVB, NULL )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L709) **sizeof_expression** `sizeof(WATERVERTEX)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L712) **assignment_expression** `hr = pSrcWater->m_pVB->Lock( 0, 0, (VOID**)&pbSrcPoints, D3DLOCK_NOOVERWRITE )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L712) **call_expression** `pSrcWater->m_pVB->Lock( 0, 0, (VOID**)&pbSrcPoints, D3DLOCK_NOOVERWRITE )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L712) **cast_expression** `(VOID**)&pbSrcPoints`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L713) **call_expression** `FAILED(hr)`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L713) **goto_statement** `goto E_ERROR;`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L713) **if_statement** `if (FAILED(hr))`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L715) **assignment_expression** `hr = m_pVB->Lock( 0, 0, (VOID**)&pbDesPoints, D3DLOCK_NOOVERWRITE )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L715) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pbDesPoints, D3DLOCK_NOOVERWRITE )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L715) **cast_expression** `(VOID**)&pbDesPoints`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L716) **call_expression** `FAILED(hr)`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L716) **goto_statement** `goto E_ERROR;`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L716) **if_statement** `if (FAILED(hr))`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L718) **binary_expression** `sizeof(WATERVERTEX)*m_dwVertices`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L718) **call_expression** `memcpy ( pbDesPoints, pbSrcPoints, sizeof(WATERVERTEX)*m_dwVertices )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L718) **sizeof_expression** `sizeof(WATERVERTEX)`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L720) **call_expression** `pSrcWater->m_pVB->Unlock ()`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L721) **call_expression** `m_pVB->Unlock ()`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L727) **binary_expression** `m_dwFaces*3`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L727) **binary_expression** `m_dwFaces*3*sizeof(WORD)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L727) **call_expression** `pd3dDevice->CreateIndexBuffer ( m_dwFaces*3*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L727) **sizeof_expression** `sizeof(WORD)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L729) **assignment_expression** `hr = pSrcWater->m_pIB->Lock ( 0, 0, (VOID**)&pbSrcPoints, NULL )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L729) **call_expression** `pSrcWater->m_pIB->Lock ( 0, 0, (VOID**)&pbSrcPoints, NULL )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L729) **cast_expression** `(VOID**)&pbSrcPoints`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L730) **call_expression** `FAILED(hr)`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L730) **goto_statement** `goto E_ERROR;`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L730) **if_statement** `if (FAILED(hr))`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L732) **assignment_expression** `hr = m_pIB->Lock ( 0, 0, (VOID**)&pbDesPoints, NULL )`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L732) **call_expression** `m_pIB->Lock ( 0, 0, (VOID**)&pbDesPoints, NULL )`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L732) **cast_expression** `(VOID**)&pbDesPoints`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L733) **call_expression** `FAILED(hr)`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L733) **goto_statement** `goto E_ERROR;`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L733) **if_statement** `if (FAILED(hr))`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L735) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L735) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L735) **call_expression** `memcpy ( pbDesPoints, pbSrcPoints, sizeof(WORD)*m_dwFaces*3 )`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L735) **sizeof_expression** `sizeof(WORD)`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L737) **call_expression** `pSrcWater->m_pIB->Unlock ()`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L738) **call_expression** `m_pIB->Unlock ()`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L744) **if_statement** `if ( pSrcWater->m_pTexUV )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L746) **call_expression** `SAFE_DELETE_ARRAY(m_pTexUV)`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L747) **assignment_expression** `m_pTexUV = new D3DXVECTOR2[m_dwVertices]`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L747) **new_expression** `new D3DXVECTOR2[m_dwVertices]`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L748) **binary_expression** `sizeof(D3DXVECTOR2)*m_dwVertices`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L748) **call_expression** `memcpy ( m_pTexUV, pSrcWater->m_pTexUV, sizeof(D3DXVECTOR2)*m_dwVertices )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L748) **sizeof_expression** `sizeof(D3DXVECTOR2)`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L751) **return_statement** `return S_OK;`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L755) **call_expression** `pSrcWater->m_pVB->Unlock ()`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L756) **call_expression** `pSrcWater->m_pIB->Unlock ()`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L758) **call_expression** `m_pVB->Unlock ()`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L759) **call_expression** `m_pIB->Unlock ()`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L761) **call_expression** `SAFE_RELEASE(m_pVB)`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L762) **call_expression** `SAFE_RELEASE(m_pIB)`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L765) **return_statement** `return E_FAIL;`


### DxEffectWaterLight::SetBoundBox — [L768–793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L768-L793)

`HRESULT DxEffectWaterLight::SetBoundBox ( LPD3DXMESH pMesh )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L770) **call_expression** `pMesh->GetNumVertices()`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L770) **init_declarator** `dwVertices = pMesh->GetNumVertices()`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L773) **call_expression** `pMesh->LockVertexBuffer ( 0, (VOID**)&pVertices )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L773) **cast_expression** `(VOID**)&pVertices`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L775) **assignment_expression** `m_fMaxX = m_fMinX = pVertices[0].Pos.x`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L775) **assignment_expression** `m_fMinX = pVertices[0].Pos.x`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L776) **assignment_expression** `m_fMaxY = m_fMinY = pVertices[0].Pos.y`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L776) **assignment_expression** `m_fMinY = pVertices[0].Pos.y`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L777) **assignment_expression** `m_fMaxZ = m_fMinZ = pVertices[0].Pos.z`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L777) **assignment_expression** `m_fMinZ = pVertices[0].Pos.z`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L779) **binary_expression** `i<dwVertices`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L779) **for_statement** `for ( DWORD i=0; i<dwVertices; i++ )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L779) **init_declarator** `i=0`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L779) **update_expression** `i++`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L781) **assignment_expression** `m_fMaxX = (m_fMaxX > pVertices[i].Pos.x) ? m_fMaxX : pVertices[i].Pos.x`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L781) **binary_expression** `m_fMaxX > pVertices[i].Pos.x`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L781) **conditional_expression** `(m_fMaxX > pVertices[i].Pos.x) ? m_fMaxX : pVertices[i].Pos.x`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L782) **assignment_expression** `m_fMinX = (m_fMinX > pVertices[i].Pos.x) ? pVertices[i].Pos.x : m_fMinX`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L782) **binary_expression** `m_fMinX > pVertices[i].Pos.x`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L782) **conditional_expression** `(m_fMinX > pVertices[i].Pos.x) ? pVertices[i].Pos.x : m_fMinX`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L784) **assignment_expression** `m_fMaxY = (m_fMaxY > pVertices[i].Pos.y) ? m_fMaxY : pVertices[i].Pos.y`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L784) **binary_expression** `m_fMaxY > pVertices[i].Pos.y`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L784) **conditional_expression** `(m_fMaxY > pVertices[i].Pos.y) ? m_fMaxY : pVertices[i].Pos.y`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L785) **assignment_expression** `m_fMinY = (m_fMinY > pVertices[i].Pos.y) ? pVertices[i].Pos.y : m_fMinY`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L785) **binary_expression** `m_fMinY > pVertices[i].Pos.y`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L785) **conditional_expression** `(m_fMinY > pVertices[i].Pos.y) ? pVertices[i].Pos.y : m_fMinY`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L787) **assignment_expression** `m_fMaxZ = (m_fMaxZ > pVertices[i].Pos.z) ? m_fMaxZ : pVertices[i].Pos.z`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L787) **binary_expression** `m_fMaxZ > pVertices[i].Pos.z`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L787) **conditional_expression** `(m_fMaxZ > pVertices[i].Pos.z) ? m_fMaxZ : pVertices[i].Pos.z`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L788) **assignment_expression** `m_fMinZ = (m_fMinZ > pVertices[i].Pos.z) ? pVertices[i].Pos.z : m_fMinZ`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L788) **binary_expression** `m_fMinZ > pVertices[i].Pos.z`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L788) **conditional_expression** `(m_fMinZ > pVertices[i].Pos.z) ? pVertices[i].Pos.z : m_fMinZ`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L790) **call_expression** `pMesh->UnlockVertexBuffer ()`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L792) **return_statement** `return S_OK;`


### DxEffectWaterLight::GetAABBSize — [L795–809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L795-L809)

`void DxEffectWaterLight::GetAABBSize( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L797) **assignment_expression** `vMax.x = m_fMaxX`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L798) **assignment_expression** `vMax.y = m_fMaxY`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L799) **assignment_expression** `vMax.z = m_fMaxZ`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L801) **assignment_expression** `vMin.x = m_fMinX`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L802) **assignment_expression** `vMin.y = m_fMinY`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L803) **assignment_expression** `vMin.z = m_fMinZ`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L806) **call_expression** `D3DXMatrixIdentity ( &matIdentity )`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L808) **call_expression** `COLLISION::TransformAABB( vMax, vMin, matIdentity )`


### DxEffectWaterLight::IsDetectDivision — [L812–820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L812-L820)

`BOOL DxEffectWaterLight::IsDetectDivision( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L815) **assignment_expression** `vCenter.x = 0.f`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L816) **assignment_expression** `vCenter.y = 0.f`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L817) **assignment_expression** `vCenter.z = 0.f`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L819) **call_expression** `COLLISION::IsWithInPoint( vDivMax, vDivMin, vCenter )`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L819) **return_statement** `return COLLISION::IsWithInPoint( vDivMax, vDivMin, vCenter );`


## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L17) **binary_expression** `D3DFVF_XYZ\|D3DFVF_NORMAL`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L17) **binary_expression** `D3DFVF_XYZ\|D3DFVF_NORMAL\|D3DFVF_TEX1`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L17) **init_declarator** `DxEffectWaterLight::VERTEX::FVF = D3DFVF_XYZ\|D3DFVF_NORMAL\|D3DFVF_TEX1`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L18) **binary_expression** `D3DFVF_XYZ\|D3DFVF_DIFFUSE`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L18) **binary_expression** `D3DFVF_XYZ\|D3DFVF_DIFFUSE\|D3DFVF_TEX2`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L18) **init_declarator** `DxEffectWaterLight::WATERVERTEX::FVF = D3DFVF_XYZ\|D3DFVF_DIFFUSE\|D3DFVF_TEX2`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L19) **init_declarator** `DxEffectWaterLight::TYPEID = DEF_EFFECT_WATERLIGHT`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L20) **init_declarator** `DxEffectWaterLight::VERSION = 0x00000101`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L21) **init_declarator** `DxEffectWaterLight::NAME[] = "<string>"`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L22) **init_declarator** `DxEffectWaterLight::FLAG = _EFF_REPLACE`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp#L66) **init_declarator** `DxEffectWaterLight::m_pSavedStateBlock = NULL`
