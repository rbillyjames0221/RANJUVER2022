# RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp — part 1

[Back to file index](DxEffectCloth.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L6) `../Meshs/DxFrameMesh.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxFrameMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L8) `../DxEffect/DxEffectMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L9) `../DxCommon/editmeshs.h` — relative-casefold: [RanSource/Lib_Engine/DxCommon/EditMeshs.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/EditMeshs.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L10) `../DxCommon/DxRenderStates.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxRenderStates.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L11) `../DxCommon/DxDynamicVB.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxDynamicVB.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDynamicVB.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L12) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L13) `./DxEffectCloth.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectCloth.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.h)


## Types, fields, declarations, enumerators and macros
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L16-L17) **preproc_def** `#define DAMPING 2.0f`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L19-L20) **preproc_def** `#define new DEBUG_NEW`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L23) **declaration** `const DWORD DxEffectCloth::TYPEID = DEF_EFFECT_CLOTH;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L24) **declaration** `const DWORD DxEffectCloth::VERSION = 0x00000104;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L25) **declaration** `const char DxEffectCloth::NAME[] = "<string>";`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L26) **declaration** `const DWORD DxEffectCloth::FLAG = _EFF_REPLACE;`


## Conditional compilation and directives
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L16) `#define DAMPING 2.0f`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L18) `#ifdef _DEBUG`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L19) `#define new DEBUG_NEW`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L20) `#endif`


