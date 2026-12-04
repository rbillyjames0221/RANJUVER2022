# RanSource/Lib_Engine/DxEffect/DxPiece.cpp — part 1

[Back to file index](DxPiece.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L2) `../DxCommon/Collision.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/Collision.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L4) `../DxCommon/DxLightMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxLightMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxLightMan.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L5) `../DxCommon/DxEnvironment.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxEnvironment.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L6) `./DxStaticMesh.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxStaticMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMesh.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L8) `./DxPieceEff.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxPieceEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceEff.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L9) `./DxPieceStaticAni.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxPieceStaticAni.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceStaticAni.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L10) `./DxPieceContainer.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxPieceContainer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceContainer.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L11) `./DxPieceTexEff.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxPieceTexEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceTexEff.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L12) `./DxPiece.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxPiece.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.h)


## Types, fields, declarations, enumerators and macros
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L16-L17) **preproc_def** `#define new DEBUG_NEW`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L26) **declaration** `BOOL g_bPICK_ALPHA = TRUE;`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L402) **declaration** `DWORD DxPieceQuickSort::m_dwArraySizeONLY = 0L;`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L403) **declaration** `DWORD DxPieceQuickSort::m_dwPieceCountONLY = 0L;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L404) **declaration** `DxPieceQuickSort::PIECEDISTANCE* DxPieceQuickSort::m_pArrayPieceONLY = NULL;`


## Conditional compilation and directives
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L15) `#ifdef _DEBUG`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L16) `#define new DEBUG_NEW`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L17) `#endif`


## Function list
- [L28–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L28-L50) `DxPiece::DxPiece() : m_vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), m_vMin(FLT_MAX,FLT_MAX,FLT_MAX), m_vStaticMax(FLT_MAX,FLT_MAX,FLT_MAX), m_vStaticMin(FLT_MAX,FLT_MAX,FLT_MAX), m_vCenter(0.f,0.f,0.f), m_fLength(1.f), m_fAlpha(1.f), m_bAplhaBlend(FALSE), m_fTime(0.f), m_fAniTime(0.f), m_ElapsedTime(0.f), m_pStaticAniFrame(NULL), m_pPieceEff(NULL), m_pAniTexEff(NULL), m_pNext(NULL), m_pTreeNext(NULL), m_pSortNext(NULL)` → [`DxPiece`](../../../symbols/ba.md#sym-bae56229717376a5c09e1e71f82ab1124eb8a345)
- [L52–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L52-L55) `DxPiece::~DxPiece()` → [`~DxPiece`](../../../symbols/5d.md#sym-5d90c1e71fccb297ff05480eaf82a610b3d7c307)
- [L57–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L57-L62) `void DxPiece::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L64–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L64-L74) `void DxPiece::FrameMove( const float fTime, const float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L76–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L76-L90) `void DxPiece::Render( const LPDIRECT3DDEVICEQ pd3dDevice )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L92–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L92-L101) `void DxPiece::RenderAlpha( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RenderAlpha`](../../../symbols/0a.md#sym-0a168ae51f3278dab9d6e83ce3eb564502658349)
- [L103–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L103-L112) `void DxPiece::RenderEff( LPDIRECT3DDEVICEQ pd3dDevice, DxStaticMesh* pStaticMesh, DxFrameMesh* pFrameMesh )` → [`RenderEff`](../../../symbols/1f.md#sym-1fc917ab95cf98e346997671d20d816dc7466429)
- [L114–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L114-L136) `void DxPiece::Render_Reflect( LPDIRECT3DDEVICEQ pd3dDevice )` → [`Render_Reflect`](../../../symbols/ca.md#sym-cad4d3f19e08e67a4e8bc9e6ba51ecf2320a8b46)
- [L138–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L138-L144) `void DxPiece::SetAABBBox()` → [`SetAABBBox`](../../../symbols/39.md#sym-39d28d496d03431957c8f862670821f0d997912d)
- [L146–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L146-L166) `BOOL DxPiece::IsCollisionLine( const D3DXVECTOR3& vStart, D3DXVECTOR3& vEnd, D3DXVECTOR3& vCollision )` → [`IsCollisionLine`](../../../symbols/c6.md#sym-c6124d954187cd00825f111325ffd883da3cff1f)
- [L168–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L168-L174) `void DxPiece::Save( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L176–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L176-L221) `void DxPiece::Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxPieceEdit* pSrc )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L223–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L223-L248) `void DxPiece::Import( LPDIRECT3DDEVICEQ pd3dDevice, DxPieceEdit* pSrc, const D3DXMATRIX& matLocal, const D3DXMATRIX& matFrame )` → [`Import`](../../../symbols/d6.md#sym-d6fbc9d2bdd580e18ed0bc5805dc26db323d6f5f)
- [L250–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L250-L272) `void DxPiece::CloneData( LPDIRECT3DDEVICEQ pd3dDevice, DxPiece* pSrc )` → [`CloneData`](../../../symbols/5e.md#sym-5ed6fd017e6d0cc4aff6142221afb592bb7ecff9)
- [L274–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L274-L277) `void DxPiece::CheckPointLight()` → [`CheckPointLight`](../../../symbols/a8.md#sym-a81a6981a1ec31d86717f52d4317971b62e68adb)
- [L279–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L279-L301) `void DxPiece::RenderPointLight( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RenderPointLight`](../../../symbols/16.md#sym-16107320f40c24f73422712d182ec89c641aa837)
- [L306–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L306-L322) `void DxPieceNode::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L324–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L324-L364) `void DxPieceNode::Save( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L366–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L366-L397) `void DxPieceNode::Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxPieceEdit* pSrc )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L406–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L406-L412) `DxPieceQuickSort::DxPieceQuickSort() : m_fElapsedTime(0.f), m_pArrayPiece(NULL), m_dwArraySize(0), m_dwPieceCount(0)` → [`DxPieceQuickSort`](../../../symbols/54.md#sym-54c7edb2cc0aa306fddaf5467a0d80c405298552)
- [L414–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L414-L423) `DxPieceQuickSort::~DxPieceQuickSort()` → [`~DxPieceQuickSort`](../../../symbols/65.md#sym-652b6bf1f1b1b504a9925d05491176d812532ff3)
- [L425–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L425-L433) `void DxPieceQuickSort::FrameMove( const float fTime, const float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L435–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L435-L441) `void DxPieceQuickSort::Render( LPDIRECT3DDEVICEQ pd3dDevice )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L443–449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L443-L449) `void DxPieceQuickSort::RenderAlpha( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RenderAlpha`](../../../symbols/0a.md#sym-0a168ae51f3278dab9d6e83ce3eb564502658349)
- [L451–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L451-L457) `void DxPieceQuickSort::RenderEff( LPDIRECT3DDEVICEQ pd3dDevice, DxStaticMesh* pStaticMesh, DxFrameMesh* pFrameMesh )` → [`RenderEff`](../../../symbols/1f.md#sym-1fc917ab95cf98e346997671d20d816dc7466429)
- [L459–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L459-L465) `void DxPieceQuickSort::FrameMoveONLY( const float fTime, const float fElapsedTime )` → [`FrameMoveONLY`](../../../symbols/44.md#sym-443b5b78976f79e1f660bbdb9ef64bfa4c360c16)
- [L467–533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L467-L533) `void DxPieceQuickSort::RenderPickAlpha( LPDIRECT3DDEVICEQ pd3dDevice, DxStaticMesh* pStaticMesh, DxFrameMesh* pFrameMesh )` → [`RenderPickAlpha`](../../../symbols/45.md#sym-45a2523644b065a38d69c48a6fe1df87b172166b)
- [L535–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L535-L552) `void DxPieceQuickSort::SetArrayMaxSize( DWORD dwCount )` → [`SetArrayMaxSize`](../../../symbols/46.md#sym-469d36a8b04fb3c2abfd8894bd86ea7ce9470284)
- [L554–557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L554-L557) `void DxPieceQuickSort::Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L559–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L559-L562) `void DxPieceQuickSort::InitPickAlpha()` → [`InitPickAlpha`](../../../symbols/5a.md#sym-5afb0480518a8b7ce0587f7f3b65fa3dc5d3c39a)
- [L564–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L564-L630) `void DxPieceQuickSort::InsertData( DxPiece* pPiece, DxPiece* pPiecePick, const D3DXVECTOR3& vFromPt, const D3DXVECTOR3& vLookatPt, const float& fLength )` → [`InsertData`](../../../symbols/55.md#sym-5574c3f186524829c44f1177cdafcecd5b618372)
- [L632–636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L632-L636) `void DxPieceQuickSort::QuickSortProcess()` → [`QuickSortProcess`](../../../symbols/30.md#sym-30acb65a5711cf2c887b095715a6ce6e8b2d2434)
- [L638–700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L638-L700) `void DxPieceQuickSort::DxQuickSort( PIECEDISTANCE pArray[], int ilo, int ihi )` → [`DxQuickSort`](../../../symbols/0e.md#sym-0e7b4f4185982cefd0910d05e02992f990d8e5fe)
- [L703–714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L703-L714) `void DxPieceQuickSort::Swap( PIECEDISTANCE& pData1, PIECEDISTANCE& pData2 )` → [`Swap`](../../../symbols/21.md#sym-210dd62a81e43d19e22018878ba665485e0526cb)
- [L721–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L721-L830) `BOOL OptimizeDivide( DxPieceNode* pTree, const D3DXVECTOR3& vMax, const D3DXVECTOR3& vMin )` → [`OptimizeDivide`](../../../symbols/9e.md#sym-9e81617b94aaf513035017ed4b0ddd711afaa4d4)
- [L832–904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L832-L904) `void MakeTreeChild( DxPieceNode* pTree )` → [`MakeTreeChild`](../../../symbols/4d.md#sym-4d61c298248fe17415bc8ebe1b06877ea5b8d0c5)
- [L906–945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L906-L945) `void MakeTree ( PDXPIECENODE& pTree, DxPiece* pPiece )` → [`MakeTree`](../../../symbols/39.md#sym-39466f701b7a75ca7125de2c0042d434a57ecd80)
- [L948–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L948-L960) `void InsertQuickSort( LPDIRECT3DDEVICEQ pd3dDevice, DxPieceNode* pTree, DxPieceQuickSort* pSort, DxPiece* pPiecePick, const CLIPVOLUME &sCV, const D3DXVECTOR3& vFromPt, const D3DXVECTOR3& vLookatPt, const float& fLength )` → [`InsertQuickSort`](../../../symbols/dd.md#sym-dd4d8c118358053b78b27073889d0b4273697149)
- [L962–975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L962-L975) `void CollisionLine( DxPieceNode* pTree, const CLIPVOLUME &sCV, const D3DXVECTOR3& vStart, D3DXVECTOR3& vEnd, D3DXVECTOR3& vCollision, BOOL& bColl )` → [`CollisionLine`](../../../symbols/63.md#sym-6387913db41330670a2b415fe155fa886ba97ce0)
- [L977–988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L977-L988) `void Render_Reflect( LPDIRECT3DDEVICEQ pd3dDevice, DxPieceNode* pTree, const CLIPVOLUME &sCV )` → [`Render_Reflect`](../../../symbols/ca.md#sym-cad4d3f19e08e67a4e8bc9e6ba51ecf2320a8b46)
- [L990–1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L990-L1007) `void Save( DxPieceNode* pNode, CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L1009–1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L1009-L1017) `void Load( LPDIRECT3DDEVICEQ pd3dDevice, PDXPIECENODE& pNode, CSerialFile& SFile, DxPieceEdit* pSrc )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)


### DxPiece::DxPiece — [L28–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L28-L50)

`DxPiece::DxPiece() : m_vMax(-FLT_MAX,-FLT_MAX,-FLT_MAX), m_vMin(FLT_MAX,FLT_MAX,FLT_MAX), m_vStaticMax(FLT_MAX,FLT_MAX,FLT_MAX), m_vStaticMin(FLT_MAX,FLT_MAX,FLT_MAX), m_vCenter(0.f,0.f,0.f), m_fLength(1.f), m_fAlpha(1.f), m_bAplhaBlend(FALSE), m_fTime(0.f), m_fAniTime(0.f), m_ElapsedTime(0.f), m_pStaticAniFrame(NULL), m_pPieceEff(NULL), m_pAniTexEff(NULL), m_pNext(NULL), m_pTreeNext(NULL), m_pSortNext(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L29) **unary_expression** `-FLT_MAX`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L47) **assignment_expression** `m_fAniTime = RANDOM_POS * 100.f * UNITANIKEY_PERSEC`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L47) **binary_expression** `RANDOM_POS * 100.f`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L47) **binary_expression** `RANDOM_POS * 100.f * UNITANIKEY_PERSEC`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L49) **call_expression** `D3DXMatrixIdentity( &m_matWorld )`


### DxPiece::~DxPiece — [L52–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L52-L55)

`DxPiece::~DxPiece()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L54) **call_expression** `CleanUp()`


### DxPiece::CleanUp — [L57–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L57-L62)

`void DxPiece::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L59) **assignment_expression** `m_pStaticAniFrame = NULL`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L60) **call_expression** `SAFE_DELETE( m_pPieceEff )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L61) **call_expression** `SAFE_DELETE( m_pAniTexEff )`


### DxPiece::FrameMove — [L64–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L64-L74)

`void DxPiece::FrameMove( const float fTime, const float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L66) **assignment_expression** `m_fTime += fElapsedTime`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L67) **assignment_expression** `m_fAniTime += fElapsedTime * UNITANIKEY_PERSEC`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L67) **binary_expression** `fElapsedTime * UNITANIKEY_PERSEC`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L68) **assignment_expression** `m_fTime = 0.f`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L68) **binary_expression** `m_fTime > 1.0e15f`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L68) **if_statement** `if( m_fTime > 1.0e15f )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L69) **assignment_expression** `m_fAniTime = 0.f`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L69) **binary_expression** `m_fAniTime > 1.0e15f`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L69) **if_statement** `if( m_fAniTime > 1.0e15f )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L71) **call_expression** `m_pStaticAniFrame->FrameMove( fElapsedTime )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L71) **if_statement** `if( m_pStaticAniFrame )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L72) **call_expression** `m_pPieceEff->FrameMove( fTime, fElapsedTime )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L72) **if_statement** `if( m_pPieceEff )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L73) **call_expression** `m_pAniTexEff->FrameMove( fElapsedTime )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L73) **if_statement** `if( m_pAniTexEff )`


### DxPiece::Render — [L76–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L76-L90)

`void DxPiece::Render( const LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L78) **if_statement** `if( !m_pStaticAniFrame )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L78) **return_statement** `return;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L78) **unary_expression** `!m_pStaticAniFrame`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L81) **call_expression** `RenderPointLight( pd3dDevice )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L84) **call_expression** `m_pAniTexEff->GetMapTexEff()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L84) **call_expression** `m_pStaticAniFrame->Render( pd3dDevice, m_matWorld, m_fAniTime, m_pAniTexEff->GetMapTexEff() )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L88) **if_statement** `if( !m_pPieceEff )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L88) **return_statement** `return;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L88) **unary_expression** `!m_pPieceEff`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L89) **call_expression** `m_pPieceEff->SetMatrix()`


### DxPiece::RenderAlpha — [L92–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L92-L101)

`void DxPiece::RenderAlpha( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L94) **if_statement** `if( !m_pStaticAniFrame )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L94) **return_statement** `return;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L94) **unary_expression** `!m_pStaticAniFrame`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L97) **call_expression** `RenderPointLight( pd3dDevice )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L100) **call_expression** `m_pAniTexEff->GetMapTexEff()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L100) **call_expression** `m_pStaticAniFrame->Render_Alpha( pd3dDevice, m_matWorld, m_pAniTexEff->GetMapTexEff() )`


