# RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp — part 1

[Back to file index](DxReplaceContainer.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L2) `./DxReplaceContainer.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxReplaceContainer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L3) `../DxCommon/DxEnvironment.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxEnvironment.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L5) `../DxCommon/DxViewPort.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L6) `../DxCommon/EditMeshs.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/EditMeshs.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/EditMeshs.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L7) `../DxOctree/DxLandMan.h` — relative-exact: [RanSource/Lib_Engine/DxOctree/DxLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandMan.h)


## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L10-L11) **preproc_def** `#define new DEBUG_NEW`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L15) **declaration** `DWORD DXPIECEOBJ::m_dwVERSION = 0x00000100;`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L875) **declaration** `DXPIECEOBJ* DxReplaceContainer::m_pPickAlpha = NULL;`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L876) **declaration** `DxPieceQuickSort2 DxReplaceContainer::m_sQuickSort;`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1043) **declaration** `float DxReplaceContainer::m_fTime = 0.0f;`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1044) **declaration** `float DxReplaceContainer::m_fElapsedTime = 0.0f;`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1045) **declaration** `BOOL DxReplaceContainer::m_bRendAABBB = FALSE;`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1046) **declaration** `DWORD DxReplaceContainer::m_dwRendPiece = 0;`


## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L9) `#ifdef _DEBUG`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L10) `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L11) `#endif`