## Function list
- [L28–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L28-L33) `void DxEffectCloth::GetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer )` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L35–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L35-L114) `void DxEffectCloth::SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L120–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L120-L149) `DxEffectCloth::DxEffectCloth() : m_bEachRender(TRUE), m_iNodeCount(0), m_fCoEfficient(400.0f), m_fWindConstant(1.0f), m_vWindDirection(D3DXVECTOR3(1.0f, 0.0f, 1.0f)), m_fWindForce(3.0f), m_fGravity(-3.81f), m_bAlphaMap(FALSE), m_pddsTexture(NULL), m_fTime(0.0f), m_iWindMin(0), m_bPlay(true), m_dwNumVertices(0), m_dwNumIndices(0), m_dwNumLockIndex(0), m_pLockIndex(NULL), m_pNodeTable(NULL), m_pParticle(NULL), m_pTempLockIndex(NULL), m_pBaseVertArray(NULL), m_pBaseIndexArray(NULL), m_pVertArray(NULL), m_pIndexArray(NULL), m_pIB(NULL), m_fSumTime(0.f)` → [`DxEffectCloth`](../../../symbols/25.md#sym-255f01ac8055d4ee8e0a831be7961558f36a6570)
- [L151–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L151-L166) `DxEffectCloth::~DxEffectCloth()` → [`~DxEffectCloth`](../../../symbols/de.md#sym-deb541b4a769fba541185135d59cc6d80f628cf4)
- [L168–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L168-L171) `HRESULT DxEffectCloth::CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`CreateDevice`](../../../symbols/de.md#sym-de276deff051fa8de7db996639006882912c22cb)
- [L173–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L173-L176) `HRESULT DxEffectCloth::ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`ReleaseDevice`](../../../symbols/f9.md#sym-f949418f7280417adfaf7ab0ddc3a64d3d8a5daa)
- [L178–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L178-L205) `HRESULT DxEffectCloth::AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToDxFrameChild`](../../../symbols/53.md#sym-5337b44d3f90da77b652a4a8a81542886770914a)
- [L207–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L207-L224) `HRESULT DxEffectCloth::AdaptToDxFrame ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToDxFrame`](../../../symbols/69.md#sym-6992f3a9dc72d196c937f018edfee4142436b173)
- [L226–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L226-L240) `HRESULT DxEffectCloth::AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToEffList`](../../../symbols/28.md#sym-289344593b5a9a34cce4b7009d856a4015745fad)
- [L242–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L242-L259) `HRESULT DxEffectCloth::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L261–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L261-L267) `HRESULT DxEffectCloth::DeleteDeviceObjects ()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L269–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L269-L277) `HRESULT DxEffectCloth::FrameMove ( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L279–384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L279-L384) `HRESULT DxEffectCloth::MeshUpdate ()` → [`MeshUpdate`](../../../symbols/09.md#sym-09086d1e7065b54d38b08e846556441d06458e33)
- [L386–523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L386-L523) `HRESULT DxEffectCloth::Render ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L525–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L525-L544) `void DxEffectCloth::DeleteClothData( int a )` → [`DeleteClothData`](../../../symbols/36.md#sym-3622e3d8731677c012541c1d99140321c0664d56)
- [L546–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L546-L601) `void DxEffectCloth::XFileLoad( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMESH pLocalMesh )` → [`XFileLoad`](../../../symbols/25.md#sym-2564eae91197784963705d8fcf979f022027ddff)
- [L603–619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L603-L619) `void DxEffectCloth::BaseBuffToDynamicBuff ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`BaseBuffToDynamicBuff`](../../../symbols/12.md#sym-12d3a31cde72ae84f845a8a7ee219c46fcfcabdf)
- [L623–688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L623-L688) `void DxEffectCloth::CreateNodeTable( VERTEX *pVertices, DWORD dwNumIndices, WORD *pIndices )` → [`CreateNodeTable`](../../../symbols/c9.md#sym-c9d1b5ca529656d105a35d80e6639c666cfe0c32)
- [L690–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L690-L698) `void DxEffectCloth::SetParticle(int index, D3DXVECTOR3 &vPosition )` → [`SetParticle`](../../../symbols/d5.md#sym-d5202a9b6ea59fdbbd08f348b70afb00c92f6c68)
- [L703–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L703-L749) `BOOL DxEffectCloth::CreateVertex( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwNumVertices, VERTEX* pVertices, DWORD dwNumIndices, WORD* pIndices )` → [`CreateVertex`](../../../symbols/53.md#sym-537e0096ce1a20b1c477721184f1dbfa98e8123a)
- [L753–780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L753-L780) `void DxEffectCloth::ComputeNormal(int nVertices, VERTEX *pVertices, int nIndices, WORD *pIndices )` → [`ComputeNormal`](../../../symbols/94.md#sym-94b49fece9564c7d1b79e1e248436deb7a1e9e9d)
- [L783–787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L783-L787) `inline float DxEffectCloth::Random( int nMin, int nMax )` → [`Random`](../../../symbols/58.md#sym-58d888c08aa561f370e38cee976121532a883d71)
- [L789–851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L789-L851) `void DxEffectCloth::SetParticleLock( int index , BOOL bLook )` → [`SetParticleLock`](../../../symbols/00.md#sym-00e043c9b0bbcc265c0c2b1b75bae587bfc5e2b2)
- [L853–862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L853-L862) `void DxEffectCloth::SetIndexLock()` → [`SetIndexLock`](../../../symbols/82.md#sym-82a9179eda90355c5b1a238b95b99a6459237870)
- [L864–874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L864-L874) `void DxEffectCloth::GetIndexLock()` → [`GetIndexLock`](../../../symbols/66.md#sym-66553545eb73ab9880aed0524b2c682b7673d7c1)
- [L876–884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L876-L884) `char* DxEffectCloth::GetStrList( DWORD i )` → [`GetStrList`](../../../symbols/78.md#sym-782e605021d6216c087b60b8b68e7e38c3863d4b)
- [L886–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L886-L891) `DWORD DxEffectCloth::GetdwVertex( DWORD i )` → [`GetdwVertex`](../../../symbols/0d.md#sym-0df01d2fff34fe7b9523de6147ec6c4e338d6891)
- [L893–965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L893-L965) `void DxEffectCloth::GetAABBSize ( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )` → [`GetAABBSize`](../../../symbols/89.md#sym-8957c64d8b540f246f788b13ea31481167306ef6)
- [L967–982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L967-L982) `BOOL DxEffectCloth::IsDetectDivision ( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )` → [`IsDetectDivision`](../../../symbols/2d.md#sym-2d006c0c2da7b27b8fd5feb142463cbc1b79c503)
- [L984–1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L984-L1006) `void DxEffectCloth::SaveBuffer ( CSerialFile &SFile )` → [`SaveBuffer`](../../../symbols/25.md#sym-2548dab62d65c365a02b6dcd1a7d43ae1883799e)
- [L1008–1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L1008-L1092) `void DxEffectCloth::LoadBufferSet ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice )` → [`LoadBufferSet`](../../../symbols/0e.md#sym-0e0f2a8897ed1bb85dd2d37cedd550cfd02053b5)
- [L1094–1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L1094-L1178) `void DxEffectCloth::LoadBuffer ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice )` → [`LoadBuffer`](../../../symbols/e5.md#sym-e55cb03c22c824b15885b92c98bef547f38ae5c8)
- [L1180–1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L1180-L1245) `HRESULT DxEffectCloth::CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice )` → [`CloneData`](../../../symbols/5e.md#sym-5ed6fd017e6d0cc4aff6142221afb592bb7ecff9)


### DxEffectCloth::GetProperty — [L28–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L28-L33)

`void DxEffectCloth::GetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L30) **assignment_expression** `pProp = (PBYTE) &m_Property`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L30) **binary_expression** `(PBYTE) &m_Property`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L31) **assignment_expression** `dwSize = sizeof(CLOTH_PROPERTY)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L31) **sizeof_expression** `sizeof(CLOTH_PROPERTY)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L32) **assignment_expression** `dwVer = VERSION`


### DxEffectCloth::SetProperty — [L35–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L35-L114)

`void DxEffectCloth::SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L37) **binary_expression** `dwSize==sizeof(CLOTH_PROPERTY)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L37) **binary_expression** `dwVer==VERSION`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L37) **binary_expression** `dwVer==VERSION && dwSize==sizeof(CLOTH_PROPERTY)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L37) **if_statement** `if ( ( dwVer==VERSION && dwSize==sizeof(CLOTH_PROPERTY) ) )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L37) **sizeof_expression** `sizeof(CLOTH_PROPERTY)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L39) **call_expression** `memcpy ( &m_Property, pProp, dwSize )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L41) **binary_expression** `( dwVer==0x103 \|\| dwVer==0x102) && dwSize==sizeof(CLOTH_PROPERTY_102_103)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L41) **binary_expression** `dwSize==sizeof(CLOTH_PROPERTY_102_103)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L41) **binary_expression** `dwVer==0x102`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L41) **binary_expression** `dwVer==0x103`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L41) **binary_expression** `dwVer==0x103 \|\| dwVer==0x102`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L41) **if_statement** `if( ( ( dwVer==0x103 \|\| dwVer==0x102) && dwSize==sizeof(CLOTH_PROPERTY_102_103) ) )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L41) **sizeof_expression** `sizeof(CLOTH_PROPERTY_102_103)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L44) **call_expression** `memcpy ( &sProp, pProp, dwSize )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L46) **assignment_expression** `m_bPlay = sProp.m_bPlay`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L47) **assignment_expression** `m_iNodeCount = sProp.m_iNodeCount`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L48) **assignment_expression** `m_fCoEfficient = sProp.m_fCoEfficient`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L49) **assignment_expression** `m_vWindDirection = sProp.m_vWindDirection`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L50) **assignment_expression** `m_fWindForce = sProp.m_fWindForce`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L51) **assignment_expression** `m_fGravity = sProp.m_fGravity`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L52) **call_expression** `StringCchCopy( m_szTexture, MAX_PATH, sProp.m_szTexture )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L54) **assignment_expression** `m_bEachRender = TRUE`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L56) **binary_expression** `dwSize==sizeof(CLOTH_PROPERTY_101)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L56) **binary_expression** `dwVer==0x101`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L56) **binary_expression** `dwVer==0x101 && dwSize==sizeof(CLOTH_PROPERTY_101)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L56) **if_statement** `if ( ( dwVer==0x101 && dwSize==sizeof(CLOTH_PROPERTY_101) ) )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L56) **sizeof_expression** `sizeof(CLOTH_PROPERTY_101)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L59) **call_expression** `memcpy ( &Prop101, pProp, dwSize )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L61) **assignment_expression** `m_bPlay = Prop101.m_bPlay`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L62) **assignment_expression** `m_iNodeCount = Prop101.m_iNodeCount`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L63) **assignment_expression** `m_fCoEfficient = Prop101.m_fCoEfficient`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L64) **assignment_expression** `m_vWindDirection = Prop101.m_vWindDirection`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L65) **assignment_expression** `m_vWindDirection = D3DXVECTOR3(1.f,0.f,1.f)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L65) **call_expression** `D3DXVECTOR3(1.f,0.f,1.f)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L66) **assignment_expression** `m_fWindForce = Prop101.m_fWindForce`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L67) **assignment_expression** `m_fWindForce = 1.5f`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L68) **assignment_expression** `m_fGravity = Prop101.m_fGravity`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L69) **call_expression** `StringCchCopy( m_szTexture, MAX_PATH, Prop101.m_szTexture )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L71) **assignment_expression** `m_bEachRender = TRUE`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L73) **binary_expression** `dwSize==sizeof(CLOTH_PROPERTY_100)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L73) **binary_expression** `dwVer==0x101`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L73) **binary_expression** `dwVer==0x101 && dwSize==sizeof(CLOTH_PROPERTY_100)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L73) **if_statement** `if ( dwVer==0x101 && dwSize==sizeof(CLOTH_PROPERTY_100) ) // 프로퍼티는 0x100, 0x101 이 동일하다.`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L73) **sizeof_expression** `sizeof(CLOTH_PROPERTY_100)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L76) **call_expression** `memcpy ( &Prop100, pProp, dwSize )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L78) **assignment_expression** `m_bPlay = Prop100.m_bPlay`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L79) **assignment_expression** `m_iNodeCount = Prop100.m_iNodeCount`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L80) **assignment_expression** `m_fCoEfficient = Prop100.m_fCoEfficient`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L81) **assignment_expression** `m_vWindDirection = Prop100.m_vWindDirection`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L82) **assignment_expression** `m_vWindDirection = D3DXVECTOR3(1.f,0.f,1.f)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L82) **call_expression** `D3DXVECTOR3(1.f,0.f,1.f)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L83) **assignment_expression** `m_fWindForce = Prop100.m_fWindForce`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L84) **assignment_expression** `m_fWindForce = 1.5f`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L85) **assignment_expression** `m_fGravity = Prop100.m_fGravity`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L86) **call_expression** `StringCchCopy( m_szTexture, MAX_PATH, Prop100.m_szTexture )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L88) **assignment_expression** `m_bEachRender = TRUE`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L90) **binary_expression** `dwSize==sizeof(CLOTH_PROPERTY_100)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L90) **binary_expression** `dwVer==0x100`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L90) **binary_expression** `dwVer==0x100 && dwSize==sizeof(CLOTH_PROPERTY_100)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L90) **if_statement** `if ( dwVer==0x100 && dwSize==sizeof(CLOTH_PROPERTY_100) ) // 프로퍼티는 0x100, 0x101 이 동일하다.`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L90) **sizeof_expression** `sizeof(CLOTH_PROPERTY_100)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L93) **call_expression** `memcpy ( &Prop100, pProp, dwSize )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L95) **assignment_expression** `m_bPlay = Prop100.m_bPlay`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L96) **assignment_expression** `m_iNodeCount = Prop100.m_iNodeCount`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L97) **assignment_expression** `m_fCoEfficient = Prop100.m_fCoEfficient`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L98) **assignment_expression** `m_vWindDirection = Prop100.m_vWindDirection`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L99) **assignment_expression** `m_vWindDirection = D3DXVECTOR3(1.f,0.f,1.f)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L99) **call_expression** `D3DXVECTOR3(1.f,0.f,1.f)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L100) **assignment_expression** `m_fWindForce = Prop100.m_fWindForce`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L101) **assignment_expression** `m_fWindForce = 1.5f`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L102) **assignment_expression** `m_fGravity = Prop100.m_fGravity`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L103) **call_expression** `StringCchCopy( m_szTexture, MAX_PATH, Prop100.m_szTexture )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L105) **assignment_expression** `m_bEachRender = TRUE`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L109) **call_expression** `CDebugSet::ErrorVersion( "<string>", dwVer )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L113) **assignment_expression** `m_bPlay = true`


### DxEffectCloth::DxEffectCloth — [L120–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L120-L149)