### DxPiece::RenderEff — [L103–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L103-L112)

`void DxPiece::RenderEff( LPDIRECT3DDEVICEQ pd3dDevice, DxStaticMesh* pStaticMesh, DxFrameMesh* pFrameMesh )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L105) **if_statement** `if( !m_pPieceEff )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L105) **return_statement** `return;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L105) **unary_expression** `!m_pPieceEff`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L108) **call_expression** `RenderPointLight( pd3dDevice )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L111) **call_expression** `m_pPieceEff->Render( pd3dDevice, m_matWorld, pStaticMesh, pFrameMesh )`


### DxPiece::Render_Reflect — [L114–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L114-L136)

`void DxPiece::Render_Reflect( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L116) **call_expression** `DxEnvironment::GetInstance()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L116) **call_expression** `DxEnvironment::GetInstance().GetCenter()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L116) **init_declarator** `vCenter = DxEnvironment::GetInstance().GetCenter()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L117) **init_declarator** `matWorld = m_matWorld`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L118) **assignment_expression** `matWorld._42 = matWorld._42 - (vCenter.y*2.f)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L118) **binary_expression** `matWorld._42 - (vCenter.y*2.f)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L118) **binary_expression** `vCenter.y*2.f`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L119) **call_expression** `D3DXMatrixMultiply_MIRROR( matWorld )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L122) **call_expression** `RenderPointLight( pd3dDevice )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L125) **if_statement** `if( m_pStaticAniFrame )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L127) **call_expression** `m_pAniTexEff->GetMapTexEff()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L127) **call_expression** `m_pStaticAniFrame->Render( pd3dDevice, matWorld, m_fAniTime, m_pAniTexEff->GetMapTexEff() )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L128) **call_expression** `m_pAniTexEff->GetMapTexEff()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L128) **call_expression** `m_pStaticAniFrame->Render_Alpha( pd3dDevice, matWorld, m_pAniTexEff->GetMapTexEff() )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L132) **if_statement** `if( m_pPieceEff )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L134) **call_expression** `m_pPieceEff->Render( pd3dDevice, matWorld, NULL, NULL )`