## Function list
- [L17–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L17-L21) `DxReplaceContainer& DxReplaceContainer::GetInstance()` → [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L23–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L23-L139) `void DxReplaceContainer::MakeAABBTree ( LPDXPIECEOBJ *ppArray, DWORD dwArraySize, LPDXPIECEOBJNODE &pTreeNode, const D3DXVECTOR3 vMax, const D3DXVECTOR3 vMin )` → [`MakeAABBTree`](../../../symbols/52.md#sym-52ccaae0f72313ace2d2ddd77860f19fa4a2d91d)
- [L141–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L141-L203) `void DxReplaceContainer::MakeAABBTree ( LPDXPIECEOBJNODE &pTreeHead, LPDXPIECEOBJ pListHead )` → [`MakeAABBTree`](../../../symbols/52.md#sym-52ccaae0f72313ace2d2ddd77860f19fa4a2d91d)
- [L206–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L206-L209) `DXREPLACEPIECE::~DXREPLACEPIECE ()` → [`~DXREPLACEPIECE`](../../../symbols/f8.md#sym-f86c2c3b1eb004bcf5e947f6b268c97ed7048eb8)
- [L211–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L211-L299) `HRESULT DXREPLACEPIECE::Load ( const char* szFile, LPDIRECT3DDEVICEQ pd3dDevice )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L301–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L301-L312) `HRESULT DXREPLACEPIECE::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L314–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L314-L337) `HRESULT DXREPLACEPIECE::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L339–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L339-L369) `HRESULT DXREPLACEPIECE::InvalidateDeviceObjects ()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L371–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L371-L395) `HRESULT DXREPLACEPIECE::DeleteDeviceObjects ()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L397–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L397-L400) `HRESULT DXREPLACEPIECE::SetCurTime ( float fCurTime )` → [`SetCurTime`](../../../symbols/5c.md#sym-5c3ee14f5cbd3528ab22011ee8c90c09ef3aabc9)
- [L402–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L402-L415) `HRESULT DXREPLACEPIECE::FrameMove ( float fTime, float fETime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L417–466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L417-L466) `void DXREPLACEPIECE::DrawFrame( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, float fAlpha )` → [`DrawFrame`](../../../symbols/b7.md#sym-b7dcac3dd5ca8b05f1213066215be28476d7a4e0)
- [L468–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L468-L490) `void DXREPLACEPIECE::DrawAlpha ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, float fAlpha )` → [`DrawAlpha`](../../../symbols/d3.md#sym-d37967202683ebabf824396e08f5a5ac171f3bb2)
- [L492–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L492-L503) `HRESULT DXREPLACEPIECE::UpdateFrames ( DxFrame *pframeCur, D3DXMATRIX &matCur )` → [`UpdateFrames`](../../../symbols/73.md#sym-73b3907b822fa522aff1ea06219cab7c5c8c97fc)
- [L505–510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L505-L510) `HRESULT DXREPLACEPIECE::RenderAlpha ( LPDIRECT3DDEVICEQ pd3dDevice, BOOL bShadow, float fAlpha )` → [`RenderAlpha`](../../../symbols/0a.md#sym-0a168ae51f3278dab9d6e83ce3eb564502658349)
- [L512–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L512-L552) `HRESULT DXREPLACEPIECE::Render ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX* pMatWorld, CLIPVOLUME* pCV, float fAlpha )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L554–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L554-L603) `void DXREPLACEPIECE::Render_ALPHA ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX* pMatWorld, CLIPVOLUME* pCV, float fAlpha )` → [`Render_ALPHA`](../../../symbols/54.md#sym-54925aebf8435b09ca006d94a67f0ea8adb78ca0)
- [L605–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L605-L610) `void DXREPLACEPIECE::AddLandEff ( PLANDEFF pLandEff )` → [`AddLandEff`](../../../symbols/16.md#sym-16e0a9158272a6a0190083b567c373d75fdec34f)
- [L612–660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L612-L660) `void DXPIECEOBJ::CheckPickAlpha( const D3DXVECTOR3& vMax, const D3DXVECTOR3& vMin, float fLength, float fElapsedTime )` → [`CheckPickAlpha`](../../../symbols/dc.md#sym-dc070cc19301986dfdc97f6e4a3fd870ccb0a126)
- [L662–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L662-L665) `void DXPIECEOBJ::CheckPointLight()` → [`CheckPointLight`](../../../symbols/a8.md#sym-a81a6981a1ec31d86717f52d4317971b62e68adb)
- [L667–689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L667-L689) `void DXPIECEOBJ::RenderPointLight( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RenderPointLight`](../../../symbols/16.md#sym-16107320f40c24f73422712d182ec89c641aa837)
- [L694–699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L694-L699) `DxPieceQuickSort2::DxPieceQuickSort2() : m_pArrayPiece(NULL), m_dwArraySize(0), m_dwPieceCount(0)` → [`DxPieceQuickSort2`](../../../symbols/f2.md#sym-f28fe76d51ba1d6488391824019812536922d04e)
- [L701–706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L701-L706) `DxPieceQuickSort2::~DxPieceQuickSort2()` → [`~DxPieceQuickSort2`](../../../symbols/8c.md#sym-8cae758882d78839e0b7e4e56bdd97d65d6a3f84)
- [L708–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L708-L749) `void DxPieceQuickSort2::RenderPickAlpha( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RenderPickAlpha`](../../../symbols/45.md#sym-45a2523644b065a38d69c48a6fe1df87b172166b)
- [L751–760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L751-L760) `void DxPieceQuickSort2::SetArrayMaxSize( DWORD dwCount )` → [`SetArrayMaxSize`](../../../symbols/46.md#sym-469d36a8b04fb3c2abfd8894bd86ea7ce9470284)
- [L762–765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L762-L765) `void DxPieceQuickSort2::Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L767–788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L767-L788) `void DxPieceQuickSort2::InsertData( DXPIECEOBJ* pPiece, const D3DXVECTOR3& vFromPt )` → [`InsertData`](../../../symbols/55.md#sym-5574c3f186524829c44f1177cdafcecd5b618372)
- [L790–793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L790-L793) `void DxPieceQuickSort2::QuickSortProcess()` → [`QuickSortProcess`](../../../symbols/30.md#sym-30acb65a5711cf2c887b095715a6ce6e8b2d2434)
- [L795–857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L795-L857) `void DxPieceQuickSort2::DxQuickSort( PIECEDISTANCE pArray[], int ilo, int ihi )` → [`DxQuickSort`](../../../symbols/0e.md#sym-0e7b4f4185982cefd0910d05e02992f990d8e5fe)
- [L860–871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L860-L871) `void DxPieceQuickSort2::Swap( PIECEDISTANCE& pData1, PIECEDISTANCE& pData2 )` → [`Swap`](../../../symbols/21.md#sym-210dd62a81e43d19e22018878ba665485e0526cb)
- [L878–881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L878-L881) `DxReplaceContainer::DxReplaceContainer(void) : m_pd3dDevice(NULL)` → [`DxReplaceContainer`](../../../symbols/cd.md#sym-cd6724ece682601a1850a652c37e65a6146860c9)
- [L883–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L883-L885) `DxReplaceContainer::~DxReplaceContainer(void)` → [`~DxReplaceContainer`](../../../symbols/74.md#sym-748870b9c9071da4a51003b3086e63282107d188)
- [L887–893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L887-L893) `DXREPLACEPIECE* DxReplaceContainer::FindPice ( const char *szFile )` → [`FindPice`](../../../symbols/c9.md#sym-c9a5a58005436cdc0fb33ae3e810cb58462e0d26)
- [L895–921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L895-L921) `DXREPLACEPIECE* DxReplaceContainer::LoadPiece ( const char *szFile )` → [`LoadPiece`](../../../symbols/be.md#sym-be42e58443a527dbc568976848c16a3e810595c3)
- [L923–936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L923-L936) `void DxReplaceContainer::ReleasePiece ( char *szFile )` → [`ReleasePiece`](../../../symbols/56.md#sym-569ebc86a6896a6caa2fd8b76576b20c926cddab)
- [L938–943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L938-L943) `HRESULT DxReplaceContainer::OneTimeSceneInit ( char* szPath )` → [`OneTimeSceneInit`](../../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb)
- [L945–959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L945-L959) `HRESULT DxReplaceContainer::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L961–975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L961-L975) `HRESULT DxReplaceContainer::RestoreDeviceObjects ()` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L977–988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L977-L988) `HRESULT DxReplaceContainer::InvalidateDeviceObjects ()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L990–1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L990-L1001) `HRESULT DxReplaceContainer::DeleteDeviceObjects ()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L1003–1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1003-L1009) `HRESULT DxReplaceContainer::FinalCleanup ()` → [`FinalCleanup`](../../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003)
- [L1011–1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1011-L1018) `HRESULT DxReplaceContainer::CleanUp ()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L1020–1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1020-L1041) `HRESULT DxReplaceContainer::FrameMove ( float fTime, float fETime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L1048–1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1048-L1054) `HRESULT DxReplaceContainer::SetTime ( float fTime, float fElapsedTime )` → [`SetTime`](../../../symbols/c8.md#sym-c861da715e5e6132e3ae93ce87a9926d6f068980)
- [L1056–1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1056-L1132) `HRESULT DxReplaceContainer::DrawRePlacePieceNode( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJNODE *pNode, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect, float fDisPOW2 )` → [`DrawRePlacePieceNode`](../../../symbols/1a.md#sym-1ad6871497dc91cb8e2039b89d1b87df74191a95)
- [L1134–1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1134-L1197) `void DxReplaceContainer::DrawRePlacePieceNode_ALPHA( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJNODE *pNode, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect )` → [`DrawRePlacePieceNode_ALPHA`](../../../symbols/6f.md#sym-6ff76400c044cc583847e69ca5bdc34d7f80c8e9)
- [L1200–1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1200-L1261) `HRESULT DxReplaceContainer::DrawRePlacePiece ( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJ *pObjList, DXPIECEOBJNODE *pObjTree, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect, float fDisPOW2 )` → [`DrawRePlacePiece`](../../../symbols/e1.md#sym-e1b9de9a9141d1f02d3a987a590b0e6551238f65)
- [L1264–1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1264-L1269) `void DxReplaceContainer::DrawRePlacePiece( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJNODE *pObjTree, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect, float fDisPOW2 )` → [`DrawRePlacePiece`](../../../symbols/e1.md#sym-e1b9de9a9141d1f02d3a987a590b0e6551238f65)
- [L1272–1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1272-L1275) `void DxReplaceContainer::DrawRePlacePiece_ALPHA( LPDIRECT3DDEVICEQ pd3dDevice, DXPIECEOBJNODE *pObjTree, CLIPVOLUME *pCV, EMREFLECTOPTION emReflect )` → [`DrawRePlacePiece_ALPHA`](../../../symbols/13.md#sym-13046a3ed95aeeffcdb1abbaeaa3d637dbba7bbd)
- [L1277–1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L1277-L1291) `void DxReplaceContainer::DrawRePlacePiecePickAlpha( LPDIRECT3DDEVICEQ pd3dDevice )` → [`DrawRePlacePiecePickAlpha`](../../../symbols/db.md#sym-db9f2ec4456d475920d243e551f5c4e1b7e422fa)


### DxReplaceContainer::GetInstance — [L17–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L17-L21)

`DxReplaceContainer& DxReplaceContainer::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L20) **return_statement** `return Instance;`


### DxReplaceContainer::MakeAABBTree — [L23–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L23-L139)

`void DxReplaceContainer::MakeAABBTree ( LPDXPIECEOBJ *ppArray, DWORD dwArraySize, LPDXPIECEOBJNODE &pTreeNode, const D3DXVECTOR3 vMax, const D3DXVECTOR3 vMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L26) **binary_expression** `dwArraySize == 1`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L26) **if_statement** `if ( dwArraySize == 1 )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L28) **init_declarator** `&matComb = ppArray[0]->matComb`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L30) **init_declarator** `vMaxComb = ppArray[0]->pReplacePiece->vMax`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L31) **init_declarator** `vMinComb = ppArray[0]->pReplacePiece->vMin`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L32) **call_expression** `COLLISION::TransformAABB ( vMaxComb, vMinComb, matComb )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L34) **assignment_expression** `pTreeNode->vMax = vMaxComb`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L35) **assignment_expression** `pTreeNode->vMin = vMinComb`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L37) **assignment_expression** `pTreeNode->pPieceObj = ppArray[0]`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L38) **return_statement** `return;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L41) **binary_expression** `vMax.x - vMin.x`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L41) **init_declarator** `SizeX = vMax.x - vMin.x`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L42) **binary_expression** `vMax.y - vMin.y`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L42) **init_declarator** `SizeY = vMax.y - vMin.y`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L43) **binary_expression** `vMax.z - vMin.z`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L43) **init_declarator** `SizeZ = vMax.z - vMin.z`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L45) **init_declarator** `vDivMax = vMax`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L46) **init_declarator** `vDivMin = vMin`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L48) **assignment_expression** `vDivMin.x = vMin.x + SizeX/2`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L48) **binary_expression** `SizeX > SizeY`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L48) **binary_expression** `SizeX > SizeY && SizeX > SizeZ`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L48) **binary_expression** `SizeX > SizeZ`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L48) **binary_expression** `SizeX/2`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L48) **binary_expression** `vMin.x + SizeX/2`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L48) **if_statement** `if ( SizeX > SizeY && SizeX > SizeZ )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L49) **assignment_expression** `vDivMin.y = vMin.y + SizeY/2`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L49) **binary_expression** `SizeY > SizeZ`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L49) **binary_expression** `SizeY/2`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L49) **binary_expression** `vMin.y + SizeY/2`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L49) **if_statement** `if ( SizeY > SizeZ )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L50) **assignment_expression** `vDivMin.z = vMin.z + SizeZ/2`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L50) **binary_expression** `SizeZ/2`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L50) **binary_expression** `vMin.z + SizeZ/2`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L52) **init_declarator** `dwLeftCount = 0`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L52) **init_declarator** `dwRightCount = 0`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L53) **init_declarator** `* pLeftArray = new LPDXPIECEOBJ[dwArraySize]`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L53) **new_expression** `new LPDXPIECEOBJ[dwArraySize]`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L54) **init_declarator** `* pRightArray = new LPDXPIECEOBJ[dwArraySize]`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L54) **new_expression** `new LPDXPIECEOBJ[dwArraySize]`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L57) **assignment_expression** `i=0`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L57) **binary_expression** `i<dwArraySize`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L57) **for_statement** `for ( i=0; i<dwArraySize; i++ )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L57) **update_expression** `i++`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L59) **init_declarator** `&matComb = ppArray[i]->matComb`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L61) **binary_expression** `(ppArray[i]->pReplacePiece->vMax+ppArray[i]->pReplacePiece->vMin)*0.5f`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L61) **binary_expression** `ppArray[i]->pReplacePiece->vMax+ppArray[i]->pReplacePiece->vMin`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L61) **init_declarator** `vCenter = (ppArray[i]->pReplacePiece->vMax+ppArray[i]->pReplacePiece->vMin)*0.5f`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L62) **call_expression** `D3DXVec3TransformCoord ( &vCenter, &vCenter, &matComb )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L64) **call_expression** `COLLISION::IsWithInPoint(vDivMax,vDivMin,vCenter)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L64) **if_statement** `if ( COLLISION::IsWithInPoint(vDivMax,vDivMin,vCenter) )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L65) **assignment_expression** `pLeftArray[dwLeftCount++] = ppArray[i]`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L65) **update_expression** `dwLeftCount++`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L67) **assignment_expression** `pRightArray[dwRightCount++] = ppArray[i]`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L67) **update_expression** `dwRightCount++`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L70) **binary_expression** `dwLeftCount == 0`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L70) **binary_expression** `dwLeftCount == 0 \|\| dwRightCount == 0`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L70) **binary_expression** `dwRightCount == 0`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L70) **if_statement** `if ( dwLeftCount == 0 \|\| dwRightCount == 0 )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L72) **binary_expression** `dwArraySize / 2`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L72) **init_declarator** `dwDivCount = dwArraySize / 2`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L74) **assignment_expression** `dwLeftCount = 0`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L75) **assignment_expression** `dwRightCount = 0`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L77) **assignment_expression** `i=0`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L77) **binary_expression** `i<dwDivCount`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L77) **for_statement** `for ( i=0; i<dwDivCount; i++ )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L77) **update_expression** `i++`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L78) **assignment_expression** `pLeftArray[dwLeftCount++] = ppArray[i]`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L78) **update_expression** `dwLeftCount++`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L80) **assignment_expression** `i=dwDivCount`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L80) **binary_expression** `i<dwArraySize`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L80) **for_statement** `for ( i=dwDivCount; i<dwArraySize; i++ )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L80) **update_expression** `i++`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L81) **assignment_expression** `pRightArray[dwRightCount++] = ppArray[i]`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L81) **update_expression** `dwRightCount++`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L87) **assignment_expression** `vCMax = D3DXVECTOR3(-FLT_MAX,-FLT_MAX,-FLT_MAX)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L87) **call_expression** `D3DXVECTOR3(-FLT_MAX,-FLT_MAX,-FLT_MAX)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L87) **unary_expression** `-FLT_MAX`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L88) **assignment_expression** `vCMin = D3DXVECTOR3(FLT_MAX,FLT_MAX,FLT_MAX)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L88) **call_expression** `D3DXVECTOR3(FLT_MAX,FLT_MAX,FLT_MAX)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L89) **assignment_expression** `i=0`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L89) **binary_expression** `i<dwLeftCount`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L89) **for_statement** `for ( i=0; i<dwLeftCount; i++ )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L89) **update_expression** `i++`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L91) **init_declarator** `&matComb = pLeftArray[i]->matComb`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L93) **init_declarator** `vNodeMax = pLeftArray[i]->pReplacePiece->vMax`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L94) **init_declarator** `vNodeMin = pLeftArray[i]->pReplacePiece->vMin`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L95) **call_expression** `COLLISION::TransformAABB ( vNodeMax, vNodeMin, matComb )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L97) **assignment_expression** `vCMax.x = vNodeMax.x`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L97) **binary_expression** `vCMax.x < vNodeMax.x`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L97) **if_statement** `if ( vCMax.x < vNodeMax.x )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L98) **assignment_expression** `vCMax.y = vNodeMax.y`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L98) **binary_expression** `vCMax.y < vNodeMax.y`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L98) **if_statement** `if ( vCMax.y < vNodeMax.y )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L99) **assignment_expression** `vCMax.z = vNodeMax.z`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L99) **binary_expression** `vCMax.z < vNodeMax.z`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L99) **if_statement** `if ( vCMax.z < vNodeMax.z )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L101) **assignment_expression** `vCMin.x = vNodeMin.x`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L101) **binary_expression** `vCMin.x > vNodeMin.x`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L101) **if_statement** `if ( vCMin.x > vNodeMin.x )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L102) **assignment_expression** `vCMin.y = vNodeMin.y`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L102) **binary_expression** `vCMin.y > vNodeMin.y`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L102) **if_statement** `if ( vCMin.y > vNodeMin.y )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L103) **assignment_expression** `vCMin.z = vNodeMin.z`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L103) **binary_expression** `vCMin.z > vNodeMin.z`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L103) **if_statement** `if ( vCMin.z > vNodeMin.z )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L106) **assignment_expression** `pTreeNode->pLeftChild = new DXPIECEOBJNODE`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L106) **new_expression** `new DXPIECEOBJNODE`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L107) **assignment_expression** `pTreeNode->pLeftChild->vMax = vCMax`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L108) **assignment_expression** `pTreeNode->pLeftChild->vMin = vCMin`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L109) **call_expression** `MakeAABBTree ( pLeftArray, dwLeftCount, pTreeNode->pLeftChild, vCMax, vCMin )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L113) **assignment_expression** `vCMax = D3DXVECTOR3(-FLT_MAX,-FLT_MAX,-FLT_MAX)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L113) **call_expression** `D3DXVECTOR3(-FLT_MAX,-FLT_MAX,-FLT_MAX)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L113) **unary_expression** `-FLT_MAX`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L114) **assignment_expression** `vCMin = D3DXVECTOR3(FLT_MAX,FLT_MAX,FLT_MAX)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L114) **call_expression** `D3DXVECTOR3(FLT_MAX,FLT_MAX,FLT_MAX)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L115) **assignment_expression** `i=0`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L115) **binary_expression** `i<dwRightCount`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L115) **for_statement** `for ( i=0; i<dwRightCount; i++ )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L115) **update_expression** `i++`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L117) **init_declarator** `&matComb = pRightArray[i]->matComb`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L119) **init_declarator** `vNodeMax = pRightArray[i]->pReplacePiece->vMax`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L120) **init_declarator** `vNodeMin = pRightArray[i]->pReplacePiece->vMin`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L121) **call_expression** `COLLISION::TransformAABB ( vNodeMax, vNodeMin, matComb )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L123) **assignment_expression** `vCMax.x = vNodeMax.x`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L123) **binary_expression** `vCMax.x < vNodeMax.x`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L123) **if_statement** `if ( vCMax.x < vNodeMax.x )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L124) **assignment_expression** `vCMax.y = vNodeMax.y`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L124) **binary_expression** `vCMax.y < vNodeMax.y`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L124) **if_statement** `if ( vCMax.y < vNodeMax.y )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L125) **assignment_expression** `vCMax.z = vNodeMax.z`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L125) **binary_expression** `vCMax.z < vNodeMax.z`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L125) **if_statement** `if ( vCMax.z < vNodeMax.z )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L127) **assignment_expression** `vCMin.x = vNodeMin.x`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L127) **binary_expression** `vCMin.x > vNodeMin.x`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L127) **if_statement** `if ( vCMin.x > vNodeMin.x )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L128) **assignment_expression** `vCMin.y = vNodeMin.y`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L128) **binary_expression** `vCMin.y > vNodeMin.y`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L128) **if_statement** `if ( vCMin.y > vNodeMin.y )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L129) **assignment_expression** `vCMin.z = vNodeMin.z`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L129) **binary_expression** `vCMin.z > vNodeMin.z`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L129) **if_statement** `if ( vCMin.z > vNodeMin.z )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L132) **assignment_expression** `pTreeNode->pRightChild = new DXPIECEOBJNODE`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L132) **new_expression** `new DXPIECEOBJNODE`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L133) **assignment_expression** `pTreeNode->pRightChild->vMax = vCMax`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L134) **assignment_expression** `pTreeNode->pRightChild->vMin = vCMin`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L135) **call_expression** `MakeAABBTree ( pRightArray, dwRightCount, pTreeNode->pRightChild, vCMax, vCMin )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L137) **call_expression** `SAFE_DELETE_ARRAY(pLeftArray)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L138) **call_expression** `SAFE_DELETE_ARRAY(pRightArray)`