`DxEffectCloth::DxEffectCloth() : m_bEachRender(TRUE), m_iNodeCount(0), m_fCoEfficient(400.0f), m_fWindConstant(1.0f), m_vWindDirection(D3DXVECTOR3(1.0f, 0.0f, 1.0f)), m_fWindForce(3.0f), m_fGravity(-3.81f), m_bAlphaMap(FALSE), m_pddsTexture(NULL), m_fTime(0.0f), m_iWindMin(0), m_bPlay(true), m_dwNumVertices(0), m_dwNumIndices(0), m_dwNumLockIndex(0), m_pLockIndex(NULL), m_pNodeTable(NULL), m_pParticle(NULL), m_pTempLockIndex(NULL), m_pBaseVertArray(NULL), m_pBaseIndexArray(NULL), m_pVertArray(NULL), m_pIndexArray(NULL), m_pIB(NULL), m_fSumTime(0.f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L125) **call_expression** `D3DXVECTOR3(1.0f, 0.0f, 1.0f)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L147) **call_expression** `StringCchCopy( m_szTexture, MAX_PATH, "<string>" )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L148) **call_expression** `D3DXMatrixIdentity ( &m_matWorld )`


### DxEffectCloth::~DxEffectCloth — [L151–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L151-L166)

`DxEffectCloth::~DxEffectCloth()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L153) **call_expression** `SAFE_DELETE_ARRAY(m_szAdaptFrame)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L155) **call_expression** `SAFE_DELETE_ARRAY( m_pBaseVertArray )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L156) **call_expression** `SAFE_DELETE_ARRAY( m_pBaseIndexArray )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L157) **call_expression** `SAFE_DELETE_ARRAY( m_pVertArray )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L158) **call_expression** `SAFE_DELETE_ARRAY( m_pIndexArray )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L159) **call_expression** `SAFE_RELEASE( m_pIB )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L161) **call_expression** `SAFE_DELETE_ARRAY ( m_pLockIndex )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L162) **call_expression** `SAFE_DELETE_ARRAY ( m_pParticle )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L163) **call_expression** `SAFE_DELETE_ARRAY ( m_pNodeTable )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L165) **call_expression** `SAFE_DELETE_ARRAY ( m_pTempLockIndex )`


### DxEffectCloth::CreateDevice — [L168–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L168-L171)

`HRESULT DxEffectCloth::CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L170) **return_statement** `return S_OK;`


### DxEffectCloth::ReleaseDevice — [L173–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L173-L176)

`HRESULT DxEffectCloth::ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L175) **return_statement** `return S_OK;`


### DxEffectCloth::AdaptToDxFrameChild — [L178–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L178-L205)

`HRESULT DxEffectCloth::AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L180) **init_declarator** `hr = S_OK`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L183) **binary_expression** `pframeCur->pmsMeshs != NULL`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L183) **if_statement** `if ( pframeCur->pmsMeshs != NULL )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L185) **assignment_expression** `pmsMeshs = pframeCur->pmsMeshs`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L187) **binary_expression** `pmsMeshs != NULL`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L187) **while_statement** `while ( pmsMeshs != NULL )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L189) **if_statement** `if ( pmsMeshs->m_pLocalMesh )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L191) **assignment_expression** `m_matWorld = pframeCur->matCombined`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L194) **call_expression** `XFileLoad ( pd3dDevice, pmsMeshs->m_pLocalMesh )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L198) **call_expression** `BaseBuffToDynamicBuff ( pd3dDevice )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L200) **assignment_expression** `pmsMeshs = pmsMeshs->pMeshNext`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L204) **return_statement** `return hr;`


### DxEffectCloth::AdaptToDxFrame — [L207–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L207-L224)

`HRESULT DxEffectCloth::AdaptToDxFrame ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L209) **if_statement** `if ( !pFrame )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L209) **return_statement** `return S_OK;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L209) **unary_expression** `!pFrame`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L211) **assignment_expression** `this->pLocalFrameEffNext = pFrame->pEffect`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L212) **assignment_expression** `pFrame->pEffect = this`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L214) **if_statement** `if ( pFrame->szName )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L216) **call_expression** `SAFE_DELETE_ARRAY(m_szAdaptFrame)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L217) **binary_expression** `strlen(pFrame->szName)+1`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L217) **call_expression** `strlen(pFrame->szName)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L217) **init_declarator** `nStrLen = strlen(pFrame->szName)+1`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L218) **assignment_expression** `m_szAdaptFrame = new char[nStrLen]`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L218) **new_expression** `new char[nStrLen]`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L220) **call_expression** `StringCchCopy( m_szAdaptFrame, nStrLen, pFrame->szName )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L223) **call_expression** `AdaptToDxFrameChild ( pFrame, pd3dDevice )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L223) **return_statement** `return AdaptToDxFrameChild ( pFrame, pd3dDevice );`


### DxEffectCloth::AdaptToEffList — [L226–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L226-L240)

`HRESULT DxEffectCloth::AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L228) **call_expression** `GASSERT ( pFrame )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L230) **if_statement** `if ( pFrame->szName )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L232) **call_expression** `SAFE_DELETE_ARRAY(m_szAdaptFrame)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L233) **binary_expression** `strlen(pFrame->szName)+1`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L233) **call_expression** `strlen(pFrame->szName)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L233) **init_declarator** `nStrLen = strlen(pFrame->szName)+1`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L234) **assignment_expression** `m_szAdaptFrame = new char[nStrLen]`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L234) **new_expression** `new char[nStrLen]`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L236) **call_expression** `StringCchCopy( m_szAdaptFrame, nStrLen, pFrame->szName )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L239) **return_statement** `return S_OK;`


### DxEffectCloth::InitDeviceObjects — [L242–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L242-L259)

`HRESULT DxEffectCloth::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L246) **call_expression** `TextureManager::LoadTexture ( m_szTexture, pd3dDevice, m_pddsTexture, 0, 0, TRUE )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L248) **if_statement** `if( m_pddsTexture )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L250) **call_expression** `TextureManager::GetTexType( m_szTexture )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L250) **init_declarator** `emType = TextureManager::GetTexType( m_szTexture )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L251) **assignment_expression** `m_bAlphaMap = TRUE`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L251) **binary_expression** `emType==TextureManager::EMTT_ALPHA_HARD`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L251) **if_statement** `if( emType==TextureManager::EMTT_ALPHA_HARD )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L252) **assignment_expression** `m_bAlphaMap = TRUE`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L252) **binary_expression** `emType== TextureManager::EMTT_ALPHA_SOFT`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L252) **if_statement** `if( emType== TextureManager::EMTT_ALPHA_SOFT )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L253) **assignment_expression** `m_bAlphaMap = TRUE`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L253) **binary_expression** `emType== TextureManager::EMTT_ALPHA_SOFT01`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L253) **if_statement** `if( emType== TextureManager::EMTT_ALPHA_SOFT01 )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L254) **assignment_expression** `m_bAlphaMap = TRUE`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L254) **binary_expression** `emType== TextureManager::EMTT_ALPHA_SOFT02`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L254) **if_statement** `if( emType== TextureManager::EMTT_ALPHA_SOFT02 )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L255) **assignment_expression** `m_bAlphaMap = FALSE`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L258) **return_statement** `return S_OK;`


### DxEffectCloth::DeleteDeviceObjects — [L261–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L261-L267)

`HRESULT DxEffectCloth::DeleteDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L264) **call_expression** `TextureManager::ReleaseTexture( m_szTexture, m_pddsTexture )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L266) **return_statement** `return S_OK;`


### DxEffectCloth::FrameMove — [L269–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L269-L277)

`HRESULT DxEffectCloth::FrameMove ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L271) **assignment_expression** `m_fTime = fElapsedTime`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L274) **call_expression** `MeshUpdate()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L276) **return_statement** `return S_OK;`


### DxEffectCloth::MeshUpdate — [L279–384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L279-L384)