### DxPiece::SetAABBBox — [L138–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L138-L144)

`void DxPiece::SetAABBBox()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L140) **call_expression** `m_pStaticAniFrame->GetAABBBox( m_vMax, m_vMin )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L142) **assignment_expression** `m_vStaticMax = m_vMax`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L143) **assignment_expression** `m_vStaticMin = m_vMin`


### DxPiece::IsCollisionLine — [L146–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L146-L166)

`BOOL DxPiece::IsCollisionLine( const D3DXVECTOR3& vStart, D3DXVECTOR3& vEnd, D3DXVECTOR3& vCollision )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L149) **call_expression** `D3DXMatrixInverse( &matInverse, NULL, &m_matWorld )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L151) **init_declarator** `vNewStart = vStart`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L152) **init_declarator** `vNewEnd = vEnd`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L153) **call_expression** `D3DXVec3TransformCoord( &vNewStart, &vStart, &matInverse )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L154) **call_expression** `D3DXVec3TransformCoord( &vNewEnd, &vEnd, &matInverse )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L156) **init_declarator** `bCollision(FALSE)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L157) **assignment_expression** `bCollision = m_pStaticAniFrame->IsCollisionLine( vNewStart, vNewEnd, vCollision )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L157) **call_expression** `m_pStaticAniFrame->IsCollisionLine( vNewStart, vNewEnd, vCollision )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L159) **if_statement** `if( bCollision )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L161) **call_expression** `D3DXVec3TransformCoord( &vEnd, &vNewEnd, &m_matWorld )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L162) **call_expression** `D3DXVec3TransformCoord( &vCollision, &vCollision, &m_matWorld )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L165) **return_statement** `return bCollision;`


### DxPiece::Save — [L168–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L168-L174)

`void DxPiece::Save( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L170) **binary_expression** `SFile << m_vMax`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L171) **binary_expression** `SFile << m_vMin`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L173) **call_expression** `SFile.WriteBuffer( &m_matWorld, sizeof(D3DXMATRIX) )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L173) **sizeof_expression** `sizeof(D3DXMATRIX)`


### DxPiece::Load — [L176–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L176-L221)

`void DxPiece::Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxPieceEdit* pSrc )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L178) **binary_expression** `SFile >> m_vMax`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L179) **binary_expression** `SFile >> m_vMin`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L181) **call_expression** `SFile.ReadBuffer( &m_matWorld, sizeof(D3DXMATRIX) )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L181) **sizeof_expression** `sizeof(D3DXMATRIX)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L184) **if_statement** `if( !pSrc )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L184) **unary_expression** `!pSrc`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L186) **assignment_expression** `m_vStaticMax = m_vMax`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L187) **assignment_expression** `m_vStaticMin = m_vMin`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L190) **call_expression** `D3DXMatrixAABBTransform( m_vStaticMax, m_vStaticMin, m_matWorld )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L191) **assignment_expression** `m_vCenter = (m_vStaticMax+m_vStaticMin)*0.5f`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L191) **binary_expression** `(m_vStaticMax+m_vStaticMin)*0.5f`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L191) **binary_expression** `m_vStaticMax+m_vStaticMin`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L192) **assignment_expression** `m_fLength = m_fLength*m_fLength`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L192) **binary_expression** `m_fLength*m_fLength`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L195) **call_expression** `CheckPointLight()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L197) **return_statement** `return;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L201) **assignment_expression** `m_vStaticMax = pSrc->GetStaticMax()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L201) **call_expression** `pSrc->GetStaticMax()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L202) **assignment_expression** `m_vStaticMin = pSrc->GetStaticMin()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L202) **call_expression** `pSrc->GetStaticMin()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L203) **assignment_expression** `m_fLength = pSrc->GetLength()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L203) **call_expression** `pSrc->GetLength()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L206) **call_expression** `D3DXMatrixAABBTransform( m_vStaticMax, m_vStaticMin, m_matWorld )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L207) **assignment_expression** `m_vCenter = (m_vStaticMax+m_vStaticMin)*0.5f`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L207) **binary_expression** `(m_vStaticMax+m_vStaticMin)*0.5f`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L207) **binary_expression** `m_vStaticMax+m_vStaticMin`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L208) **assignment_expression** `m_fLength = m_fLength*m_fLength`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L208) **binary_expression** `m_fLength*m_fLength`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L211) **call_expression** `CheckPointLight()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L214) **assignment_expression** `m_pStaticAniFrame = pSrc->m_pStaticAniFrame`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L216) **assignment_expression** `m_pPieceEff = new DxPieceEff`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L216) **new_expression** `new DxPieceEff`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L217) **call_expression** `m_pPieceEff->Clone( pd3dDevice, pSrc->m_pPieceEff )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L219) **assignment_expression** `m_pAniTexEff = new DxPieceTexEff`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L219) **new_expression** `new DxPieceTexEff`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L220) **call_expression** `m_pAniTexEff->Clone( pd3dDevice, pSrc->m_pAniTexEff )`


### DxPiece::Import — [L223–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L223-L248)

`void DxPiece::Import( LPDIRECT3DDEVICEQ pd3dDevice, DxPieceEdit* pSrc, const D3DXMATRIX& matLocal, const D3DXMATRIX& matFrame )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L225) **call_expression** `CleanUp()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L227) **assignment_expression** `m_vMax = pSrc->GetAABBMax()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L227) **call_expression** `pSrc->GetAABBMax()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L228) **assignment_expression** `m_vMin = pSrc->GetAABBMin()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L228) **call_expression** `pSrc->GetAABBMin()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L229) **assignment_expression** `m_vStaticMax = pSrc->GetStaticMax()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L229) **call_expression** `pSrc->GetStaticMax()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L230) **assignment_expression** `m_vStaticMin = pSrc->GetStaticMin()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L230) **call_expression** `pSrc->GetStaticMin()`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L231) **assignment_expression** `m_vCenter = pSrc->GetCenter()`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L231) **call_expression** `pSrc->GetCenter()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L232) **assignment_expression** `m_fLength = pSrc->GetLength()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L232) **call_expression** `pSrc->GetLength()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L233) **call_expression** `D3DXMatrixMultiply( &m_matWorld, &matLocal, &matFrame )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L234) **call_expression** `D3DXMatrixMultiply( &m_matWorld, pSrc->GetMatrixLocal(), &m_matWorld )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L234) **call_expression** `pSrc->GetMatrixLocal()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L237) **call_expression** `D3DXMatrixAABBTransform( m_vStaticMax, m_vStaticMin, m_matWorld )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L238) **assignment_expression** `m_vCenter = (m_vStaticMax+m_vStaticMin)*0.5f`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L238) **binary_expression** `(m_vStaticMax+m_vStaticMin)*0.5f`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L238) **binary_expression** `m_vStaticMax+m_vStaticMin`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L239) **assignment_expression** `m_fLength = m_fLength*m_fLength`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L239) **binary_expression** `m_fLength*m_fLength`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L241) **assignment_expression** `m_pStaticAniFrame = pSrc->m_pStaticAniFrame`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L243) **assignment_expression** `m_pPieceEff = new DxPieceEff`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L243) **new_expression** `new DxPieceEff`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L244) **call_expression** `m_pPieceEff->Clone( pd3dDevice, pSrc->m_pPieceEff )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L246) **assignment_expression** `m_pAniTexEff = new DxPieceTexEff`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L246) **new_expression** `new DxPieceTexEff`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L247) **call_expression** `m_pAniTexEff->Clone( pd3dDevice, pSrc->m_pAniTexEff )`


### DxPiece::CloneData — [L250–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L250-L272)

`void DxPiece::CloneData( LPDIRECT3DDEVICEQ pd3dDevice, DxPiece* pSrc )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L252) **call_expression** `CleanUp()`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L254) **assignment_expression** `m_vMax = pSrc->m_vMax`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L255) **assignment_expression** `m_vMin = pSrc->m_vMin`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L256) **assignment_expression** `m_vStaticMax = pSrc->m_vStaticMax`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L257) **assignment_expression** `m_vStaticMin = pSrc->m_vStaticMin`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L258) **assignment_expression** `m_vCenter = pSrc->m_vCenter`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L259) **assignment_expression** `m_fLength = pSrc->m_fLength`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L260) **assignment_expression** `m_matWorld = pSrc->m_matWorld`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L263) **call_expression** `CheckPointLight()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L265) **assignment_expression** `m_pStaticAniFrame = pSrc->m_pStaticAniFrame`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L267) **assignment_expression** `m_pPieceEff = new DxPieceEff`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L267) **new_expression** `new DxPieceEff`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L268) **call_expression** `m_pPieceEff->Clone( pd3dDevice, pSrc->m_pPieceEff )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L270) **assignment_expression** `m_pAniTexEff = new DxPieceTexEff`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L270) **new_expression** `new DxPieceTexEff`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L271) **call_expression** `m_pAniTexEff->Clone( pd3dDevice, pSrc->m_pAniTexEff )`