### DxReplaceContainer::MakeAABBTree — [L141–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L141-L203)

`void DxReplaceContainer::MakeAABBTree ( LPDXPIECEOBJNODE &pTreeHead, LPDXPIECEOBJ pListHead )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L143) **call_expression** `SAFE_DELETE(pTreeHead)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L145) **init_declarator** `dwNodeCount = 0`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L149) **assignment_expression** `pNodeCur = pListHead`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L150) **while_statement** `while ( pNodeCur )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L152) **update_expression** `dwNodeCount++`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L153) **assignment_expression** `pNodeCur = pNodeCur->pNext`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L156) **binary_expression** `dwNodeCount == 0`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L156) **if_statement** `if ( dwNodeCount == 0 )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L156) **return_statement** `return;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L159) **init_declarator** `*ppArray = new LPDXPIECEOBJ[dwNodeCount]`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L159) **new_expression** `new LPDXPIECEOBJ[dwNodeCount]`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L161) **assignment_expression** `dwNodeCount = 0`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L162) **assignment_expression** `pNodeCur = pListHead`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L163) **while_statement** `while ( pNodeCur )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L165) **assignment_expression** `ppArray[dwNodeCount++] = pNodeCur`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L165) **update_expression** `dwNodeCount++`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L166) **assignment_expression** `pNodeCur = pNodeCur->pNext`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L169) **call_expression** `D3DXVECTOR3(-FLT_MAX,-FLT_MAX,-FLT_MAX)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L169) **init_declarator** `vMax = D3DXVECTOR3(-FLT_MAX,-FLT_MAX,-FLT_MAX)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L169) **unary_expression** `-FLT_MAX`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L170) **call_expression** `D3DXVECTOR3(FLT_MAX,FLT_MAX,FLT_MAX)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L170) **init_declarator** `vMin = D3DXVECTOR3(FLT_MAX,FLT_MAX,FLT_MAX)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L172) **binary_expression** `i<dwNodeCount`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L172) **for_statement** `for ( DWORD i=0; i<dwNodeCount; i++ )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L172) **init_declarator** `i=0`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L172) **update_expression** `i++`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L174) **init_declarator** `&matComb = ppArray[i]->matComb`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L176) **init_declarator** `vNodeMax = ppArray[i]->pReplacePiece->vMax`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L177) **init_declarator** `vNodeMin = ppArray[i]->pReplacePiece->vMin`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L178) **call_expression** `COLLISION::TransformAABB ( vNodeMax, vNodeMin, matComb )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L180) **assignment_expression** `vMax.x = vNodeMax.x`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L180) **binary_expression** `vMax.x < vNodeMax.x`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L180) **if_statement** `if ( vMax.x < vNodeMax.x )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L181) **assignment_expression** `vMax.y = vNodeMax.y`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L181) **binary_expression** `vMax.y < vNodeMax.y`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L181) **if_statement** `if ( vMax.y < vNodeMax.y )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L182) **assignment_expression** `vMax.z = vNodeMax.z`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L182) **binary_expression** `vMax.z < vNodeMax.z`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L182) **if_statement** `if ( vMax.z < vNodeMax.z )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L184) **assignment_expression** `vMin.x = vNodeMin.x`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L184) **binary_expression** `vMin.x > vNodeMin.x`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L184) **if_statement** `if ( vMin.x > vNodeMin.x )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L185) **assignment_expression** `vMin.y = vNodeMin.y`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L185) **binary_expression** `vMin.y > vNodeMin.y`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L185) **if_statement** `if ( vMin.y > vNodeMin.y )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L186) **assignment_expression** `vMin.z = vNodeMin.z`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L186) **binary_expression** `vMin.z > vNodeMin.z`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L186) **if_statement** `if ( vMin.z > vNodeMin.z )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L189) **assignment_expression** `ppArray[i]->m_vCenter = (vNodeMax+vNodeMin) * 0.5f`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L189) **binary_expression** `(vNodeMax+vNodeMin) * 0.5f`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L189) **binary_expression** `vNodeMax+vNodeMin`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L190) **assignment_expression** `vNodeMax = vNodeMax - ppArray[i]->m_vCenter`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L190) **binary_expression** `vNodeMax - ppArray[i]->m_vCenter`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L191) **assignment_expression** `ppArray[i]->m_fLengthPOW2 = (vNodeMax.x*vNodeMax.x) + (vNodeMax.y*vNodeMax.y) + (vNodeMax.z*vNodeMax.z)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L191) **binary_expression** `(vNodeMax.x*vNodeMax.x) + (vNodeMax.y*vNodeMax.y)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L191) **binary_expression** `(vNodeMax.x*vNodeMax.x) + (vNodeMax.y*vNodeMax.y) + (vNodeMax.z*vNodeMax.z)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L191) **binary_expression** `vNodeMax.x*vNodeMax.x`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L191) **binary_expression** `vNodeMax.y*vNodeMax.y`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L191) **binary_expression** `vNodeMax.z*vNodeMax.z`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L194) **call_expression** `ppArray[i]->CheckPointLight()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L197) **assignment_expression** `pTreeHead = new DXPIECEOBJNODE`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L197) **new_expression** `new DXPIECEOBJNODE`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L198) **assignment_expression** `pTreeHead->vMax = vMax`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L199) **assignment_expression** `pTreeHead->vMin = vMin`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L200) **call_expression** `MakeAABBTree ( ppArray, dwNodeCount, pTreeHead, vMax, vMin )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L202) **call_expression** `SAFE_DELETE_ARRAY(ppArray)`


### DXREPLACEPIECE::~DXREPLACEPIECE — [L206–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L206-L209)

`DXREPLACEPIECE::~DXREPLACEPIECE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L208) **call_expression** `CleanUp ()`