`HRESULT DxEffectCloth::MeshUpdate ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L285) **binary_expression** `m_pParticle == NULL`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L285) **if_statement** `if( m_pParticle == NULL )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L285) **return_statement** `return S_OK;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L289) **binary_expression** `m_bPlay && m_pVertArray`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L289) **if_statement** `if ( m_bPlay && m_pVertArray )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L291) **binary_expression** `i < (int)m_dwNumVertices`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L291) **cast_expression** `(int)m_dwNumVertices`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L291) **for_statement** `for( int i = 0 ; i < (int)m_dwNumVertices ; i++ )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L291) **init_declarator** `i = 0`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L291) **update_expression** `i++`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L292) **assignment_expression** `m_pParticle[i].vForce = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L292) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L297) **binary_expression** `i < (int)m_dwNumVertices`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L297) **cast_expression** `(int)m_dwNumVertices`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L297) **for_statement** `for( int i = 0 ; i < (int)m_dwNumVertices ; i++ )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L297) **init_declarator** `i = 0`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L297) **update_expression** `i++`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L299) **binary_expression** `m_pParticle[i].bLocked == FALSE`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L299) **if_statement** `if( m_pParticle[i].bLocked == FALSE )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L302) **assignment_expression** `m_pParticle[i].vForce.y = m_fGravity`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L306) **call_expression** `D3DXVec3Normalize( &vTemp, &m_vWindDirection )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L307) **assignment_expression** `m_pParticle[i].vForce += vTemp*m_fWindForce*sinf( D3DXToRadian( rand()%90 ) )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L307) **binary_expression** `rand()%90`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L307) **binary_expression** `vTemp*m_fWindForce`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L307) **binary_expression** `vTemp*m_fWindForce*sinf( D3DXToRadian( rand()%90 ) )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L307) **call_expression** `D3DXToRadian( rand()%90 )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L307) **call_expression** `rand()`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L307) **call_expression** `sinf( D3DXToRadian( rand()%90 ) )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L318) **binary_expression** `i < m_iNodeCount`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L318) **for_statement** `for( int i = 0 ; i < m_iNodeCount ; i++ )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L318) **init_declarator** `i = 0`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L318) **update_expression** `i++`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L321) **assignment_expression** `index1 = m_pNodeTable[i].Index1`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L322) **assignment_expression** `index2 = m_pNodeTable[i].Index2`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L324) **assignment_expression** `vPosition1 = m_pParticle[ index1 ].vPosition`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L325) **assignment_expression** `vPosition2 = m_pParticle[ index2 ].vPosition`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L327) **assignment_expression** `vVelocity1 = m_pParticle[ index1 ].vVelocity`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L328) **assignment_expression** `vVelocity2 = m_pParticle[ index2 ].vVelocity`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L330) **assignment_expression** `vForce = m_Spring.CalculateForce( vPosition1, vPosition2, vVelocity1, vVelocity2, m_pNodeTable[i].fLength )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L330) **call_expression** `m_Spring.CalculateForce( vPosition1, vPosition2, vVelocity1, vVelocity2, m_pNodeTable[i].fLength )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L332) **if_statement** `if( !m_pParticle[ index1 ].bLocked )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L332) **unary_expression** `!m_pParticle[ index1 ].bLocked`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L333) **assignment_expression** `m_pParticle[ index1 ].vForce += vForce`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L335) **if_statement** `if( !m_pParticle[ index2 ].bLocked )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L335) **unary_expression** `!m_pParticle[ index2 ].bLocked`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L336) **assignment_expression** `m_pParticle[ index2 ].vForce += -vForce`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L336) **unary_expression** `-vForce`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L349) **assignment_expression** `m_fSumTime += m_fTime`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L350) **binary_expression** `m_fSumTime <= 0.03f`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L350) **if_statement** `if ( m_fSumTime <= 0.03f )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L358) **return_statement** `return S_OK;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L361) **init_declarator** `fElpTime = 0.03f`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L362) **assignment_expression** `m_fSumTime = 0.f`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L365) **binary_expression** `i < (int)m_dwNumVertices`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L365) **cast_expression** `(int)m_dwNumVertices`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L365) **for_statement** `for( int i = 0 ; i < (int)m_dwNumVertices ; i++ )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L365) **init_declarator** `i = 0`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L365) **update_expression** `i++`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L367) **assignment_expression** `m_pParticle[i].vAccelerate = m_pParticle[i].vForce`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L368) **assignment_expression** `m_pParticle[i].vVelocity += m_pParticle[i].vAccelerate*fElpTime`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L368) **binary_expression** `m_pParticle[i].vAccelerate*fElpTime`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L369) **assignment_expression** `m_pParticle[i].vPosition += m_pParticle[i].vVelocity*fElpTime`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L369) **binary_expression** `m_pParticle[i].vVelocity*fElpTime`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L375) **binary_expression** `i < (int)m_dwNumVertices`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L375) **cast_expression** `(int)m_dwNumVertices`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L375) **for_statement** `for( int i = 0 ; i < (int)m_dwNumVertices ; i++ )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L375) **init_declarator** `i = 0`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L375) **update_expression** `i++`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L377) **assignment_expression** `m_pVertArray[i].vPos = m_pParticle[ i ].vPosition`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L380) **call_expression** `ComputeNormal( (int)m_dwNumVertices, m_pVertArray, (int)m_dwNumIndices, m_pIndexArray )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L380) **cast_expression** `(int)m_dwNumIndices`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L380) **cast_expression** `(int)m_dwNumVertices`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L383) **return_statement** `return S_OK;`


### DxEffectCloth::Render — [L386–523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L386-L523)

`HRESULT DxEffectCloth::Render ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L388) **if_statement** `if( !m_pVertArray )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L388) **return_statement** `return S_OK;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L388) **unary_expression** `!m_pVertArray`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L389) **if_statement** `if( !m_pIndexArray )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L389) **return_statement** `return S_OK;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L389) **unary_expression** `!m_pIndexArray`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L391) **call_expression** `PROFILE_BEGIN("<string>")`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L393) **init_declarator** `hr = S_OK`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L395) **if_statement** `if( !m_pddsTexture )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L395) **unary_expression** `!m_pddsTexture`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L397) **call_expression** `TextureManager::GetTexture( m_szTexture, m_pddsTexture )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L398) **if_statement** `if( m_pddsTexture )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L400) **call_expression** `TextureManager::GetTexType( m_szTexture )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L400) **init_declarator** `emType = TextureManager::GetTexType( m_szTexture )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L401) **assignment_expression** `m_bAlphaMap = TRUE`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L401) **binary_expression** `emType==TextureManager::EMTT_ALPHA_HARD`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L401) **if_statement** `if( emType==TextureManager::EMTT_ALPHA_HARD )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L402) **assignment_expression** `m_bAlphaMap = TRUE`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L402) **binary_expression** `emType== TextureManager::EMTT_ALPHA_SOFT`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L402) **if_statement** `if( emType== TextureManager::EMTT_ALPHA_SOFT )`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L403) **assignment_expression** `m_bAlphaMap = TRUE`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L403) **binary_expression** `emType== TextureManager::EMTT_ALPHA_SOFT01`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L403) **if_statement** `if( emType== TextureManager::EMTT_ALPHA_SOFT01 )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L404) **assignment_expression** `m_bAlphaMap = TRUE`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L404) **binary_expression** `emType== TextureManager::EMTT_ALPHA_SOFT02`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L404) **if_statement** `if( emType== TextureManager::EMTT_ALPHA_SOFT02 )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L405) **assignment_expression** `m_bAlphaMap = FALSE`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L409) **call_expression** `DxRenderStates::GetInstance()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L409) **call_expression** `DxRenderStates::GetInstance().SetOnAlphaMap ( pd3dDevice )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L409) **if_statement** `if ( m_bAlphaMap )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L411) **call_expression** `pd3dDevice->SetTexture( 0, m_pddsTexture )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L413) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, m_pmatLocal )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L416) **call_expression** `pd3dDevice->GetRenderState( D3DRS_CULLMODE, &dwCullMode )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L419) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_CULLMODE, D3DCULL_CCW )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L422) **init_declarator** `dwFlag = D3DLOCK_NOOVERWRITE`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L423) **binary_expression** `m_dwNumVertices*sizeof(VERTEX)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L423) **init_declarator** `dwVertexSizeFULL = m_dwNumVertices*sizeof(VERTEX)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L423) **sizeof_expression** `sizeof(VERTEX)`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L424) **binary_expression** `DxDynamicVB::m_sVB_PNT.nOffsetToLock + dwVertexSizeFULL`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L424) **binary_expression** `DxDynamicVB::m_sVB_PNT.nOffsetToLock + dwVertexSizeFULL > DxDynamicVB::m_sVB_PNT.nFullByte`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L424) **if_statement** `if( DxDynamicVB::m_sVB_PNT.nOffsetToLock + dwVertexSizeFULL > DxDynamicVB::m_sVB_PNT.nFullByte )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L426) **assignment_expression** `dwFlag = D3DLOCK_DISCARD`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L427) **assignment_expression** `DxDynamicVB::m_sVB_PNT.nVertexCount = 0`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L428) **assignment_expression** `DxDynamicVB::m_sVB_PNT.nOffsetToLock = 0`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L432) **assignment_expression** `hr = DxDynamicVB::m_sVB_PNT.pVB->Lock( DxDynamicVB::m_sVB_PNT.nOffsetToLock, dwVertexSizeFULL, (VOID**)&pVertices, dwFlag )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L432) **call_expression** `DxDynamicVB::m_sVB_PNT.pVB->Lock( DxDynamicVB::m_sVB_PNT.nOffsetToLock, dwVertexSizeFULL, (VOID**)&pVertices, dwFlag )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L432) **cast_expression** `(VOID**)&pVertices`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L433) **call_expression** `FAILED(hr)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L433) **if_statement** `if ( FAILED(hr) )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L435) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L436) **goto_statement** `goto _RETURN;`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L438) **call_expression** `memcpy( pVertices, m_pVertArray, dwVertexSizeFULL )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L439) **call_expression** `DxDynamicVB::m_sVB_PNT.pVB->Unlock ()`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L441) **call_expression** `pd3dDevice->SetFVF( VERTEX::FVF )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L442) **call_expression** `pd3dDevice->SetStreamSource( 0, DxDynamicVB::m_sVB_PNT.pVB, 0, sizeof(VERTEX) )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L442) **sizeof_expression** `sizeof(VERTEX)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L443) **call_expression** `pd3dDevice->SetIndices( m_pIB )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L446) **binary_expression** `m_dwNumIndices/3`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L446) **call_expression** `pd3dDevice->DrawIndexedPrimitive( D3DPT_TRIANGLELIST, DxDynamicVB::m_sVB_PNT.nVertexCount, 0, m_dwNumVertices, 0, m_dwNumIndices/3 )`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L449) **assignment_expression** `DxDynamicVB::m_sVB_PNT.nVertexCount += m_dwNumVertices`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L450) **assignment_expression** `DxDynamicVB::m_sVB_PNT.nOffsetToLock += dwVertexSizeFULL`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L453) **if_statement** `if ( m_bPlay )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L456) **binary_expression** `i<m_dwNumVertices`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L456) **for_statement** `for ( DWORD i=0; i<m_dwNumVertices; i++ )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L456) **init_declarator** `i=0`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L456) **update_expression** `i++`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L458) **assignment_expression** `m_pVertArray[i].vNor = -(m_pVertArray[i].vNor)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L458) **unary_expression** `-(m_pVertArray[i].vNor)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L461) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_CULLMODE, D3DCULL_CW )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L464) **init_declarator** `dwFlag = D3DLOCK_NOOVERWRITE`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L465) **binary_expression** `m_dwNumVertices*sizeof(VERTEX)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L465) **init_declarator** `dwVertexSizeFULL = m_dwNumVertices*sizeof(VERTEX)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L465) **sizeof_expression** `sizeof(VERTEX)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L466) **binary_expression** `DxDynamicVB::m_sVB_PNT.nOffsetToLock + dwVertexSizeFULL`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L466) **binary_expression** `DxDynamicVB::m_sVB_PNT.nOffsetToLock + dwVertexSizeFULL > DxDynamicVB::m_sVB_PNT.nFullByte`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L466) **if_statement** `if( DxDynamicVB::m_sVB_PNT.nOffsetToLock + dwVertexSizeFULL > DxDynamicVB::m_sVB_PNT.nFullByte )`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L468) **assignment_expression** `dwFlag = D3DLOCK_DISCARD`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L469) **assignment_expression** `DxDynamicVB::m_sVB_PNT.nVertexCount = 0`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L470) **assignment_expression** `DxDynamicVB::m_sVB_PNT.nOffsetToLock = 0`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L474) **assignment_expression** `hr = DxDynamicVB::m_sVB_PNT.pVB->Lock( DxDynamicVB::m_sVB_PNT.nOffsetToLock, dwVertexSizeFULL, (VOID**)&pVertices, dwFlag )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L474) **call_expression** `DxDynamicVB::m_sVB_PNT.pVB->Lock( DxDynamicVB::m_sVB_PNT.nOffsetToLock, dwVertexSizeFULL, (VOID**)&pVertices, dwFlag )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L474) **cast_expression** `(VOID**)&pVertices`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L475) **call_expression** `FAILED(hr)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L475) **if_statement** `if ( FAILED(hr) )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L477) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L478) **goto_statement** `goto _RETURN;`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L480) **call_expression** `memcpy( pVertices, m_pVertArray, dwVertexSizeFULL )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L481) **call_expression** `DxDynamicVB::m_sVB_PNT.pVB->Unlock ()`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L483) **call_expression** `pd3dDevice->SetFVF( VERTEX::FVF )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L484) **call_expression** `pd3dDevice->SetStreamSource( 0, DxDynamicVB::m_sVB_PNT.pVB, 0, sizeof(VERTEX) )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L484) **sizeof_expression** `sizeof(VERTEX)`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L485) **call_expression** `pd3dDevice->SetIndices( m_pIB )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L488) **binary_expression** `m_dwNumIndices/3`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L488) **call_expression** `pd3dDevice->DrawIndexedPrimitive( D3DPT_TRIANGLELIST, DxDynamicVB::m_sVB_PNT.nVertexCount, 0, m_dwNumVertices, 0, m_dwNumIndices/3 )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L491) **assignment_expression** `DxDynamicVB::m_sVB_PNT.nVertexCount += m_dwNumVertices`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L492) **assignment_expression** `DxDynamicVB::m_sVB_PNT.nOffsetToLock += dwVertexSizeFULL`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L494) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_CULLMODE, D3DCULL_CCW )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L497) **binary_expression** `i<m_dwNumVertices`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L497) **for_statement** `for ( DWORD i=0; i<m_dwNumVertices; i++ )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L497) **init_declarator** `i=0`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L497) **update_expression** `i++`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L499) **assignment_expression** `m_pVertArray[i].vNor = -(m_pVertArray[i].vNor)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L499) **unary_expression** `-(m_pVertArray[i].vNor)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L503) **call_expression** `pd3dDevice->SetRenderState( D3DRS_CULLMODE, dwCullMode )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L505) **call_expression** `DxRenderStates::GetInstance()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L505) **call_expression** `DxRenderStates::GetInstance().ReSetOnAlphaMap ( pd3dDevice )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L505) **if_statement** `if ( m_bAlphaMap )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L508) **if_statement** `if ( !m_bPlay )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L508) **unary_expression** `!m_bPlay`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L510) **binary_expression** `i<m_dwNumLockIndex`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L510) **for_statement** `for ( DWORD i=0; i<m_dwNumLockIndex; i++ )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L510) **init_declarator** `i=0`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L510) **update_expression** `i++`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L512) **init_declarator** `k = m_pLockIndex[i]`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L514) **call_expression** `EDITMESHS::RENDERSPHERE ( pd3dDevice, m_pVertArray[k].vPos, 1.0f )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L520) **call_expression** `PROFILE_END("<string>")`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L522) **return_statement** `return S_OK;`


### DxEffectCloth::DeleteClothData — [L525–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L525-L544)

`void DxEffectCloth::DeleteClothData( int a )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L527) **binary_expression** `a == 0`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L527) **if_statement** `if ( a == 0 )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L529) **call_expression** `SAFE_DELETE_ARRAY( m_pVertArray )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L530) **call_expression** `SAFE_DELETE_ARRAY( m_pIndexArray )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L531) **call_expression** `SAFE_DELETE_ARRAY( m_pBaseVertArray )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L532) **call_expression** `SAFE_DELETE_ARRAY( m_pBaseIndexArray )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L534) **call_expression** `SAFE_RELEASE( m_pIB )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L537) **binary_expression** `a == 1`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L537) **if_statement** `if ( a == 1 )`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L539) **call_expression** `SAFE_DELETE_ARRAY( m_pVertArray )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L540) **call_expression** `SAFE_DELETE_ARRAY( m_pIndexArray )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L542) **call_expression** `SAFE_RELEASE( m_pIB )`