### DxPiece::CheckPointLight — [L274–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L274-L277)

`void DxPiece::CheckPointLight()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L276) **call_expression** `DxLightMan::GetInstance()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L276) **call_expression** `DxLightMan::GetInstance()->SetPiecePointIndex( m_vCenter, m_fLength, m_vecPointIndex )`


### DxPiece::RenderPointLight — [L279–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L279-L301)

`void DxPiece::RenderPointLight( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L284) **binary_expression** `i<2`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L284) **for_statement** `for( DWORD i=0; i<2; ++i )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L284) **init_declarator** `i=0`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L284) **update_expression** `++i`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L286) **binary_expression** `m_vecPointIndex.size() > i`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L286) **call_expression** `m_vecPointIndex.size()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L286) **if_statement** `if( m_vecPointIndex.size() > i )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L288) **call_expression** `DxLightMan::GetInstance()`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L288) **call_expression** `DxLightMan::GetInstance()->GetPointLight( m_vecPointIndex[i] )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L288) **init_declarator** `* pLight = DxLightMan::GetInstance()->GetPointLight( m_vecPointIndex[i] )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L289) **if_statement** `if( pLight )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L291) **binary_expression** `i+1`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L291) **call_expression** `pd3dDevice->SetLight( i+1, pLight )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L292) **binary_expression** `i+1`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L292) **call_expression** `pd3dDevice->LightEnable( i+1, TRUE )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L294) **continue_statement** `continue;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L299) **binary_expression** `i+1`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L299) **call_expression** `pd3dDevice->LightEnable( i+1, FALSE )`


### DxPieceNode::CleanUp — [L306–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L306-L322)

`void DxPieceNode::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L311) **init_declarator** `* pCur = m_pPiece`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L312) **while_statement** `while( pCur )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L314) **assignment_expression** `pDel = pCur`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L315) **assignment_expression** `pCur = pCur->m_pTreeNext`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L317) **call_expression** `SAFE_DELETE( pDel )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L320) **call_expression** `m_pLeftChild->CleanUp()`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L320) **if_statement** `if( m_pLeftChild )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L321) **call_expression** `m_pRightChild->CleanUp()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L321) **if_statement** `if( m_pRightChild )`


### DxPieceNode::Save — [L324–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L324-L364)

`void DxPieceNode::Save( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L326) **binary_expression** `SFile << m_vMax`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L327) **binary_expression** `SFile << m_vMin`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L330) **init_declarator** `nCount = 0`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L331) **init_declarator** `* pCur = m_pPiece`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L332) **while_statement** `while( pCur )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L334) **update_expression** `++nCount`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L335) **assignment_expression** `pCur = pCur->m_pTreeNext`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L337) **binary_expression** `SFile << nCount`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L339) **assignment_expression** `pCur = m_pPiece`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L340) **while_statement** `while( pCur )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L342) **call_expression** `pCur->Save( SFile )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L343) **assignment_expression** `pCur = pCur->m_pTreeNext`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L346) **if_statement** `if( m_pLeftChild )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L348) **binary_expression** `SFile << (BOOL)TRUE`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L348) **cast_expression** `(BOOL)TRUE`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L349) **call_expression** `m_pLeftChild->Save( SFile )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L353) **binary_expression** `SFile << (BOOL)FALSE`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L353) **cast_expression** `(BOOL)FALSE`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L355) **if_statement** `if( m_pRightChild )`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L357) **binary_expression** `SFile << (BOOL)TRUE`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L357) **cast_expression** `(BOOL)TRUE`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L358) **call_expression** `m_pRightChild->Save( SFile )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L362) **binary_expression** `SFile << (BOOL)FALSE`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L362) **cast_expression** `(BOOL)FALSE`


### DxPieceNode::Load — [L366–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L366-L397)

`void DxPieceNode::Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxPieceEdit* pSrc )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L368) **binary_expression** `SFile >> m_vMax`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L369) **binary_expression** `SFile >> m_vMin`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L371) **init_declarator** `nCount = 0`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L372) **binary_expression** `SFile >> nCount`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L373) **binary_expression** `i<nCount`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L373) **for_statement** `for( int i=0; i<nCount; ++i )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L373) **init_declarator** `i=0`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L373) **update_expression** `++i`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L375) **init_declarator** `* pNew = new DxPiece`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L375) **new_expression** `new DxPiece`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L376) **call_expression** `pNew->Load( pd3dDevice, SFile, pSrc )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L379) **assignment_expression** `pNew->m_pTreeNext = m_pPiece`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L380) **assignment_expression** `m_pPiece = pNew`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L383) **init_declarator** `bExist = FALSE`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L384) **binary_expression** `SFile >> bExist`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L385) **if_statement** `if( bExist )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L387) **assignment_expression** `m_pLeftChild = new DxPieceNode`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L387) **new_expression** `new DxPieceNode`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L388) **call_expression** `m_pLeftChild->Load( pd3dDevice, SFile, pSrc )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L391) **binary_expression** `SFile >> bExist`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L392) **if_statement** `if( bExist )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L394) **assignment_expression** `m_pRightChild = new DxPieceNode`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L394) **new_expression** `new DxPieceNode`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L395) **call_expression** `m_pRightChild->Load( pd3dDevice, SFile, pSrc )`


### DxPieceQuickSort::DxPieceQuickSort — [L406–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L406-L412)

`DxPieceQuickSort::DxPieceQuickSort() : m_fElapsedTime(0.f), m_pArrayPiece(NULL), m_dwArraySize(0), m_dwPieceCount(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxPieceQuickSort::~DxPieceQuickSort — [L414–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L414-L423)

`DxPieceQuickSort::~DxPieceQuickSort()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L416) **assignment_expression** `m_dwPieceCount = 0`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L417) **assignment_expression** `m_dwArraySize = 0`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L418) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayPiece )`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L420) **assignment_expression** `m_dwPieceCountONLY = 0`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L421) **assignment_expression** `m_dwArraySizeONLY = 0`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L422) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayPieceONLY )`


### DxPieceQuickSort::FrameMove — [L425–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L425-L433)

`void DxPieceQuickSort::FrameMove( const float fTime, const float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L427) **assignment_expression** `m_fElapsedTime = fElapsedTime`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L429) **binary_expression** `i<m_dwPieceCount`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L429) **for_statement** `for( DWORD i=0; i<m_dwPieceCount; ++i )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L429) **init_declarator** `i=0`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L429) **update_expression** `++i`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L431) **call_expression** `m_pArrayPiece[i].m_pPiece->FrameMove( fTime, fElapsedTime )`


### DxPieceQuickSort::Render — [L435–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L435-L441)

`void DxPieceQuickSort::Render( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L437) **binary_expression** `i<m_dwPieceCount`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L437) **for_statement** `for( DWORD i=0; i<m_dwPieceCount; ++i )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L437) **init_declarator** `i=0`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L437) **update_expression** `++i`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L439) **call_expression** `m_pArrayPiece[i].m_pPiece->Render( pd3dDevice )`


### DxPieceQuickSort::RenderAlpha — [L443–449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L443-L449)

`void DxPieceQuickSort::RenderAlpha( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L445) **binary_expression** `i>=0`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L445) **binary_expression** `m_dwPieceCount-1`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L445) **cast_expression** `(int)(m_dwPieceCount-1)`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L445) **for_statement** `for( int i=(int)(m_dwPieceCount-1); i>=0; --i )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L445) **init_declarator** `i=(int)(m_dwPieceCount-1)`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L445) **update_expression** `--i`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L447) **call_expression** `m_pArrayPiece[i].m_pPiece->RenderAlpha( pd3dDevice )`


### DxPieceQuickSort::RenderEff — [L451–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L451-L457)