### DXREPLACEPIECE::Load — [L211–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L211-L299)

`HRESULT DXREPLACEPIECE::Load ( const char* szFile, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L213) **init_declarator** `hr=S_OK`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L215) **call_expression** `CleanUp ()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L217) **if_statement** `if( !szFile )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L217) **return_statement** `return E_FAIL;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L217) **unary_expression** `!szFile`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L219) **binary_expression** `strlen(szFile)+1`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L219) **call_expression** `strlen(szFile)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L219) **init_declarator** `nStrLen = strlen(szFile)+1`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L220) **assignment_expression** `DXREPLACEPIECE::szFileName = new char[nStrLen]`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L220) **new_expression** `new char[nStrLen]`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L221) **call_expression** `StringCchCopy( DXREPLACEPIECE::szFileName, nStrLen, szFile )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L223) **init_declarator** `szFullName[MAX_PATH] = "<string>"`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L224) **call_expression** `DxReplaceContainer::GetInstance()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L224) **call_expression** `DxReplaceContainer::GetInstance().GetPath()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L224) **call_expression** `StringCchCopy( szFullName, MAX_PATH, DxReplaceContainer::GetInstance().GetPath() )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L225) **call_expression** `StringCchCat( szFullName, MAX_PATH, szFile )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L228) **call_expression** `SFile.OpenFile ( FOT_READ, szFullName )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L228) **if_statement** `if ( SFile.OpenFile ( FOT_READ, szFullName ) )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L230) **init_declarator** `bExist = FALSE`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L232) **binary_expression** `SFile >> DXREPLACEPIECE::vMax`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L233) **binary_expression** `SFile >> DXREPLACEPIECE::vMin`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L235) **binary_expression** `SFile >> bExist`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L236) **if_statement** `if ( bExist )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L238) **assignment_expression** `DXREPLACEPIECE::pFrameRoot = new DxFrame`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L238) **new_expression** `new DxFrame`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L239) **call_expression** `DXREPLACEPIECE::pFrameRoot->LoadFile ( SFile, pd3dDevice, DXREPLACEPIECE::pEffectHead, DXREPLACEPIECE::pAphaMapFrameHead )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L242) **binary_expression** `SFile >> bExist`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L243) **if_statement** `if ( bExist )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L245) **assignment_expression** `DXREPLACEPIECE::pAniManHead = new DxAnimationMan`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L245) **new_expression** `new DxAnimationMan`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L246) **call_expression** `DXREPLACEPIECE::pAniManHead->LoadFile ( SFile, pd3dDevice )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L249) **binary_expression** `SFile >> DXREPLACEPIECE::bRendAni`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L251) **init_declarator** `dwMaxCount = 0`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L252) **binary_expression** `SFile >> dwMaxCount`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L253) **binary_expression** `i<dwMaxCount`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L253) **for_statement** `for ( DWORD i=0; i<dwMaxCount; i++ )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L253) **init_declarator** `i=0`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L253) **update_expression** `i++`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L255) **assignment_expression** `hr = DxLandMan::EffectLoadToList ( pd3dDevice, SFile, DXREPLACEPIECE::pGlobalEffectHead )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L255) **call_expression** `DxLandMan::EffectLoadToList ( pd3dDevice, SFile, DXREPLACEPIECE::pGlobalEffectHead )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L256) **call_expression** `FAILED(hr)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L256) **if_statement** `if ( FAILED(hr) )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L257) **call_expression** `MessageBox ( NULL, "<string>", "<string>", MB_OK )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L260) **binary_expression** `SFile >> bExist`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L261) **if_statement** `if ( bExist )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L263) **while_statement** `while ( bExist )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L265) **init_declarator** `pLandEff = new DXLANDEFF`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L265) **new_expression** `new DXLANDEFF`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L266) **call_expression** `pLandEff->Load ( SFile, pd3dDevice )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L267) **call_expression** `DXREPLACEPIECE::AddLandEff ( pLandEff )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L269) **assignment_expression** `bExist = FALSE`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L270) **binary_expression** `SFile >> bExist`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L274) **binary_expression** `SFile >> bExist`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L275) **if_statement** `if ( bExist )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L277) **assignment_expression** `DXREPLACEPIECE::m_pStaticMesh = new DxStaticMesh`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L277) **new_expression** `new DxStaticMesh`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L278) **call_expression** `DXREPLACEPIECE::m_pStaticMesh->Load( pd3dDevice, SFile, FALSE, TRUE )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L281) **assignment_expression** `pPos = &DXREPLACEPIECE::m_pStaticMesh->GetAABBMax()`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L281) **call_expression** `DXREPLACEPIECE::m_pStaticMesh->GetAABBMax()`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L282) **assignment_expression** `DXREPLACEPIECE::vMax.x = pPos->x`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L282) **binary_expression** `DXREPLACEPIECE::vMax.x < pPos->x`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L282) **if_statement** `if( DXREPLACEPIECE::vMax.x < pPos->x )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L283) **assignment_expression** `DXREPLACEPIECE::vMax.y = pPos->y`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L283) **binary_expression** `DXREPLACEPIECE::vMax.y < pPos->y`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L283) **if_statement** `if( DXREPLACEPIECE::vMax.y < pPos->y )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L284) **assignment_expression** `DXREPLACEPIECE::vMax.z = pPos->z`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L284) **binary_expression** `DXREPLACEPIECE::vMax.z < pPos->z`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L284) **if_statement** `if( DXREPLACEPIECE::vMax.z < pPos->z )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L286) **assignment_expression** `pPos = &DXREPLACEPIECE::m_pStaticMesh->GetAABBMin()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L286) **call_expression** `DXREPLACEPIECE::m_pStaticMesh->GetAABBMin()`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L287) **assignment_expression** `DXREPLACEPIECE::vMin.x = pPos->x`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L287) **binary_expression** `DXREPLACEPIECE::vMin.x > pPos->x`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L287) **if_statement** `if( DXREPLACEPIECE::vMin.x > pPos->x )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L288) **assignment_expression** `DXREPLACEPIECE::vMin.y = pPos->y`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L288) **binary_expression** `DXREPLACEPIECE::vMin.y > pPos->y`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L288) **if_statement** `if( DXREPLACEPIECE::vMin.y > pPos->y )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L289) **assignment_expression** `DXREPLACEPIECE::vMin.z = pPos->z`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L289) **binary_expression** `DXREPLACEPIECE::vMin.y > pPos->z`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L289) **if_statement** `if( DXREPLACEPIECE::vMin.y > pPos->z )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L295) **call_expression** `CDebugSet::ErrorFile( "<string>", szFile )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L298) **return_statement** `return S_OK;`