### DxEffectCloth::XFileLoad — [L546–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L546-L601)

`void DxEffectCloth::XFileLoad( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMESH pLocalMesh )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L549) **call_expression** `DeleteClothData( 0 )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L551) **init_declarator** `pVB = NULL`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L552) **init_declarator** `pIB = NULL`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L556) **assignment_expression** `m_dwNumVertices = pLocalMesh->GetNumVertices()`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L556) **call_expression** `pLocalMesh->GetNumVertices()`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L557) **assignment_expression** `m_dwNumIndices = pLocalMesh->GetNumFaces()*3`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L557) **binary_expression** `pLocalMesh->GetNumFaces()*3`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L557) **call_expression** `pLocalMesh->GetNumFaces()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L559) **call_expression** `SAFE_DELETE_ARRAY( m_pBaseVertArray )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L560) **call_expression** `SAFE_DELETE_ARRAY( m_pBaseIndexArray )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L561) **assignment_expression** `m_pBaseVertArray = new VERTEX[m_dwNumVertices]`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L561) **new_expression** `new VERTEX[m_dwNumVertices]`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L562) **assignment_expression** `m_pBaseIndexArray = new WORD[m_dwNumIndices]`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L562) **new_expression** `new WORD[m_dwNumIndices]`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L565) **call_expression** `pLocalMesh->GetVertexBuffer( &pVB )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L566) **call_expression** `pLocalMesh->GetIndexBuffer( &pIB )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L568) **assignment_expression** `hr = pVB->Lock( 0, 0, (VOID**)&pVerticesSrc, NULL )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L568) **call_expression** `pVB->Lock( 0, 0, (VOID**)&pVerticesSrc, NULL )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L568) **cast_expression** `(VOID**)&pVerticesSrc`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L569) **call_expression** `FAILED(hr)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L569) **if_statement** `if( FAILED(hr) )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L571) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L572) **return_statement** `return;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L575) **binary_expression** `sizeof(VERTEX)*m_dwNumVertices`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L575) **call_expression** `memcpy( m_pBaseVertArray, pVerticesSrc, sizeof(VERTEX)*m_dwNumVertices )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L575) **sizeof_expression** `sizeof(VERTEX)`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L577) **binary_expression** `i < m_dwNumVertices`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L577) **for_statement** `for( DWORD i = 0 ; i < m_dwNumVertices ; i++ )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L577) **init_declarator** `i = 0`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L577) **update_expression** `i++`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L579) **call_expression** `D3DXVec3TransformCoord ( &m_pBaseVertArray[i].vPos, &pVerticesSrc[i].vPos, &m_matWorld )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L582) **call_expression** `pVB->Unlock()`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L584) **assignment_expression** `hr = pIB->Lock( 0, 0, (VOID**)&pwIndexSrc, NULL )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L584) **call_expression** `pIB->Lock( 0, 0, (VOID**)&pwIndexSrc, NULL )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L584) **cast_expression** `(VOID**)&pwIndexSrc`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L585) **call_expression** `FAILED(hr)`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L585) **if_statement** `if( FAILED(hr) )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L587) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L588) **return_statement** `return;`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L591) **binary_expression** `m_dwNumIndices*sizeof(WORD)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L591) **call_expression** `memcpy ( m_pBaseIndexArray, pwIndexSrc, m_dwNumIndices*sizeof(WORD) )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L591) **sizeof_expression** `sizeof(WORD)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L592) **call_expression** `pIB->Unlock()`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L594) **call_expression** `SAFE_RELEASE(pVB)`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L595) **call_expression** `SAFE_RELEASE(pIB)`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L597) **call_expression** `CreateVertex( pd3dDevice, m_dwNumVertices, m_pBaseVertArray, m_dwNumIndices, m_pBaseIndexArray )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L598) **call_expression** `CreateNodeTable( m_pBaseVertArray, m_dwNumIndices, m_pBaseIndexArray )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L600) **call_expression** `m_Spring.Init( m_fCoEfficient, DAMPING )`


### DxEffectCloth::BaseBuffToDynamicBuff — [L603–619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L603-L619)

`void DxEffectCloth::BaseBuffToDynamicBuff ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L605) **call_expression** `DeleteClothData( 1 )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L607) **call_expression** `CreateVertex( pd3dDevice, m_dwNumVertices, m_pBaseVertArray, m_dwNumIndices, m_pBaseIndexArray )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L608) **call_expression** `CreateNodeTable( m_pBaseVertArray, m_dwNumIndices, m_pBaseIndexArray )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L610) **call_expression** `m_Spring.Init( m_fCoEfficient, DAMPING )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L614) **binary_expression** `i<m_dwNumLockIndex`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L614) **for_statement** `for ( DWORD i=0; i<m_dwNumLockIndex; i++ )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L614) **init_declarator** `i=0`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L614) **update_expression** `i++`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L616) **init_declarator** `k = m_pLockIndex[i]`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L617) **assignment_expression** `m_pParticle[ k ].bLocked = TRUE`


### DxEffectCloth::CreateNodeTable — [L623–688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L623-L688)

`void DxEffectCloth::CreateNodeTable( VERTEX *pVertices, DWORD dwNumIndices, WORD *pIndices )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L625) **init_declarator** `*Temp_Node = new NODE[ dwNumIndices ]`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L625) **new_expression** `new NODE[ dwNumIndices ]`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L628) **init_declarator** `k = 0`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L629) **assignment_expression** `i+=3`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L629) **binary_expression** `i < (int)dwNumIndices`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L629) **cast_expression** `(int)dwNumIndices`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L629) **for_statement** `for( int i = 0 ; i < (int)dwNumIndices ; i+=3 )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L629) **init_declarator** `i = 0`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L631) **binary_expression** `j < 3`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L631) **for_statement** `for( int j = 0 ; j < 3 ; j++, k++ )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L631) **init_declarator** `j = 0`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L631) **update_expression** `j++`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L631) **update_expression** `k++`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L633) **assignment_expression** `Temp_Node[k].Index1 = pIndices[i+j]`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L633) **binary_expression** `i+j`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L634) **assignment_expression** `Temp_Node[k].Index2 = pIndices[i + (j+1)%3]`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L634) **binary_expression** `(j+1)%3`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L634) **binary_expression** `i + (j+1)%3`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L634) **binary_expression** `j+1`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L639) **init_declarator** `*pDuplicate_Table = new BOOL[ dwNumIndices ]`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L639) **new_expression** `new BOOL[ dwNumIndices ]`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L640) **binary_expression** `i < (int)dwNumIndices`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L640) **cast_expression** `(int)dwNumIndices`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L640) **for_statement** `for( int i = 0 ; i < (int)dwNumIndices ; i++ )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L640) **init_declarator** `i = 0`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L640) **update_expression** `i++`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L641) **assignment_expression** `pDuplicate_Table[i] = FALSE`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L644) **init_declarator** `count = 0`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L645) **binary_expression** `m < (int)dwNumIndices`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L645) **cast_expression** `(int)dwNumIndices`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L645) **for_statement** `for( int m = 0 ; m < (int)dwNumIndices ; m++ )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L645) **init_declarator** `m = 0`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L645) **update_expression** `m++`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L647) **binary_expression** `m + 1`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L647) **binary_expression** `n < (int)dwNumIndices`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L647) **cast_expression** `(int)dwNumIndices`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L647) **for_statement** `for( int n = m + 1 ; n < (int)dwNumIndices ; n++ )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L647) **init_declarator** `n = m + 1`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L647) **update_expression** `n++`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L649) **binary_expression** `(Temp_Node[m].Index1 == Temp_Node[n].Index1) && (Temp_Node[m].Index2 == Temp_Node[n].Index2 )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L649) **binary_expression** `Temp_Node[m].Index1 == Temp_Node[n].Index1`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L649) **binary_expression** `Temp_Node[m].Index2 == Temp_Node[n].Index2`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L649) **if_statement** `if( ((Temp_Node[m].Index1 == Temp_Node[n].Index1) && (Temp_Node[m].Index2 == Temp_Node[n].Index2 )) //괄호에 주의 하자.!!! \|\| ((Temp_Node[m].Index1 == Temp_Node[n].Index2) && (Temp_Node[m].Index2 == Temp_Node[n].Index1 )) )`
- [L649–650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L649-L650) **binary_expression** `((Temp_Node[m].Index1 == Temp_Node[n].Index1) && (Temp_Node[m].Index2 == Temp_Node[n].Index2 )) //괄호에 주의 하자.!!! \|\| ((Temp_Node[m].Index1 == Temp_Node[n].Index2) && (Temp_Node[m].Index2 == Temp_Node[n].Index1 ))`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L650) **binary_expression** `(Temp_Node[m].Index1 == Temp_Node[n].Index2) && (Temp_Node[m].Index2 == Temp_Node[n].Index1 )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L650) **binary_expression** `Temp_Node[m].Index1 == Temp_Node[n].Index2`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L650) **binary_expression** `Temp_Node[m].Index2 == Temp_Node[n].Index1`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L652) **assignment_expression** `pDuplicate_Table[n] = TRUE`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L653) **update_expression** `count++`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L659) **call_expression** `SAFE_DELETE_ARRAY ( m_pNodeTable )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L660) **assignment_expression** `m_pNodeTable = new NODE[ dwNumIndices - count ]`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L660) **binary_expression** `dwNumIndices - count`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L660) **new_expression** `new NODE[ dwNumIndices - count ]`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L661) **assignment_expression** `m_iNodeCount = dwNumIndices - count`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L661) **binary_expression** `dwNumIndices - count`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L663) **init_declarator** `index = 0`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L664) **binary_expression** `c < (int)dwNumIndices`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L664) **cast_expression** `(int)dwNumIndices`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L664) **for_statement** `for( int c = 0 ; c < (int)dwNumIndices ; c++ )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L664) **init_declarator** `c = 0`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L664) **update_expression** `c++`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L666) **if_statement** `if( !pDuplicate_Table[c] )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L666) **unary_expression** `!pDuplicate_Table[c]`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L668) **assignment_expression** `m_pNodeTable[index ] = Temp_Node[c]`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L669) **update_expression** `index++`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L673) **call_expression** `SAFE_DELETE_ARRAY ( Temp_Node )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L674) **call_expression** `SAFE_DELETE_ARRAY ( pDuplicate_Table )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L681) **binary_expression** `i < m_iNodeCount`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L681) **for_statement** `for( int i = 0 ; i < m_iNodeCount ; i++ )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L681) **init_declarator** `i = 0`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L681) **update_expression** `i++`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L683) **assignment_expression** `index1 = m_pNodeTable[i].Index1`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L684) **assignment_expression** `index2 = m_pNodeTable[i].Index2`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L685) **assignment_expression** `vLength = pVertices[index2].vPos - pVertices[index1].vPos`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L685) **binary_expression** `pVertices[index2].vPos - pVertices[index1].vPos`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L686) **assignment_expression** `m_pNodeTable[i].fLength = D3DXVec3Length( &vLength )`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L686) **call_expression** `D3DXVec3Length( &vLength )`


### DxEffectCloth::SetParticle — [L690–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L690-L698)

`void DxEffectCloth::SetParticle(int index, D3DXVECTOR3 &vPosition )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L693) **assignment_expression** `m_pParticle[ index ].vPosition = vPosition`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L694) **assignment_expression** `m_pParticle[ index ].vVelocity = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L694) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L695) **assignment_expression** `m_pParticle[ index ].vAccelerate = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L695) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L696) **assignment_expression** `m_pParticle[ index ].vForce = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L696) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L697) **assignment_expression** `m_pParticle[ index ].bLocked = FALSE`


### DxEffectCloth::CreateVertex — [L703–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L703-L749)

`BOOL DxEffectCloth::CreateVertex( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwNumVertices, VERTEX* pVertices, DWORD dwNumIndices, WORD* pIndices )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L706) **call_expression** `SAFE_DELETE_ARRAY( m_pParticle )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L707) **assignment_expression** `m_pParticle = new PARTICLE[ dwNumVertices ]`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L707) **new_expression** `new PARTICLE[ dwNumVertices ]`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L710) **call_expression** `SAFE_DELETE_ARRAY( m_pVertArray )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L711) **assignment_expression** `m_pVertArray = new VERTEX[dwNumVertices]`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L711) **new_expression** `new VERTEX[dwNumVertices]`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L712) **binary_expression** `sizeof(VERTEX)*dwNumVertices`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L712) **call_expression** `memcpy( m_pVertArray, pVertices, sizeof(VERTEX)*dwNumVertices )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L712) **sizeof_expression** `sizeof(VERTEX)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L715) **binary_expression** `i < (int)dwNumVertices`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L715) **cast_expression** `(int)dwNumVertices`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L715) **for_statement** `for( int i = 0 ; i < (int)dwNumVertices ; i++ )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L715) **init_declarator** `i = 0`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L715) **update_expression** `i++`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L717) **call_expression** `SetParticle( i, m_pVertArray[i].vPos )`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L722) **call_expression** `SAFE_DELETE_ARRAY( m_pIndexArray )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L723) **assignment_expression** `m_pIndexArray = new WORD[dwNumIndices]`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L723) **new_expression** `new WORD[dwNumIndices]`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L724) **binary_expression** `sizeof(WORD)*dwNumIndices`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L724) **call_expression** `memcpy( m_pIndexArray, pIndices, sizeof(WORD)*dwNumIndices )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L724) **sizeof_expression** `sizeof(WORD)`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L728) **call_expression** `SAFE_RELEASE ( m_pIB )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L729) **binary_expression** `dwNumIndices*sizeof(WORD)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L729) **if_statement** `if( FAILED( pd3dDevice->CreateIndexBuffer ( dwNumIndices*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL ) ) )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L729) **sizeof_expression** `sizeof(WORD)`
- [L729–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L729-L730) **call_expression** `FAILED( pd3dDevice->CreateIndexBuffer ( dwNumIndices*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL ) )`
- [L729–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L729-L730) **call_expression** `pd3dDevice->CreateIndexBuffer ( dwNumIndices*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L732) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L733) **return_statement** `return FALSE;`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L737) **call_expression** `FAILED( m_pIB->Lock( 0, 0, (VOID**)&pTempIndices, 0 ) )`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L737) **call_expression** `m_pIB->Lock( 0, 0, (VOID**)&pTempIndices, 0 )`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L737) **cast_expression** `(VOID**)&pTempIndices`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L737) **if_statement** `if( FAILED( m_pIB->Lock( 0, 0, (VOID**)&pTempIndices, 0 ) ) )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L739) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L740) **return_statement** `return FALSE;`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L743) **binary_expression** `sizeof(WORD)*dwNumIndices`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L743) **call_expression** `memcpy( pTempIndices, pIndices, sizeof(WORD)*dwNumIndices )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L743) **sizeof_expression** `sizeof(WORD)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L745) **call_expression** `m_pIB->Unlock()`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L748) **return_statement** `return TRUE;`