`void DxPieceQuickSort::RenderEff( LPDIRECT3DDEVICEQ pd3dDevice, DxStaticMesh* pStaticMesh, DxFrameMesh* pFrameMesh )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L453) **binary_expression** `i>=0`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L453) **binary_expression** `m_dwPieceCount-1`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L453) **cast_expression** `(int)(m_dwPieceCount-1)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L453) **for_statement** `for( int i=(int)(m_dwPieceCount-1); i>=0; --i )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L453) **init_declarator** `i=(int)(m_dwPieceCount-1)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L453) **update_expression** `--i`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L455) **call_expression** `m_pArrayPiece[i].m_pPiece->RenderEff( pd3dDevice, pStaticMesh, pFrameMesh )`


### DxPieceQuickSort::FrameMoveONLY — [L459–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L459-L465)

`void DxPieceQuickSort::FrameMoveONLY( const float fTime, const float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L461) **binary_expression** `i<m_dwPieceCountONLY`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L461) **for_statement** `for( DWORD i=0; i<m_dwPieceCountONLY; ++i )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L461) **init_declarator** `i=0`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L461) **update_expression** `++i`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L463) **call_expression** `m_pArrayPieceONLY[i].m_pPiece->FrameMove( fTime, fElapsedTime )`


### DxPieceQuickSort::RenderPickAlpha — [L467–533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L467-L533)

`void DxPieceQuickSort::RenderPickAlpha( LPDIRECT3DDEVICEQ pd3dDevice, DxStaticMesh* pStaticMesh, DxFrameMesh* pFrameMesh )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L471) **call_expression** `pd3dDevice->GetRenderState( D3DRS_ALPHABLENDENABLE, &dwAlphaBlendEnable )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L474) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L475) **call_expression** `pd3dDevice->SetRenderState( D3DRS_SRCBLEND, D3DBLEND_SRCALPHA )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L476) **call_expression** `pd3dDevice->SetRenderState( D3DRS_DESTBLEND, D3DBLEND_INVSRCALPHA )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L478) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_ALPHAOP, D3DTOP_DISABLE )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L481) **call_expression** `D3DUtil_InitMaterial( sMaterial, 1.f, 1.f, 1.0f, 1.f )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L482) **switch_statement** `switch( DxMeshes::g_emMeshMeterial )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L484) **case_statement** `case EM_MESH_MATERIAL`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L487) **assignment_expression** `sMaterial.Diffuse.b = 1.f`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L487) **assignment_expression** `sMaterial.Diffuse.g = sMaterial.Diffuse.b = 1.f`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L487) **assignment_expression** `sMaterial.Diffuse.r = sMaterial.Diffuse.g = sMaterial.Diffuse.b = 1.f`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L488) **assignment_expression** `sMaterial.Ambient.b = 1.f`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L488) **assignment_expression** `sMaterial.Ambient.g = sMaterial.Ambient.b = 1.f`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L488) **assignment_expression** `sMaterial.Ambient.r = sMaterial.Ambient.g = sMaterial.Ambient.b = 1.f`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L489) **assignment_expression** `sMaterial.Specular.a = sMaterial.Specular.r = sMaterial.Specular.g = sMaterial.Specular.b = 0.f`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L489) **assignment_expression** `sMaterial.Specular.b = 0.f`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L489) **assignment_expression** `sMaterial.Specular.g = sMaterial.Specular.b = 0.f`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L489) **assignment_expression** `sMaterial.Specular.r = sMaterial.Specular.g = sMaterial.Specular.b = 0.f`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L490) **assignment_expression** `sMaterial.Emissive.a = sMaterial.Emissive.r = sMaterial.Emissive.g = sMaterial.Emissive.b = 0.f`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L490) **assignment_expression** `sMaterial.Emissive.b = 0.f`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L490) **assignment_expression** `sMaterial.Emissive.g = sMaterial.Emissive.b = 0.f`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L490) **assignment_expression** `sMaterial.Emissive.r = sMaterial.Emissive.g = sMaterial.Emissive.b = 0.f`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L491) **break_statement** `break;`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L492) **case_statement** `case EM_MESH_MATERIAL_RED`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L493) **assignment_expression** `sMaterial.Ambient.r = sMaterial.Diffuse.r = 1.f`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L493) **assignment_expression** `sMaterial.Diffuse.r = 1.f`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L494) **assignment_expression** `sMaterial.Ambient.g = sMaterial.Diffuse.g = DxMeshes::g_fAlpha`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L494) **assignment_expression** `sMaterial.Diffuse.g = DxMeshes::g_fAlpha`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L495) **assignment_expression** `sMaterial.Ambient.b = sMaterial.Diffuse.b = DxMeshes::g_fAlpha`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L495) **assignment_expression** `sMaterial.Diffuse.b = DxMeshes::g_fAlpha`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L496) **call_expression** `pd3dDevice->SetMaterial( &sMaterial )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L497) **break_statement** `break;`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L501) **binary_expression** `i>=0`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L501) **binary_expression** `m_dwPieceCountONLY-1`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L501) **cast_expression** `(int)(m_dwPieceCountONLY-1)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L501) **for_statement** `for( int i=(int)(m_dwPieceCountONLY-1); i>=0; --i )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L501) **init_declarator** `i=(int)(m_dwPieceCountONLY-1)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L501) **update_expression** `--i`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L503) **assignment_expression** `pPiece = m_pArrayPieceONLY[i].m_pPiece`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L505) **if_statement** `if( pPiece->m_bAplhaBlend )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L507) **assignment_expression** `sMaterial.Ambient.a = pPiece->m_fAlpha`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L507) **assignment_expression** `sMaterial.Diffuse.a = sMaterial.Ambient.a = pPiece->m_fAlpha`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L508) **call_expression** `pd3dDevice->SetMaterial( &sMaterial )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L510) **call_expression** `pPiece->Render( pd3dDevice )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L511) **call_expression** `pPiece->RenderAlpha( pd3dDevice )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L512) **call_expression** `pPiece->RenderEff( pd3dDevice, pStaticMesh, pFrameMesh )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L516) **switch_statement** `switch( DxMeshes::g_emMeshMeterial )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L518) **case_statement** `case EM_MESH_MATERIAL`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L520) **assignment_expression** `sMaterial.Ambient.a = 1.f`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L520) **assignment_expression** `sMaterial.Diffuse.a = sMaterial.Ambient.a = 1.f`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L521) **call_expression** `pd3dDevice->SetMaterial( &sMaterial )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L522) **break_statement** `break;`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L523) **case_statement** `case EM_MESH_MATERIAL_RED`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L524) **assignment_expression** `sMaterial.Ambient.r = sMaterial.Diffuse.r = 1.f`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L524) **assignment_expression** `sMaterial.Diffuse.r = 1.f`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L525) **assignment_expression** `sMaterial.Ambient.g = sMaterial.Diffuse.g = 1.f`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L525) **assignment_expression** `sMaterial.Diffuse.g = 1.f`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L526) **assignment_expression** `sMaterial.Ambient.b = sMaterial.Diffuse.b = 1.f`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L526) **assignment_expression** `sMaterial.Diffuse.b = 1.f`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L527) **call_expression** `pd3dDevice->SetMaterial( &sMaterial )`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L528) **break_statement** `break;`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L532) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ALPHABLENDENABLE, dwAlphaBlendEnable )`


### DxPieceQuickSort::SetArrayMaxSize — [L535–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L535-L552)

`void DxPieceQuickSort::SetArrayMaxSize( DWORD dwCount )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L537) **binary_expression** `dwCount > m_dwArraySize`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L537) **if_statement** `if( dwCount > m_dwArraySize )`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L539) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayPiece )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L541) **assignment_expression** `m_dwArraySize = dwCount`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L542) **assignment_expression** `m_pArrayPiece = new PIECEDISTANCE[m_dwArraySize]`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L542) **new_expression** `new PIECEDISTANCE[m_dwArraySize]`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L545) **binary_expression** `dwCount > m_dwArraySizeONLY`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L545) **if_statement** `if( dwCount > m_dwArraySizeONLY )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L547) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayPieceONLY )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L549) **assignment_expression** `m_dwArraySizeONLY = dwCount`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L550) **assignment_expression** `m_pArrayPieceONLY = new PIECEDISTANCE[m_dwArraySizeONLY]`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L550) **new_expression** `new PIECEDISTANCE[m_dwArraySizeONLY]`


### DxPieceQuickSort::Reset — [L554–557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L554-L557)

`void DxPieceQuickSort::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L556) **assignment_expression** `m_dwPieceCount = 0`


### DxPieceQuickSort::InitPickAlpha — [L559–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L559-L562)

`void DxPieceQuickSort::InitPickAlpha()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L561) **assignment_expression** `m_dwPieceCountONLY = 0`


### DxPieceQuickSort::InsertData — [L564–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L564-L630)