### DXREPLACEPIECE::InitDeviceObjects — [L301–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L301-L312)

`HRESULT DXREPLACEPIECE::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L303) **init_declarator** `pCur = m_pLandEffList`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L304) **while_statement** `while ( pCur )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L306) **call_expression** `pCur->InitDeviceObjects ( pd3dDevice )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L308) **assignment_expression** `pCur = pCur->m_pNext`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L311) **return_statement** `return S_OK;`


### DXREPLACEPIECE::RestoreDeviceObjects — [L314–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L314-L337)

`HRESULT DXREPLACEPIECE::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L319) **assignment_expression** `pEffectCur = pEffectHead`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L320) **binary_expression** `pEffectCur != NULL`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L320) **while_statement** `while ( pEffectCur != NULL )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L322) **call_expression** `pEffectCur->RestoreDeviceObjects ( pd3dDevice )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L323) **assignment_expression** `pEffectCur = pEffectCur->pEffectNext`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L327) **init_declarator** `pCur = m_pLandEffList`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L328) **while_statement** `while ( pCur )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L330) **call_expression** `pCur->RestoreDeviceObjects ( pd3dDevice )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L332) **assignment_expression** `pCur = pCur->m_pNext`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L336) **return_statement** `return S_OK;`


### DXREPLACEPIECE::InvalidateDeviceObjects — [L339–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L339-L369)

`HRESULT DXREPLACEPIECE::InvalidateDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L344) **assignment_expression** `pEffectCur = pEffectHead`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L345) **binary_expression** `pEffectCur != NULL`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L345) **while_statement** `while ( pEffectCur != NULL )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L347) **call_expression** `pEffectCur->InvalidateDeviceObjects ()`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L348) **assignment_expression** `pEffectCur = pEffectCur->pEffectNext`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L351) **assignment_expression** `pEffectCur = pGlobalEffectHead`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L352) **while_statement** `while ( pEffectCur )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L354) **call_expression** `pEffectCur->InvalidateDeviceObjects ()`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L355) **assignment_expression** `pEffectCur = pEffectCur->pEffectNext`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L359) **init_declarator** `pCur = m_pLandEffList`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L360) **while_statement** `while ( pCur )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L362) **call_expression** `pCur->InvalidateDeviceObjects ()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L364) **assignment_expression** `pCur = pCur->m_pNext`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L368) **return_statement** `return S_OK;`


### DXREPLACEPIECE::DeleteDeviceObjects — [L371–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L371-L395)

`HRESULT DXREPLACEPIECE::DeleteDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L373) **init_declarator** `pCur = m_pLandEffList`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L374) **while_statement** `while ( pCur )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L376) **call_expression** `pCur->DeleteDeviceObjects ()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L378) **assignment_expression** `pCur = pCur->m_pNext`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L381) **call_expression** `SAFE_DELETE_ARRAY(szFileName)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L383) **call_expression** `SAFE_DELETE(pFrameRoot)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L384) **call_expression** `SAFE_DELETE(pAniManHead)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L386) **call_expression** `SAFE_DELETE(m_pStaticMesh)`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L388) **call_expression** `SAFE_DELETE(m_pLandEffList)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L389) **call_expression** `SAFE_DELETE(pEffectHead)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L390) **call_expression** `SAFE_DELETE(pGlobalEffectHead)`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L392) **call_expression** `SAFE_DELETE(pNext)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L394) **return_statement** `return S_OK;`


### DXREPLACEPIECE::SetCurTime — [L397–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L397-L400)

`HRESULT DXREPLACEPIECE::SetCurTime ( float fCurTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L399) **return_statement** `return S_OK;`


### DXREPLACEPIECE::FrameMove — [L402–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L402-L415)

`HRESULT DXREPLACEPIECE::FrameMove ( float fTime, float fETime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L404) **init_declarator** `* pAniManCur = pAniManHead`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L405) **while_statement** `while ( pAniManCur )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L407) **call_expression** `pAniManCur->SetCurTime ( fTime )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L409) **assignment_expression** `pAniManCur = pAniManCur->m_pNext`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L412) **call_expression** `DXLANDEFF::FrameMove ( fTime, fETime )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L414) **return_statement** `return S_OK;`


### DXREPLACEPIECE::DrawFrame — [L417–466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L417-L466)

`void DXREPLACEPIECE::DrawFrame( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, float fAlpha )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L421) **assignment_expression** `pEffectCur = pframeCur->pEffectPrev`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L422) **while_statement** `while ( pEffectCur )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L424) **call_expression** `pEffectCur->Render ( pframeCur, pd3dDevice )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L425) **assignment_expression** `pEffectCur = pEffectCur->pLocalFrameEffNext`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L428) **if_statement** `if ( pframeCur->pEffect )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L431) **assignment_expression** `pEffectCur = pframeCur->pEffect`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L432) **while_statement** `while ( pEffectCur )`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L434) **call_expression** `pEffectCur->Render ( pframeCur, pd3dDevice )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L435) **assignment_expression** `pEffectCur = pEffectCur->pLocalFrameEffNext`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L440) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, &pframeCur->matCombined )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L442) **binary_expression** `pframeCur->pmsMeshs != NULL`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L442) **if_statement** `if ( pframeCur->pmsMeshs != NULL )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L444) **init_declarator** `*pmsMeshs = pframeCur->pmsMeshs`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L445) **binary_expression** `pmsMeshs != NULL`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L445) **while_statement** `while ( pmsMeshs != NULL )`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L447) **if_statement** `if ( pmsMeshs->m_pDxOctreeMesh )`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L449) **call_expression** `pmsMeshs->RenderOctree( pd3dDevice, fAlpha )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L451) **assignment_expression** `pmsMeshs = pmsMeshs->pMeshNext`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L457) **assignment_expression** `pEffectCur = pframeCur->pEffectNext`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L458) **while_statement** `while ( pEffectCur )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L460) **call_expression** `pEffectCur->Render ( pframeCur, pd3dDevice )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L461) **assignment_expression** `pEffectCur = pEffectCur->pLocalFrameEffNext`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L464) **call_expression** `DrawFrame ( pframeCur->pframeSibling, pd3dDevice, fAlpha )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L464) **if_statement** `if ( pframeCur->pframeSibling )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L465) **call_expression** `DrawFrame ( pframeCur->pframeFirstChild, pd3dDevice, fAlpha )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L465) **if_statement** `if ( pframeCur->pframeFirstChild )`


### DXREPLACEPIECE::DrawAlpha — [L468–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L468-L490)

`void DXREPLACEPIECE::DrawAlpha ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, float fAlpha )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L470) **if_statement** `if ( !pframeCur->pEffect )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L470) **unary_expression** `!pframeCur->pEffect`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L472) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, &pframeCur->matCombined )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L474) **binary_expression** `pframeCur->pmsMeshs != NULL`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L474) **if_statement** `if ( pframeCur->pmsMeshs != NULL )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L476) **init_declarator** `*pmsMeshs = pframeCur->pmsMeshs`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L477) **binary_expression** `pmsMeshs != NULL`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L477) **while_statement** `while ( pmsMeshs != NULL )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L479) **if_statement** `if ( pmsMeshs->m_pDxOctreeMesh )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L481) **call_expression** `pmsMeshs->RenderOctreeAlphaMap( pd3dDevice, FALSE, fAlpha )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L483) **assignment_expression** `pmsMeshs = pmsMeshs->pMeshNext`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L488) **call_expression** `DrawAlpha ( pframeCur->pframeSibling, pd3dDevice, fAlpha )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L488) **if_statement** `if ( pframeCur->pframeSibling )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L489) **call_expression** `DrawAlpha ( pframeCur->pframeFirstChild, pd3dDevice, fAlpha )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L489) **if_statement** `if ( pframeCur->pframeFirstChild )`