### DxEffectCloth::ComputeNormal — [L753–780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L753-L780)

`void DxEffectCloth::ComputeNormal(int nVertices, VERTEX *pVertices, int nIndices, WORD *pIndices )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L761) **assignment_expression** `i = 0`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L761) **binary_expression** `i < nVertices`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L761) **for_statement** `for( i = 0 ; i < nVertices ; i++ )`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L761) **update_expression** `i++`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L762) **assignment_expression** `pVertices[i].vNor = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L762) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L765) **assignment_expression** `i = 0`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L765) **assignment_expression** `i+= 3`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L765) **binary_expression** `i < nIndices`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L765) **for_statement** `for( i = 0 ; i < nIndices ; i+= 3 )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L767) **binary_expression** `j < 3`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L767) **for_statement** `for( int j = 0; j < 3 ; j++ )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L767) **init_declarator** `j = 0`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L767) **update_expression** `j++`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L769) **assignment_expression** `v1 = pVertices[ pIndices[ (i+1+j)%3 + i ] ].vPos - pVertices[ pIndices[i+j] ].vPos`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L769) **binary_expression** `(i+1+j)%3`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L769) **binary_expression** `(i+1+j)%3 + i`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L769) **binary_expression** `i+1`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L769) **binary_expression** `i+1+j`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L769) **binary_expression** `i+j`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L769) **binary_expression** `pVertices[ pIndices[ (i+1+j)%3 + i ] ].vPos - pVertices[ pIndices[i+j] ].vPos`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L770) **assignment_expression** `v2 = pVertices[ pIndices[ (i+2+j)%3 + i ] ].vPos - pVertices[ pIndices[i+j] ].vPos`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L770) **binary_expression** `(i+2+j)%3`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L770) **binary_expression** `(i+2+j)%3 + i`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L770) **binary_expression** `i+2`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L770) **binary_expression** `i+2+j`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L770) **binary_expression** `i+j`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L770) **binary_expression** `pVertices[ pIndices[ (i+2+j)%3 + i ] ].vPos - pVertices[ pIndices[i+j] ].vPos`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L771) **call_expression** `D3DXVec3Cross( &vNormal, &v1, &v2 )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L773) **assignment_expression** `pVertices[ pIndices[i+j] ].vNor += vNormal`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L773) **binary_expression** `i+j`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L778) **assignment_expression** `i = 0`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L778) **binary_expression** `i < nVertices`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L778) **for_statement** `for( i = 0 ; i < nVertices ; i++ )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L778) **update_expression** `i++`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L779) **call_expression** `D3DXVec3Normalize( &pVertices[ i ].vNor, &pVertices[ i ].vNor )`