`void DxPieceQuickSort::InsertData( DxPiece* pPiece, DxPiece* pPiecePick, const D3DXVECTOR3& vFromPt, const D3DXVECTOR3& vLookatPt, const float& fLength )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L566) **init_declarator** `fTempLength(0.f)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L567) **init_declarator** `vDir(0.f,0.f,0.f)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L569) **init_declarator** `* pCur = pPiece`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L570) **while_statement** `while( pCur )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L572) **assignment_expression** `vDir = pCur->m_vCenter - vFromPt`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L572) **binary_expression** `pCur->m_vCenter - vFromPt`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L573) **assignment_expression** `fTempLength = vDir.x*vDir.x + vDir.y*vDir.y + vDir.z*vDir.z`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L573) **binary_expression** `vDir.x*vDir.x`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L573) **binary_expression** `vDir.x*vDir.x + vDir.y*vDir.y`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L573) **binary_expression** `vDir.x*vDir.x + vDir.y*vDir.y + vDir.z*vDir.z`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L573) **binary_expression** `vDir.y*vDir.y`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L573) **binary_expression** `vDir.z*vDir.z`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L575) **if_statement** `if( g_bPICK_ALPHA )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L577) **binary_expression** `fLength > (fTempLength - pCur->m_fLength)`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L577) **binary_expression** `fTempLength - pCur->m_fLength`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L577) **if_statement** `if( fLength > (fTempLength - pCur->m_fLength) )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L580) **call_expression** `COLLISION::IsCollisionLineToAABB( vFromPt, vLookatPt, pCur->m_vStaticMax, pCur->m_vStaticMin )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L580) **if_statement** `if ( COLLISION::IsCollisionLineToAABB( vFromPt, vLookatPt, pCur->m_vStaticMax, pCur->m_vStaticMin ) )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L582) **assignment_expression** `pCur->m_fAlpha -= m_fElapsedTime*0.6f`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L582) **binary_expression** `m_fElapsedTime*0.6f`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L582) **binary_expression** `pCur->m_fAlpha > 0.4f`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L582) **if_statement** `if( pCur->m_fAlpha > 0.4f )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L583) **assignment_expression** `pCur->m_fAlpha = 0.4f`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L585) **assignment_expression** `pCur->m_bAplhaBlend = TRUE`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L587) **if_statement** `if( pCur->m_bAplhaBlend )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L589) **binary_expression** `pCur->m_fAlpha < 1.f`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L589) **if_statement** `if( pCur->m_fAlpha < 1.f )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L591) **assignment_expression** `pCur->m_fAlpha += m_fElapsedTime*0.6f`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L591) **binary_expression** `m_fElapsedTime*0.6f`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L593) **binary_expression** `pCur->m_fAlpha > 1.f`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L593) **if_statement** `if( pCur->m_fAlpha > 1.f )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L595) **assignment_expression** `pCur->m_bAplhaBlend = FALSE`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L596) **assignment_expression** `pCur->m_fAlpha = 1.f`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L600) **if_statement** `if( pCur->m_bAplhaBlend )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L602) **binary_expression** `pCur->m_fAlpha < 1.f`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L602) **if_statement** `if( pCur->m_fAlpha < 1.f )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L604) **assignment_expression** `pCur->m_fAlpha += m_fElapsedTime*0.6f`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L604) **binary_expression** `m_fElapsedTime*0.6f`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L606) **binary_expression** `pCur->m_fAlpha > 1.f`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L606) **if_statement** `if( pCur->m_fAlpha > 1.f )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L608) **assignment_expression** `pCur->m_bAplhaBlend = FALSE`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L609) **assignment_expression** `pCur->m_fAlpha = 1.f`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L615) **if_statement** `if( pCur->m_bAplhaBlend )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L617) **assignment_expression** `m_pArrayPieceONLY[m_dwPieceCountONLY].m_fDistance = fTempLength`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L618) **assignment_expression** `m_pArrayPieceONLY[m_dwPieceCountONLY].m_pPiece = pCur`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L619) **update_expression** `++m_dwPieceCountONLY`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L623) **assignment_expression** `m_pArrayPiece[m_dwPieceCount].m_fDistance = fTempLength`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L624) **assignment_expression** `m_pArrayPiece[m_dwPieceCount].m_pPiece = pCur`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L625) **update_expression** `++m_dwPieceCount`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L628) **assignment_expression** `pCur = pCur->m_pTreeNext`


### DxPieceQuickSort::QuickSortProcess — [L632–636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L632-L636)

`void DxPieceQuickSort::QuickSortProcess()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L634) **binary_expression** `m_dwPieceCount-1`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L634) **call_expression** `DxQuickSort( m_pArrayPiece, 0, m_dwPieceCount-1 )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L635) **binary_expression** `m_dwPieceCountONLY-1`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L635) **call_expression** `DxQuickSort( m_pArrayPieceONLY, 0, m_dwPieceCountONLY-1 )`


### DxPieceQuickSort::DxQuickSort — [L638–700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L638-L700)

`void DxPieceQuickSort::DxQuickSort( PIECEDISTANCE pArray[], int ilo, int ihi )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L645) **binary_expression** `ilo >= ihi`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L645) **if_statement** `if (ilo >= ihi)`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L645) **return_statement** `return;`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L648) **assignment_expression** `pivot = pArray[(ilo + ihi)/2].m_fDistance`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L648) **binary_expression** `(ilo + ihi)/2`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L648) **binary_expression** `ilo + ihi`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L651) **assignment_expression** `ieq = ulo = ilo`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L651) **assignment_expression** `ulo = ilo`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L652) **assignment_expression** `uhi = ihi`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L654) **binary_expression** `ulo <= uhi`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L654) **while_statement** `while( ulo <= uhi )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L656) **binary_expression** `pArray[uhi].m_fDistance > pivot`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L656) **if_statement** `if( pArray[uhi].m_fDistance > pivot )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L660) **update_expression** `uhi--`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L670) **call_expression** `Swap( pArray[uhi], pArray[ulo] )`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L673) **binary_expression** `pArray[ulo].m_fDistance < pivot`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L673) **if_statement** `if (pArray[ulo].m_fDistance < pivot)`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L679) **call_expression** `Swap( pArray[ieq], pArray[ulo] )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L683) **update_expression** `ieq++`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L690) **update_expression** `ulo++`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L698) **binary_expression** `ieq - 1`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L698) **call_expression** `DxQuickSort( pArray, ilo, ieq - 1 )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L699) **binary_expression** `uhi + 1`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L699) **call_expression** `DxQuickSort( pArray, uhi + 1, ihi )`


### DxPieceQuickSort::Swap — [L703–714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L703-L714)

`void DxPieceQuickSort::Swap( PIECEDISTANCE& pData1, PIECEDISTANCE& pData2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L706) **assignment_expression** `pTemp.m_fDistance = pData1.m_fDistance`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L707) **assignment_expression** `pTemp.m_pPiece = pData1.m_pPiece`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L709) **assignment_expression** `pData1.m_fDistance = pData2.m_fDistance`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L710) **assignment_expression** `pData1.m_pPiece = pData2.m_pPiece`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L712) **assignment_expression** `pData2.m_fDistance = pTemp.m_fDistance`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L713) **assignment_expression** `pData2.m_pPiece = pTemp.m_pPiece`


### OptimizeDivide — [L721–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L721-L830)