### DXREPLACEPIECE::UpdateFrames — [L492–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L492-L503)

`HRESULT DXREPLACEPIECE::UpdateFrames ( DxFrame *pframeCur, D3DXMATRIX &matCur )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L494) **init_declarator** `hr = S_OK`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L497) **call_expression** `D3DXMatrixMultiply ( &pframeCur->matCombined, &pframeCur->matRot, &matCur )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L499) **call_expression** `UpdateFrames ( pframeCur->pframeSibling, matCur )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L499) **if_statement** `if ( pframeCur->pframeSibling )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L500) **call_expression** `UpdateFrames ( pframeCur->pframeFirstChild, pframeCur->matCombined )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L500) **if_statement** `if ( pframeCur->pframeFirstChild )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L502) **return_statement** `return S_OK;`


### DXREPLACEPIECE::RenderAlpha — [L505–510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L505-L510)

`HRESULT DXREPLACEPIECE::RenderAlpha ( LPDIRECT3DDEVICEQ pd3dDevice, BOOL bShadow, float fAlpha )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L507) **call_expression** `DrawAlpha ( pFrameRoot, pd3dDevice, fAlpha )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L509) **return_statement** `return S_OK;`


### DXREPLACEPIECE::Render — [L512–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L512-L552)

`HRESULT DXREPLACEPIECE::Render ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX* pMatWorld, CLIPVOLUME* pCV, float fAlpha )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L514) **call_expression** `GASSERT(pd3dDevice)`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L515) **call_expression** `GASSERT(pMatWorld)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L517) **if_statement** `if ( pFrameRoot )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L519) **call_expression** `UpdateFrames ( pFrameRoot, *pMatWorld )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L520) **call_expression** `DrawFrame( pFrameRoot, pd3dDevice, fAlpha )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L522) **if_statement** `if ( m_pStaticMesh )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L524) **if_statement** `if( pCV )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L526) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, pMatWorld )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L529) **call_expression** `D3DXClipVolumeTransform ( sCV, (*pCV), (*pMatWorld) )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L531) **call_expression** `m_pStaticMesh->Render_DYNAMIC_( pd3dDevice, sCV, NULL )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L532) **call_expression** `m_pStaticMesh->Render_DYNAMIC_Alpha( pd3dDevice, sCV, NULL )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L536) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, pMatWorld )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L537) **call_expression** `m_pStaticMesh->Render_PIECE_( pd3dDevice, NULL )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L538) **call_expression** `m_pStaticMesh->Render_PIECE_Alpha( pd3dDevice, NULL )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L542) **init_declarator** `* pAniManCur = pAniManHead`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L543) **while_statement** `while ( pAniManCur )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L545) **call_expression** `pAniManCur->SetWorldMatrix ( *pMatWorld )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L546) **call_expression** `pAniManCur->Render( pd3dDevice, fAlpha )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L548) **assignment_expression** `pAniManCur = pAniManCur->m_pNext`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L551) **return_statement** `return S_OK;`


### DXREPLACEPIECE::Render_ALPHA — [L554–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L554-L603)

`void DXREPLACEPIECE::Render_ALPHA ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX* pMatWorld, CLIPVOLUME* pCV, float fAlpha )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L559) **if_statement** `if ( pFrameRoot )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L561) **call_expression** `UpdateFrames ( pFrameRoot, *pMatWorld )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L562) **call_expression** `RenderAlpha ( pd3dDevice, FALSE, fAlpha )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L564) **if_statement** `if ( m_pStaticMesh )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L566) **if_statement** `if( pCV )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L568) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, pMatWorld )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L571) **call_expression** `D3DXClipVolumeTransform ( sCV, (*pCV), (*pMatWorld) )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L573) **call_expression** `m_pStaticMesh->Render_DYNAMIC_SoftAlpha( pd3dDevice, sCV, NULL )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L577) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, pMatWorld )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L578) **call_expression** `m_pStaticMesh->Render_PIECE_SoftAlpha( pd3dDevice, NULL )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L583) **init_declarator** `pEffCur = pGlobalEffectHead`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L584) **while_statement** `while ( pEffCur )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L586) **assignment_expression** `*pEffCur->m_pmatLocal = *pMatWorld`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L587) **call_expression** `pEffCur->Render( NULL, pd3dDevice )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L588) **assignment_expression** `pEffCur = pEffCur->pEffectNext`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L591) **init_declarator** `pCur = m_pLandEffList`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L592) **while_statement** `while ( pCur )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L594) **init_declarator** `backupMat = pCur->m_matWorld`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L595) **call_expression** `D3DXMatrixMultiply( &pCur->m_matWorld, &backupMat, pMatWorld )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L597) **call_expression** `pCur->Render ( pd3dDevice, pCV )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L599) **assignment_expression** `pCur->m_matWorld = backupMat`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L601) **assignment_expression** `pCur = pCur->m_pNext`


### DXREPLACEPIECE::AddLandEff — [L605–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L605-L610)

`void DXREPLACEPIECE::AddLandEff ( PLANDEFF pLandEff )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L607) **update_expression** `m_dwNumLandEff++`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L608) **assignment_expression** `pLandEff->m_pNext = m_pLandEffList`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L609) **assignment_expression** `m_pLandEffList = pLandEff`


### DXPIECEOBJ::CheckPickAlpha — [L612–660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L612-L660)

`void DXPIECEOBJ::CheckPickAlpha( const D3DXVECTOR3& vMax, const D3DXVECTOR3& vMin, float fLength, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L614) **if_statement** `if( !pReplacePiece )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L614) **return_statement** `return;`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L614) **unary_expression** `!pReplacePiece`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L616) **call_expression** `DxViewPort::GetInstance()`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L616) **call_expression** `DxViewPort::GetInstance().GetFromPt()`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L616) **init_declarator** `& vFromPt = DxViewPort::GetInstance().GetFromPt()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L617) **call_expression** `DxViewPort::GetInstance()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L617) **call_expression** `DxViewPort::GetInstance().GetLookatPt()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L617) **init_declarator** `& vLookatPt = DxViewPort::GetInstance().GetLookatPt()`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L619) **init_declarator** `fTempLength(0.f)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L620) **init_declarator** `vDir(0.f,0.f,0.f)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L622) **assignment_expression** `vDir = m_vCenter - vFromPt`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L622) **binary_expression** `m_vCenter - vFromPt`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L623) **assignment_expression** `fTempLength = vDir.x*vDir.x + vDir.y*vDir.y + vDir.z*vDir.z`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L623) **binary_expression** `vDir.x*vDir.x`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L623) **binary_expression** `vDir.x*vDir.x + vDir.y*vDir.y`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L623) **binary_expression** `vDir.x*vDir.x + vDir.y*vDir.y + vDir.z*vDir.z`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L623) **binary_expression** `vDir.y*vDir.y`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L623) **binary_expression** `vDir.z*vDir.z`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L625) **binary_expression** `fLength > (fTempLength - m_fLengthPOW2)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L625) **binary_expression** `fTempLength - m_fLengthPOW2`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L625) **if_statement** `if( fLength > (fTempLength - m_fLengthPOW2) )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L628) **call_expression** `COLLISION::IsCollisionLineToAABB( vFromPt, vLookatPt, vMax, vMin )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L628) **if_statement** `if ( COLLISION::IsCollisionLineToAABB( vFromPt, vLookatPt, vMax, vMin ) )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L630) **assignment_expression** `m_fAlpha -= fElapsedTime*0.6f`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L630) **binary_expression** `fElapsedTime*0.6f`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L630) **binary_expression** `m_fAlpha > 0.4f`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L630) **if_statement** `if( m_fAlpha > 0.4f )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L631) **assignment_expression** `m_fAlpha = 0.4f`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L633) **assignment_expression** `m_bAplhaBlend = TRUE`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L635) **if_statement** `if( m_bAplhaBlend )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L637) **binary_expression** `m_fAlpha < 1.f`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L637) **if_statement** `if( m_fAlpha < 1.f )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L639) **assignment_expression** `m_fAlpha += fElapsedTime*0.6f`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L639) **binary_expression** `fElapsedTime*0.6f`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L641) **binary_expression** `m_fAlpha > 1.f`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L641) **if_statement** `if( m_fAlpha > 1.f )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L643) **assignment_expression** `m_bAplhaBlend = FALSE`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L644) **assignment_expression** `m_fAlpha = 1.f`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L648) **if_statement** `if( m_bAplhaBlend )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L650) **binary_expression** `m_fAlpha < 1.f`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L650) **if_statement** `if( m_fAlpha < 1.f )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L652) **assignment_expression** `m_fAlpha += fElapsedTime*0.6f`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L652) **binary_expression** `fElapsedTime*0.6f`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L654) **binary_expression** `m_fAlpha > 1.f`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L654) **if_statement** `if( m_fAlpha > 1.f )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L656) **assignment_expression** `m_bAplhaBlend = FALSE`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L657) **assignment_expression** `m_fAlpha = 1.f`