### DxEffectCloth::Random — [L783–787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L783-L787)

`inline float DxEffectCloth::Random( int nMin, int nMax )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L785) **call_expression** `srand( nMax )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L786) **binary_expression** `((rand()%nMax)+nMin)%nMax`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L786) **binary_expression** `(rand()%nMax)+nMin`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L786) **binary_expression** `rand()%nMax`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L786) **call_expression** `rand()`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L786) **cast_expression** `(float)(((rand()%nMax)+nMin)%nMax)`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L786) **return_statement** `return (float)(((rand()%nMax)+nMin)%nMax);`


### DxEffectCloth::SetParticleLock — [L789–851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L789-L851)

`void DxEffectCloth::SetParticleLock( int index , BOOL bLook )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L791) **binary_expression** `m_pParticle == NULL`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L791) **if_statement** `if ( (m_pParticle == NULL) )`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L791) **return_statement** `return;`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L792) **binary_expression** `WORD(index) >= m_dwNumVertices`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L792) **call_expression** `WORD(index)`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L792) **if_statement** `if ( WORD(index) >= m_dwNumVertices )`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L792) **return_statement** `return;`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L794) **if_statement** `if ( bLook )`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L796) **binary_expression** `i<m_dwNumLockIndex`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L796) **for_statement** `for ( DWORD i=0; i<m_dwNumLockIndex; i++ )`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L796) **init_declarator** `i=0`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L796) **update_expression** `i++`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L797) **binary_expression** `m_pLockIndex[i] == index`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L797) **if_statement** `if ( m_pLockIndex[i] == index )`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L797) **return_statement** `return;`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L799) **binary_expression** `m_dwNumLockIndex+1`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L799) **init_declarator** `* pNewLockIndex = new WORD[m_dwNumLockIndex+1]`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L799) **new_expression** `new WORD[m_dwNumLockIndex+1]`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L801) **binary_expression** `m_dwNumLockIndex>0`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L801) **binary_expression** `m_pLockIndex && m_dwNumLockIndex>0`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L801) **if_statement** `if ( m_pLockIndex && m_dwNumLockIndex>0 )`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L802) **binary_expression** `sizeof(WORD)*m_dwNumLockIndex`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L802) **call_expression** `memcpy ( pNewLockIndex, m_pLockIndex, sizeof(WORD)*m_dwNumLockIndex )`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L802) **sizeof_expression** `sizeof(WORD)`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L804) **assignment_expression** `pNewLockIndex[m_dwNumLockIndex] = index`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L806) **call_expression** `SAFE_DELETE_ARRAY ( m_pLockIndex )`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L808) **update_expression** `m_dwNumLockIndex++`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L810) **assignment_expression** `m_pLockIndex = new WORD[m_dwNumLockIndex]`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L810) **new_expression** `new WORD[m_dwNumLockIndex]`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L811) **binary_expression** `sizeof(WORD)*m_dwNumLockIndex`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L811) **call_expression** `memcpy ( m_pLockIndex, pNewLockIndex, sizeof(WORD)*m_dwNumLockIndex )`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L811) **sizeof_expression** `sizeof(WORD)`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L813) **call_expression** `SAFE_DELETE_ARRAY ( pNewLockIndex )`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L817) **init_declarator** `bLockIndex = FALSE`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L818) **binary_expression** `i<m_dwNumLockIndex`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L818) **for_statement** `for ( DWORD i=0; i<m_dwNumLockIndex; i++ )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L818) **init_declarator** `i=0`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L818) **update_expression** `i++`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L819) **assignment_expression** `bLockIndex = TRUE`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L819) **binary_expression** `m_pLockIndex[i] == index`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L819) **if_statement** `if ( m_pLockIndex[i] == index )`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L821) **if_statement** `if ( !bLockIndex )`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L821) **return_statement** `return;`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L821) **unary_expression** `!bLockIndex`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L823) **binary_expression** `m_dwNumLockIndex > 1`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L823) **if_statement** `if ( m_dwNumLockIndex > 1 )`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L825) **binary_expression** `m_dwNumLockIndex-1`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L825) **init_declarator** `* pNewLockIndex = new WORD[m_dwNumLockIndex-1]`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L825) **new_expression** `new WORD[m_dwNumLockIndex-1]`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L827) **init_declarator** `j=0`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L828) **binary_expression** `i<m_dwNumLockIndex`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L828) **for_statement** `for ( DWORD i=0; i<m_dwNumLockIndex; i++ )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L828) **init_declarator** `i=0`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L828) **update_expression** `i++`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L830) **binary_expression** `m_pLockIndex[i] != index`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L830) **if_statement** `if ( m_pLockIndex[i] != index )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L831) **assignment_expression** `pNewLockIndex[j++] = m_pLockIndex[i]`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L831) **update_expression** `j++`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L834) **call_expression** `SAFE_DELETE_ARRAY ( m_pLockIndex )`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L836) **update_expression** `m_dwNumLockIndex--`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L838) **assignment_expression** `m_pLockIndex = new WORD[m_dwNumLockIndex]`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L838) **new_expression** `new WORD[m_dwNumLockIndex]`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L839) **binary_expression** `sizeof(WORD)*m_dwNumLockIndex`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L839) **call_expression** `memcpy ( m_pLockIndex, pNewLockIndex, sizeof(WORD)*m_dwNumLockIndex )`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L839) **sizeof_expression** `sizeof(WORD)`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L841) **call_expression** `SAFE_DELETE_ARRAY ( pNewLockIndex )`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L845) **assignment_expression** `m_dwNumLockIndex = 0`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L846) **call_expression** `SAFE_DELETE_ARRAY ( m_pLockIndex )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L850) **assignment_expression** `m_pParticle[ index ].bLocked = bLook`


### DxEffectCloth::SetIndexLock — [L853–862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L853-L862)

`void DxEffectCloth::SetIndexLock()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L855) **call_expression** `SAFE_DELETE_ARRAY ( m_pTempLockIndex )`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L857) **if_statement** `if ( m_dwNumLockIndex )`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L859) **assignment_expression** `m_pTempLockIndex = new WORD[m_dwNumLockIndex]`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L859) **new_expression** `new WORD[m_dwNumLockIndex]`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L860) **binary_expression** `sizeof(WORD)*m_dwNumLockIndex`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L860) **call_expression** `memcpy ( m_pTempLockIndex, m_pLockIndex, sizeof(WORD)*m_dwNumLockIndex )`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L860) **sizeof_expression** `sizeof(WORD)`