`BOOL OptimizeDivide( DxPieceNode* pTree, const D3DXVECTOR3& vMax, const D3DXVECTOR3& vMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L723) **binary_expression** `vMax.x - vMin.x`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L723) **init_declarator** `fLengthX = vMax.x - vMin.x`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L724) **binary_expression** `vMax.y - vMin.y`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L724) **init_declarator** `fLengthY = vMax.y - vMin.y`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L725) **binary_expression** `vMax.z - vMin.z`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L725) **init_declarator** `fLengthZ = vMax.z - vMin.z`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L726) **assignment_expression** `fLengthX = fabsf(fLengthX)`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L726) **call_expression** `fabsf(fLengthX)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L727) **assignment_expression** `fLengthY = fabsf(fLengthY)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L727) **call_expression** `fabsf(fLengthY)`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L728) **assignment_expression** `fLengthZ = fabsf(fLengthZ)`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L728) **call_expression** `fabsf(fLengthZ)`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L730) **binary_expression** `(vMax.x + vMin.x)*0.5f`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L730) **binary_expression** `vMax.x + vMin.x`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L730) **init_declarator** `fHalfX = (vMax.x + vMin.x)*0.5f`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L731) **binary_expression** `(vMax.y + vMin.y)*0.5f`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L731) **binary_expression** `vMax.y + vMin.y`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L731) **init_declarator** `fHalfY = (vMax.y + vMin.y)*0.5f`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L732) **binary_expression** `(vMax.z + vMin.z)*0.5f`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L732) **binary_expression** `vMax.z + vMin.z`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L732) **init_declarator** `fHalfZ = (vMax.z + vMin.z)*0.5f`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L735) **init_declarator** `nDivide = 0`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L736) **assignment_expression** `nDivide = 1`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L736) **binary_expression** `fLengthX>=fLengthY`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L736) **binary_expression** `fLengthX>=fLengthY && fLengthX>=fLengthZ`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L736) **binary_expression** `fLengthX>=fLengthZ`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L736) **if_statement** `if( fLengthX>=fLengthY && fLengthX>=fLengthZ )`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L737) **assignment_expression** `nDivide = 2`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L737) **binary_expression** `fLengthY>=fLengthZ`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L737) **if_statement** `if( fLengthY>=fLengthZ )`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L738) **assignment_expression** `nDivide = 3`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L740) **init_declarator** `nLeft = 0`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L741) **init_declarator** `nRight = 0`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L743) **init_declarator** `* pCur = pTree->m_pPiece`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L744) **while_statement** `while( pCur )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L746) **assignment_expression** `vMaxAABB = pCur->m_vMax`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L747) **assignment_expression** `vMinAABB = pCur->m_vMin`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L748) **call_expression** `D3DXMatrixAABBTransform( vMaxAABB, vMinAABB, pCur->m_matWorld )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L750) **switch_statement** `switch( nDivide )`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L752) **case_statement** `case 1`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L753) **binary_expression** `vMinAABB.x > fHalfX`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L753) **if_statement** `if( vMinAABB.x > fHalfX )`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L753) **update_expression** `++nRight`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L754) **update_expression** `++nLeft`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L755) **break_statement** `break;`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L756) **case_statement** `case 2`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L757) **binary_expression** `vMinAABB.y > fHalfY`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L757) **if_statement** `if( vMinAABB.y > fHalfY )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L757) **update_expression** `++nRight`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L758) **update_expression** `++nLeft`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L759) **break_statement** `break;`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L760) **case_statement** `case 3`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L761) **binary_expression** `vMinAABB.z > fHalfZ`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L761) **if_statement** `if( vMinAABB.z > fHalfZ )`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L761) **update_expression** `++nRight`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L762) **update_expression** `++nLeft`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L763) **break_statement** `break;`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L766) **assignment_expression** `pCur = pCur->m_pTreeNext`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L770) **binary_expression** `!nRight \|\| !nLeft`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L770) **if_statement** `if( !nRight \|\| !nLeft )`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L770) **return_statement** `return FALSE;`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L770) **unary_expression** `!nLeft`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L770) **unary_expression** `!nRight`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L773) **assignment_expression** `pTree->m_pLeftChild = new DxPieceNode`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L773) **new_expression** `new DxPieceNode`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L774) **assignment_expression** `pTree->m_pRightChild = new DxPieceNode`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L774) **new_expression** `new DxPieceNode`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L775) **init_declarator** `* pLoop = pTree->m_pPiece`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L776) **while_statement** `while( pLoop )`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L778) **assignment_expression** `pCur = pLoop`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L779) **assignment_expression** `pLoop = pLoop->m_pTreeNext`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L781) **assignment_expression** `vMaxAABB = pCur->m_vMax`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L782) **assignment_expression** `vMinAABB = pCur->m_vMin`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L783) **call_expression** `D3DXMatrixAABBTransform( vMaxAABB, vMinAABB, pCur->m_matWorld )`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L785) **switch_statement** `switch( nDivide )`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L787) **case_statement** `case 1`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L788) **binary_expression** `vMinAABB.x > fHalfX`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L788) **if_statement** `if( vMinAABB.x > fHalfX )`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L790) **assignment_expression** `pCur->m_pTreeNext = pTree->m_pRightChild->m_pPiece`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L791) **assignment_expression** `pTree->m_pRightChild->m_pPiece = pCur`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L795) **assignment_expression** `pCur->m_pTreeNext = pTree->m_pLeftChild->m_pPiece`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L796) **assignment_expression** `pTree->m_pLeftChild->m_pPiece = pCur`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L798) **break_statement** `break;`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L799) **case_statement** `case 2`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L800) **binary_expression** `vMinAABB.y > fHalfY`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L800) **if_statement** `if( vMinAABB.y > fHalfY )`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L802) **assignment_expression** `pCur->m_pTreeNext = pTree->m_pRightChild->m_pPiece`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L803) **assignment_expression** `pTree->m_pRightChild->m_pPiece = pCur`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L807) **assignment_expression** `pCur->m_pTreeNext = pTree->m_pLeftChild->m_pPiece`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L808) **assignment_expression** `pTree->m_pLeftChild->m_pPiece = pCur`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L810) **break_statement** `break;`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L811) **case_statement** `case 3`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L812) **binary_expression** `vMinAABB.z > fHalfZ`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L812) **if_statement** `if( vMinAABB.z > fHalfZ )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L814) **assignment_expression** `pCur->m_pTreeNext = pTree->m_pRightChild->m_pPiece`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L815) **assignment_expression** `pTree->m_pRightChild->m_pPiece = pCur`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L819) **assignment_expression** `pCur->m_pTreeNext = pTree->m_pLeftChild->m_pPiece`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L820) **assignment_expression** `pTree->m_pLeftChild->m_pPiece = pCur`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L822) **break_statement** `break;`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L827) **assignment_expression** `pTree->m_pPiece = NULL`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L829) **return_statement** `return TRUE;`


### MakeTreeChild — [L832–904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L832-L904)

`void MakeTreeChild( DxPieceNode* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L835) **call_expression** `OptimizeDivide( pTree, pTree->m_vMax, pTree->m_vMin )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L835) **if_statement** `if( !OptimizeDivide( pTree, pTree->m_vMax, pTree->m_vMin ) )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L835) **return_statement** `return;`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L835) **unary_expression** `!OptimizeDivide( pTree, pTree->m_vMax, pTree->m_vMin )`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L838) **init_declarator** `* pCur = NULL`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L846) **assignment_expression** `vMaxAABB = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L846) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L846) **unary_expression** `-FLT_MAX`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L847) **assignment_expression** `vMinAABB = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L847) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L848) **assignment_expression** `pCur = pTree->m_pLeftChild->m_pPiece`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L849) **while_statement** `while( pCur )`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L851) **assignment_expression** `vMax = pCur->m_vMax`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L852) **assignment_expression** `vMin = pCur->m_vMin`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L853) **call_expression** `D3DXMatrixAABBTransform( vMax, vMin, pCur->m_matWorld )`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L856) **assignment_expression** `vMaxAABB.x = vMax.x`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L856) **binary_expression** `vMaxAABB.x < vMax.x`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L856) **if_statement** `if( vMaxAABB.x < vMax.x )`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L857) **assignment_expression** `vMaxAABB.y = vMax.y`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L857) **binary_expression** `vMaxAABB.y < vMax.y`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L857) **if_statement** `if( vMaxAABB.y < vMax.y )`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L858) **assignment_expression** `vMaxAABB.z = vMax.z`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L858) **binary_expression** `vMaxAABB.z < vMax.z`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L858) **if_statement** `if( vMaxAABB.z < vMax.z )`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L860) **assignment_expression** `vMinAABB.x = vMin.x`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L860) **binary_expression** `vMinAABB.x > vMin.x`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L860) **if_statement** `if( vMinAABB.x > vMin.x )`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L861) **assignment_expression** `vMinAABB.y = vMin.y`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L861) **binary_expression** `vMinAABB.y > vMin.y`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L861) **if_statement** `if( vMinAABB.y > vMin.y )`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L862) **assignment_expression** `vMinAABB.z = vMin.z`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L862) **binary_expression** `vMinAABB.z > vMin.z`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L862) **if_statement** `if( vMinAABB.z > vMin.z )`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L864) **assignment_expression** `pCur = pCur->m_pTreeNext`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L867) **assignment_expression** `vMaxAABB += D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L867) **call_expression** `D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L868) **assignment_expression** `vMinAABB -= D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L868) **call_expression** `D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L870) **assignment_expression** `pTree->m_pLeftChild->m_vMax = vMaxAABB`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L871) **assignment_expression** `pTree->m_pLeftChild->m_vMin = vMinAABB`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L873) **call_expression** `MakeTreeChild( pTree->m_pLeftChild )`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L876) **assignment_expression** `vMaxAABB = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L876) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L876) **unary_expression** `-FLT_MAX`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L877) **assignment_expression** `vMinAABB = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L877) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L878) **assignment_expression** `pCur = pTree->m_pRightChild->m_pPiece`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L879) **while_statement** `while( pCur )`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L881) **assignment_expression** `vMax = pCur->m_vMax`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L882) **assignment_expression** `vMin = pCur->m_vMin`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L883) **call_expression** `D3DXMatrixAABBTransform( vMax, vMin, pCur->m_matWorld )`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L885) **assignment_expression** `vMaxAABB.x = vMax.x`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L885) **binary_expression** `vMaxAABB.x < vMax.x`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L885) **if_statement** `if( vMaxAABB.x < vMax.x )`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L886) **assignment_expression** `vMaxAABB.y = vMax.y`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L886) **binary_expression** `vMaxAABB.y < vMax.y`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L886) **if_statement** `if( vMaxAABB.y < vMax.y )`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L887) **assignment_expression** `vMaxAABB.z = vMax.z`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L887) **binary_expression** `vMaxAABB.z < vMax.z`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L887) **if_statement** `if( vMaxAABB.z < vMax.z )`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L889) **assignment_expression** `vMinAABB.x = vMin.x`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L889) **binary_expression** `vMinAABB.x > vMin.x`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L889) **if_statement** `if( vMinAABB.x > vMin.x )`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L890) **assignment_expression** `vMinAABB.y = vMin.y`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L890) **binary_expression** `vMinAABB.y > vMin.y`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L890) **if_statement** `if( vMinAABB.y > vMin.y )`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L891) **assignment_expression** `vMinAABB.z = vMin.z`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L891) **binary_expression** `vMinAABB.z > vMin.z`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L891) **if_statement** `if( vMinAABB.z > vMin.z )`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L894) **assignment_expression** `pCur = pCur->m_pTreeNext`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L897) **assignment_expression** `vMaxAABB += D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L897) **call_expression** `D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L898) **assignment_expression** `vMinAABB -= D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L898) **call_expression** `D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L900) **assignment_expression** `pTree->m_pRightChild->m_vMax = vMaxAABB`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L901) **assignment_expression** `pTree->m_pRightChild->m_vMin = vMinAABB`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L903) **call_expression** `MakeTreeChild( pTree->m_pRightChild )`