### DXPIECEOBJ::CheckPointLight — [L662–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L662-L665)

`void DXPIECEOBJ::CheckPointLight()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L664) **call_expression** `DxLightMan::GetInstance()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L664) **call_expression** `DxLightMan::GetInstance()->SetPiecePointIndex( m_vCenter, m_fLengthPOW2, m_vecPointIndex )`


### DXPIECEOBJ::RenderPointLight — [L667–689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L667-L689)

`void DXPIECEOBJ::RenderPointLight( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L672) **binary_expression** `i<2`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L672) **for_statement** `for( DWORD i=0; i<2; ++i )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L672) **init_declarator** `i=0`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L672) **update_expression** `++i`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L674) **binary_expression** `m_vecPointIndex.size() > i`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L674) **call_expression** `m_vecPointIndex.size()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L674) **if_statement** `if( m_vecPointIndex.size() > i )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L676) **call_expression** `DxLightMan::GetInstance()`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L676) **call_expression** `DxLightMan::GetInstance()->GetPointLight( m_vecPointIndex[i] )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L676) **init_declarator** `* pLight = DxLightMan::GetInstance()->GetPointLight( m_vecPointIndex[i] )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L677) **if_statement** `if( pLight )`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L679) **binary_expression** `i+1`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L679) **call_expression** `pd3dDevice->SetLight( i+1, pLight )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L680) **binary_expression** `i+1`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L680) **call_expression** `pd3dDevice->LightEnable( i+1, TRUE )`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L682) **continue_statement** `continue;`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L687) **binary_expression** `i+1`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L687) **call_expression** `pd3dDevice->LightEnable( i+1, FALSE )`


### DxPieceQuickSort2::DxPieceQuickSort2 — [L694–699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L694-L699)

`DxPieceQuickSort2::DxPieceQuickSort2() : m_pArrayPiece(NULL), m_dwArraySize(0), m_dwPieceCount(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxPieceQuickSort2::~DxPieceQuickSort2 — [L701–706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L701-L706)

`DxPieceQuickSort2::~DxPieceQuickSort2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L703) **assignment_expression** `m_dwPieceCount = 0`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L704) **assignment_expression** `m_dwArraySize = 0`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L705) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayPiece )`


### DxPieceQuickSort2::RenderPickAlpha — [L708–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L708-L749)

`void DxPieceQuickSort2::RenderPickAlpha( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L712) **call_expression** `pd3dDevice->GetRenderState( D3DRS_ALPHABLENDENABLE, &dwAlphaBlendEnable )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L714) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L715) **call_expression** `pd3dDevice->SetRenderState( D3DRS_SRCBLEND, D3DBLEND_SRCALPHA )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L716) **call_expression** `pd3dDevice->SetRenderState( D3DRS_DESTBLEND, D3DBLEND_INVSRCALPHA )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L718) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_ALPHAOP, D3DTOP_DISABLE )`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L722) **assignment_expression** `sMaterial.Diffuse.b = 1.f`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L722) **assignment_expression** `sMaterial.Diffuse.g = sMaterial.Diffuse.b = 1.f`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L722) **assignment_expression** `sMaterial.Diffuse.r = sMaterial.Diffuse.g = sMaterial.Diffuse.b = 1.f`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L723) **assignment_expression** `sMaterial.Ambient.b = 1.f`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L723) **assignment_expression** `sMaterial.Ambient.g = sMaterial.Ambient.b = 1.f`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L723) **assignment_expression** `sMaterial.Ambient.r = sMaterial.Ambient.g = sMaterial.Ambient.b = 1.f`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L724) **assignment_expression** `sMaterial.Specular.a = sMaterial.Specular.r = sMaterial.Specular.g = sMaterial.Specular.b = 0.f`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L724) **assignment_expression** `sMaterial.Specular.b = 0.f`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L724) **assignment_expression** `sMaterial.Specular.g = sMaterial.Specular.b = 0.f`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L724) **assignment_expression** `sMaterial.Specular.r = sMaterial.Specular.g = sMaterial.Specular.b = 0.f`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L725) **assignment_expression** `sMaterial.Emissive.a = sMaterial.Emissive.r = sMaterial.Emissive.g = sMaterial.Emissive.b = 0.f`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L725) **assignment_expression** `sMaterial.Emissive.b = 0.f`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L725) **assignment_expression** `sMaterial.Emissive.g = sMaterial.Emissive.b = 0.f`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L725) **assignment_expression** `sMaterial.Emissive.r = sMaterial.Emissive.g = sMaterial.Emissive.b = 0.f`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L727) **binary_expression** `i>=0`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L727) **binary_expression** `m_dwPieceCount-1`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L727) **cast_expression** `(int)(m_dwPieceCount-1)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L727) **for_statement** `for( int i=(int)(m_dwPieceCount-1); i>=0; --i )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L727) **init_declarator** `i=(int)(m_dwPieceCount-1)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L727) **update_expression** `--i`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L729) **init_declarator** `* pPiece = m_pArrayPiece[i].m_pPiece`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L730) **continue_statement** `continue;`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L730) **if_statement** `if ( !pPiece )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L730) **unary_expression** `!pPiece`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L731) **continue_statement** `continue;`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L731) **if_statement** `if ( !pPiece->pReplacePiece )`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L731) **unary_expression** `!pPiece->pReplacePiece`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L734) **call_expression** `pPiece->RenderPointLight( pd3dDevice )`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L736) **assignment_expression** `sMaterial.Ambient.a = pPiece->m_fAlpha`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L736) **assignment_expression** `sMaterial.Diffuse.a = sMaterial.Ambient.a = pPiece->m_fAlpha`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L737) **call_expression** `pd3dDevice->SetMaterial( &sMaterial )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L739) **call_expression** `pPiece->pReplacePiece->Render( pd3dDevice, &pPiece->matComb, NULL, pPiece->m_fAlpha )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L740) **call_expression** `pPiece->pReplacePiece->Render_ALPHA( pd3dDevice, &pPiece->matComb, NULL, pPiece->m_fAlpha )`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L744) **assignment_expression** `sMaterial.Ambient.a = 1.f`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L744) **assignment_expression** `sMaterial.Diffuse.a = sMaterial.Ambient.a = 1.f`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L745) **call_expression** `pd3dDevice->SetMaterial( &sMaterial )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L748) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ALPHABLENDENABLE, dwAlphaBlendEnable )`


### DxPieceQuickSort2::SetArrayMaxSize — [L751–760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L751-L760)

`void DxPieceQuickSort2::SetArrayMaxSize( DWORD dwCount )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L753) **binary_expression** `dwCount > m_dwArraySize`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L753) **if_statement** `if( dwCount > m_dwArraySize )`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L755) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayPiece )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L757) **assignment_expression** `m_dwArraySize = dwCount`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L758) **assignment_expression** `m_pArrayPiece = new PIECEDISTANCE[m_dwArraySize]`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L758) **new_expression** `new PIECEDISTANCE[m_dwArraySize]`