### DxEffectCloth::GetIndexLock — [L864–874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L864-L874)

`void DxEffectCloth::GetIndexLock()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L866) **call_expression** `SAFE_DELETE_ARRAY ( m_pLockIndex )`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L868) **if_statement** `if ( m_dwNumLockIndex )`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L870) **assignment_expression** `m_pLockIndex = new WORD[m_dwNumLockIndex]`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L870) **new_expression** `new WORD[m_dwNumLockIndex]`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L871) **binary_expression** `sizeof(WORD)*m_dwNumLockIndex`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L871) **call_expression** `memcpy ( m_pLockIndex, m_pTempLockIndex, sizeof(WORD)*m_dwNumLockIndex )`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L871) **sizeof_expression** `sizeof(WORD)`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L873) **call_expression** `SAFE_DELETE_ARRAY ( m_pTempLockIndex )`


### DxEffectCloth::GetStrList — [L876–884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L876-L884)

`char* DxEffectCloth::GetStrList( DWORD i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L880) **init_declarator** `k = m_pLockIndex[i]`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L881) **call_expression** `StringCchPrintf( szStrEdit, 256, "<string>", k, m_pVertArray[k].vPos.x, m_pVertArray[k].vPos.y, m_pVertArray[k].vPos.z )`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L883) **return_statement** `return szStrEdit;`


### DxEffectCloth::GetdwVertex — [L886–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L886-L891)

`DWORD DxEffectCloth::GetdwVertex( DWORD i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L888) **init_declarator** `k = m_pLockIndex[i]`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L890) **return_statement** `return k;`


### DxEffectCloth::GetAABBSize — [L893–965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L893-L965)

`void DxEffectCloth::GetAABBSize ( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L899) **call_expression** `D3DXMatrixIdentity ( &matIdentity )`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L903) **cast_expression** `(PBYTE)m_pBaseVertArray`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L903) **init_declarator** `pbPoints = (PBYTE)m_pBaseVertArray`
- [L904–905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L904-L905) **call_expression** `COLLISION::CalculateBoundingBox( &matIdentity, vBoxMax, vBoxMin, pbPoints, m_dwNumVertices, VERTEX::FVF )`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L910) **assignment_expression** `vMin = vBoxMin`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L911) **assignment_expression** `vMax = vBoxMax`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L913) **binary_expression** `vBoxMax.x == vBoxMin.x`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L913) **if_statement** `if( vBoxMax.x == vBoxMin.x )`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L915) **assignment_expression** `fSize = vBoxMax.y - vBoxMin.y`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L915) **binary_expression** `vBoxMax.y - vBoxMin.y`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L918) **binary_expression** `D3DXVec3Dot( &vBoxMin, &m_vWindDirection ) < 0`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L918) **call_expression** `D3DXVec3Dot( &vBoxMin, &m_vWindDirection )`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L918) **if_statement** `if( D3DXVec3Dot( &vBoxMin, &m_vWindDirection ) < 0 )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L920) **assignment_expression** `vMin.y -= m_fWindForce*0.3f`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L920) **binary_expression** `m_fWindForce*0.3f`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L921) **assignment_expression** `vMax.y += m_fWindForce*0.3f`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L921) **binary_expression** `m_fWindForce*0.3f`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L923) **assignment_expression** `vMin.z -= m_fWindForce*0.3f`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp#L923) **binary_expression** `m_fWindForce*0.3f`