### MakeTree — [L906–945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L906-L945)

`void MakeTree ( PDXPIECENODE& pTree, DxPiece* pPiece )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L910) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L910) **init_declarator** `vMaxAABB = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L910) **unary_expression** `-FLT_MAX`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L911) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L911) **init_declarator** `vMinAABB = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L914) **init_declarator** `* pCur = pPiece`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L915) **while_statement** `while( pCur )`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L917) **assignment_expression** `vMax = pCur->m_vMax`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L918) **assignment_expression** `vMin = pCur->m_vMin`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L919) **call_expression** `D3DXMatrixAABBTransform( vMax, vMin, pCur->m_matWorld )`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L921) **assignment_expression** `vMaxAABB.x = vMax.x`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L921) **binary_expression** `vMaxAABB.x < vMax.x`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L921) **if_statement** `if( vMaxAABB.x < vMax.x )`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L922) **assignment_expression** `vMaxAABB.y = vMax.y`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L922) **binary_expression** `vMaxAABB.y < vMax.y`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L922) **if_statement** `if( vMaxAABB.y < vMax.y )`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L923) **assignment_expression** `vMaxAABB.z = vMax.z`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L923) **binary_expression** `vMaxAABB.z < vMax.z`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L923) **if_statement** `if( vMaxAABB.z < vMax.z )`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L925) **assignment_expression** `vMinAABB.x = vMin.x`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L925) **binary_expression** `vMinAABB.x > vMin.x`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L925) **if_statement** `if( vMinAABB.x > vMin.x )`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L926) **assignment_expression** `vMinAABB.y = vMin.y`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L926) **binary_expression** `vMinAABB.y > vMin.y`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L926) **if_statement** `if( vMinAABB.y > vMin.y )`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L927) **assignment_expression** `vMinAABB.z = vMin.z`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L927) **binary_expression** `vMinAABB.z > vMin.z`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L927) **if_statement** `if( vMinAABB.z > vMin.z )`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L929) **assignment_expression** `pCur->m_pTreeNext = pCur->m_pNext`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L930) **assignment_expression** `pCur = pCur->m_pTreeNext`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L934) **assignment_expression** `vMaxAABB += D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L934) **call_expression** `D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L935) **assignment_expression** `vMinAABB -= D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L935) **call_expression** `D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L937) **assignment_expression** `pTree = new DxPieceNode`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L937) **new_expression** `new DxPieceNode`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L938) **assignment_expression** `pTree->m_vMax = vMaxAABB`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L939) **assignment_expression** `pTree->m_vMin = vMinAABB`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L940) **assignment_expression** `pTree->m_pPiece = pPiece`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L942) **call_expression** `MakeTreeChild( pTree )`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L944) **assignment_expression** `pPiece = NULL`


### InsertQuickSort — [L948–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L948-L960)

`void InsertQuickSort( LPDIRECT3DDEVICEQ pd3dDevice, DxPieceNode* pTree, DxPieceQuickSort* pSort, DxPiece* pPiecePick, const CLIPVOLUME &sCV, const D3DXVECTOR3& vFromPt, const D3DXVECTOR3& vLookatPt, const float& fLength )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L951) **call_expression** `COLLISION::IsCollisionVolume( sCV, pTree->m_vMax, pTree->m_vMin )`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L951) **if_statement** `if ( !COLLISION::IsCollisionVolume( sCV, pTree->m_vMax, pTree->m_vMin ) )`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L951) **return_statement** `return;`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L951) **unary_expression** `!COLLISION::IsCollisionVolume( sCV, pTree->m_vMax, pTree->m_vMin )`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L953) **if_statement** `if( pTree->m_pPiece )`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L955) **call_expression** `pSort->InsertData( pTree->m_pPiece, pPiecePick, vFromPt, vLookatPt, fLength )`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L958) **call_expression** `InsertQuickSort( pd3dDevice, pTree->m_pLeftChild, pSort, pPiecePick, sCV, vFromPt, vLookatPt, fLength )`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L958) **if_statement** `if( pTree->m_pLeftChild )`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L959) **call_expression** `InsertQuickSort( pd3dDevice, pTree->m_pRightChild, pSort, pPiecePick, sCV, vFromPt, vLookatPt, fLength )`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L959) **if_statement** `if( pTree->m_pRightChild )`


### CollisionLine — [L962–975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L962-L975)

`void CollisionLine( DxPieceNode* pTree, const CLIPVOLUME &sCV, const D3DXVECTOR3& vStart, D3DXVECTOR3& vEnd, D3DXVECTOR3& vCollision, BOOL& bColl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L964) **call_expression** `COLLISION::IsCollisionVolume( sCV, pTree->m_vMax, pTree->m_vMin )`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L964) **if_statement** `if ( !COLLISION::IsCollisionVolume( sCV, pTree->m_vMax, pTree->m_vMin ) )`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L964) **return_statement** `return;`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L964) **unary_expression** `!COLLISION::IsCollisionVolume( sCV, pTree->m_vMax, pTree->m_vMin )`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L966) **init_declarator** `* pCur = pTree->m_pPiece`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L967) **while_statement** `while( pCur )`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L969) **assignment_expression** `bColl = TRUE`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L969) **call_expression** `pCur->IsCollisionLine( vStart, vEnd, vCollision )`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L969) **if_statement** `if( pCur->IsCollisionLine( vStart, vEnd, vCollision ) )`
- [L970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L970) **assignment_expression** `pCur = pCur->m_pTreeNext`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L973) **call_expression** `CollisionLine( pTree->m_pLeftChild, sCV, vStart, vEnd, vCollision, bColl )`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L973) **if_statement** `if( pTree->m_pLeftChild )`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L974) **call_expression** `CollisionLine( pTree->m_pRightChild, sCV, vStart, vEnd, vCollision, bColl )`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L974) **if_statement** `if( pTree->m_pRightChild )`


### Render_Reflect — [L977–988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L977-L988)

`void Render_Reflect( LPDIRECT3DDEVICEQ pd3dDevice, DxPieceNode* pTree, const CLIPVOLUME &sCV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L979) **call_expression** `COLLISION::IsCollisionVolume( sCV, pTree->m_vMax, pTree->m_vMin )`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L979) **if_statement** `if ( !COLLISION::IsCollisionVolume( sCV, pTree->m_vMax, pTree->m_vMin ) )`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L979) **return_statement** `return;`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L979) **unary_expression** `!COLLISION::IsCollisionVolume( sCV, pTree->m_vMax, pTree->m_vMin )`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L981) **if_statement** `if( pTree->m_pPiece )`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L983) **call_expression** `pTree->m_pPiece->Render_Reflect( pd3dDevice )`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L986) **call_expression** `Render_Reflect( pd3dDevice, pTree->m_pLeftChild, sCV )`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L986) **if_statement** `if( pTree->m_pLeftChild )`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L987) **call_expression** `Render_Reflect( pd3dDevice, pTree->m_pRightChild, sCV )`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp#L987) **if_statement** `if( pTree->m_pRightChild )`