### DxPieceQuickSort2::Reset — [L762–765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L762-L765)

`void DxPieceQuickSort2::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L764) **assignment_expression** `m_dwPieceCount = 0`


### DxPieceQuickSort2::InsertData — [L767–788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L767-L788)

`void DxPieceQuickSort2::InsertData( DXPIECEOBJ* pPiece, const D3DXVECTOR3& vFromPt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L769) **init_declarator** `fTempLength(0.f)`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L770) **init_declarator** `vDir(0.f,0.f,0.f)`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L772) **init_declarator** `* pCur = pPiece`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L773) **while_statement** `while( pCur )`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L775) **assignment_expression** `vDir = pCur->m_vCenter - vFromPt`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L775) **binary_expression** `pCur->m_vCenter - vFromPt`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L776) **assignment_expression** `fTempLength = vDir.x*vDir.x + vDir.y*vDir.y + vDir.z*vDir.z`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L776) **binary_expression** `vDir.x*vDir.x`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L776) **binary_expression** `vDir.x*vDir.x + vDir.y*vDir.y`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L776) **binary_expression** `vDir.x*vDir.x + vDir.y*vDir.y + vDir.z*vDir.z`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L776) **binary_expression** `vDir.y*vDir.y`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L776) **binary_expression** `vDir.z*vDir.z`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L778) **binary_expression** `m_dwPieceCount < m_dwArraySize`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L778) **if_statement** `if ( m_dwPieceCount < m_dwArraySize )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L780) **assignment_expression** `m_pArrayPiece[m_dwPieceCount].m_fDistance = fTempLength`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L781) **assignment_expression** `m_pArrayPiece[m_dwPieceCount].m_pPiece = pCur`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L783) **update_expression** `++m_dwPieceCount`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L786) **assignment_expression** `pCur = pCur->pPickAlphaNext`


### DxPieceQuickSort2::QuickSortProcess — [L790–793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L790-L793)

`void DxPieceQuickSort2::QuickSortProcess()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L792) **binary_expression** `m_dwPieceCount-1`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L792) **call_expression** `DxQuickSort( m_pArrayPiece, 0, m_dwPieceCount-1 )`


### DxPieceQuickSort2::DxQuickSort — [L795–857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L795-L857)

`void DxPieceQuickSort2::DxQuickSort( PIECEDISTANCE pArray[], int ilo, int ihi )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L802) **binary_expression** `ilo >= ihi`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L802) **if_statement** `if (ilo >= ihi)`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L802) **return_statement** `return;`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L805) **assignment_expression** `pivot = pArray[(ilo + ihi)/2].m_fDistance`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L805) **binary_expression** `(ilo + ihi)/2`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L805) **binary_expression** `ilo + ihi`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L808) **assignment_expression** `ieq = ulo = ilo`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L808) **assignment_expression** `ulo = ilo`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L809) **assignment_expression** `uhi = ihi`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L811) **binary_expression** `ulo <= uhi`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L811) **while_statement** `while( ulo <= uhi )`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L813) **binary_expression** `pArray[uhi].m_fDistance > pivot`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L813) **if_statement** `if( pArray[uhi].m_fDistance > pivot )`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L817) **update_expression** `uhi--`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L827) **call_expression** `Swap( pArray[uhi], pArray[ulo] )`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L830) **binary_expression** `pArray[ulo].m_fDistance < pivot`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L830) **if_statement** `if (pArray[ulo].m_fDistance < pivot)`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L836) **call_expression** `Swap( pArray[ieq], pArray[ulo] )`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L840) **update_expression** `ieq++`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L847) **update_expression** `ulo++`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L855) **binary_expression** `ieq - 1`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L855) **call_expression** `DxQuickSort( pArray, ilo, ieq - 1 )`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L856) **binary_expression** `uhi + 1`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L856) **call_expression** `DxQuickSort( pArray, uhi + 1, ihi )`


### DxPieceQuickSort2::Swap — [L860–871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L860-L871)

`void DxPieceQuickSort2::Swap( PIECEDISTANCE& pData1, PIECEDISTANCE& pData2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L863) **assignment_expression** `pTemp.m_fDistance = pData1.m_fDistance`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L864) **assignment_expression** `pTemp.m_pPiece = pData1.m_pPiece`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L866) **assignment_expression** `pData1.m_fDistance = pData2.m_fDistance`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L867) **assignment_expression** `pData1.m_pPiece = pData2.m_pPiece`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L869) **assignment_expression** `pData2.m_fDistance = pTemp.m_fDistance`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L870) **assignment_expression** `pData2.m_pPiece = pTemp.m_pPiece`


### DxReplaceContainer::DxReplaceContainer — [L878–881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L878-L881)

`DxReplaceContainer::DxReplaceContainer(void) : m_pd3dDevice(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxReplaceContainer::~DxReplaceContainer — [L883–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L883-L885)

`DxReplaceContainer::~DxReplaceContainer(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxReplaceContainer::FindPice — [L887–893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L887-L893)

`DXREPLACEPIECE* DxReplaceContainer::FindPice ( const char *szFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L889) **call_expression** `m_mapReplace.find ( string(szFile) )`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L889) **call_expression** `string(szFile)`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L889) **init_declarator** `iter = m_mapReplace.find ( string(szFile) )`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L890) **binary_expression** `iter!=m_mapReplace.end()`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L890) **call_expression** `m_mapReplace.end()`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L890) **if_statement** `if ( iter!=m_mapReplace.end() )`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L890) **return_statement** `return iter->second;`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L892) **return_statement** `return NULL;`


### DxReplaceContainer::LoadPiece — [L895–921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L895-L921)

`DXREPLACEPIECE* DxReplaceContainer::LoadPiece ( const char *szFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L897) **init_declarator** `hr=S_OK`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L898) **call_expression** `GASSERT(m_pd3dDevice)`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L901) **assignment_expression** `pPiece = FindPice ( szFile )`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L901) **call_expression** `FindPice ( szFile )`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L901) **if_statement** `if ( pPiece = FindPice ( szFile ) )`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L903) **update_expression** `pPiece->nRefCount++`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L904) **return_statement** `return pPiece;`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L907) **init_declarator** `* pNewPiece = new DXREPLACEPIECE`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L907) **new_expression** `new DXREPLACEPIECE`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L908) **assignment_expression** `hr = pNewPiece->Load ( szFile, m_pd3dDevice )`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L908) **call_expression** `pNewPiece->Load ( szFile, m_pd3dDevice )`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L909) **call_expression** `FAILED(hr)`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L909) **if_statement** `if ( FAILED(hr) )`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L911) **call_expression** `SAFE_DELETE(pNewPiece)`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L912) **return_statement** `return NULL;`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L915) **update_expression** `pNewPiece->nRefCount++`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L918) **call_expression** `m_mapReplace.insert ( std::make_pair(std::string(pNewPiece->szFileName),pNewPiece) )`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L918) **call_expression** `std::make_pair(std::string(pNewPiece->szFileName),pNewPiece)`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L918) **call_expression** `std::string(pNewPiece->szFileName)`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L920) **return_statement** `return pNewPiece;`


### DxReplaceContainer::ReleasePiece — [L923–936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L923-L936)

`void DxReplaceContainer::ReleasePiece ( char *szFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L925) **call_expression** `m_mapReplace.find ( string(szFile) )`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L925) **call_expression** `string(szFile)`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L925) **init_declarator** `iter = m_mapReplace.find ( string(szFile) )`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L926) **binary_expression** `iter==m_mapReplace.end()`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L926) **call_expression** `m_mapReplace.end()`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L926) **if_statement** `if ( iter==m_mapReplace.end() )`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L926) **return_statement** `return;`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L928) **update_expression** `iter->second->nRefCount--`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L929) **binary_expression** `iter->second->nRefCount <= 0`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L929) **if_statement** `if ( iter->second->nRefCount <= 0 )`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L931) **delete_expression** `delete iter->second`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L932) **call_expression** `m_mapReplace.erase ( iter )`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L935) **return_statement** `return;`


### DxReplaceContainer::OneTimeSceneInit — [L938–943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L938-L943)

`HRESULT DxReplaceContainer::OneTimeSceneInit ( char* szPath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L940) **call_expression** `StringCchCopy( szPiecePath, MAX_PATH, szPath )`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L942) **return_statement** `return S_OK;`


### DxReplaceContainer::InitDeviceObjects — [L945–959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp#L945-L959)

`HRESULT DxReplaceContainer::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`
