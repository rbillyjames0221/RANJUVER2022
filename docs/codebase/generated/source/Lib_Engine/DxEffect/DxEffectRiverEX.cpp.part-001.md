# RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp — part 1

[Back to file index](DxEffectRiverEX.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L8) `../DxEffect/DxLoadShader.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxLoadShader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxLoadShader.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L10) `../DxCommon/TextureManager.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/TextureManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/TextureManager.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L11) `../Meshs/DxFrameMesh.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxFrameMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L12) `../DxEffect/DxEffectDefine.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectDefine.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L13) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L15) `../DxCommon/Collision.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/Collision.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L16) `../DxEffect/DxEffectMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L18) `../DxCommon/DxShadowMap.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxShadowMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxShadowMap.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L19) `../DxCommon/DxEnvironment.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxEnvironment.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L20) `../DxCommon/DxCubeMap.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxCubeMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCubeMap.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L21) `../DxCommon/DxSkyMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxSkyMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyMan.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L22) `../DxCommon/DxViewPort.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L24) `../DxCommon/NsOptimizeMesh.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/NsOptimizeMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOptimizeMesh.h)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L26) `./DxEffectRiver.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectRiver.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiver.h)


## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L30-L31) **preproc_def** `#define new DEBUG_NEW`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L537) **declaration** `float DISMAX = 1500.f;`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L538) **declaration** `DWORD FACEMAX = 2000;`


## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L29) `#ifdef _DEBUG`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L30) `#define new DEBUG_NEW`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L31) `#endif`


## Function list
- [L36–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L36-L44) `void DxWaterTree::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L46–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L46-L71) `void DxWaterTree::CreateSampleMesh ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`CreateSampleMesh`](../../../symbols/bd.md#sym-bd8abe19096ecd0ded457a1fc9d4704099e22cec)
- [L73–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L73-L109) `void DxWaterTree::CreateVBIB ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`CreateVBIB`](../../../symbols/b8.md#sym-b80bbcf985734a0cb47e7e31044f776e035ec0dc)
- [L111–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L111-L134) `void DxWaterTree::CreateVB_TexUV ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3* pPos )` → [`CreateVB_TexUV`](../../../symbols/7f.md#sym-7f108fd7bcda1e5d9dd1ff7a1036b12d72207a6e)
- [L136–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L136-L175) `void DxWaterTree::CloneData ( LPDIRECT3DDEVICEQ pd3dDevice, DxWaterTree* pSrc )` → [`CloneData`](../../../symbols/5e.md#sym-5ed6fd017e6d0cc4aff6142221afb592bb7ecff9)
- [L177–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L177-L192) `void DxWaterTree::FrameMove ( const DWORD& dwColor, const float& fScale, const D3DXVECTOR2& vAddTex1 )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L194–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L194-L210) `void DxWaterTree::FrameMove ( const DWORD& dwColor, const float& fScale, const D3DXVECTOR2& vAddTex1, const D3DXVECTOR2& vAddTex2 )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L212–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L212-L220) `void DxWaterTree::Render ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L222–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L222-L247) `void DxWaterTree::Save ( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L249–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L249-L266) `void DxWaterTree::Load ( CSerialFile& SFile )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L268–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L268-L291) `void DxWaterTree::DynamicLoad ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile )` → [`DynamicLoad`](../../../symbols/51.md#sym-51187fe337aaaccad06f0c4d98811171f411fe90)
- [L296–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L296-L299) `DxWaterAABB::DxWaterAABB() : m_pTree(NULL)` → [`DxWaterAABB`](../../../symbols/7b.md#sym-7b577fcd517146d9ff60efd0332aec5a3a7b2ce7)
- [L301–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L301-L304) `DxWaterAABB::~DxWaterAABB()` → [`~DxWaterAABB`](../../../symbols/23.md#sym-2397daf432b12f0cddbea1682804b996ea88119b)
- [L306–309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L306-L309) `void DxWaterAABB::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L311–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L311-L342) `void DxWaterAABB::Create ( LPDIRECT3DDEVICEQ pd3dDevice, BYTE* pVert, WORD* pIndex, DWORD dwFace, D3DXMATRIX& matWorld, const DWORD dwFVF )` → [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L344–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L344-L349) `void DxWaterAABB::CloneTree ( LPDIRECT3DDEVICEQ pd3dDevice, DxWaterTree* pTree )` → [`CloneTree`](../../../symbols/ce.md#sym-ce3f081760102b24f22172ced3a5fb5eec3fb8dc)
- [L351–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L351-L366) `void DxWaterAABB::CloneTree ( LPDIRECT3DDEVICEQ pd3dDevice, PDXWATERTREE& pSrc, DxWaterTree* pDest )` → [`CloneTree`](../../../symbols/ce.md#sym-ce3f081760102b24f22172ced3a5fb5eec3fb8dc)
- [L368–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L368-L372) `void DxWaterAABB::Render ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, const BOOL bDynamicLoad, const DWORD& dwColor, const float& fScale, const D3DXVECTOR2& vAddTex1, const D3DXVECTOR2& vAddTex2 )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L374–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L374-L400) `void DxWaterAABB::Render ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, DxWaterTree* pTree, const BOOL bDynamicLoad, const DWORD& dwColor, const float& fScale, const D3DXVECTOR2& vAddTex1, const D3DXVECTOR2& vAddTex2 )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L402–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L402-L406) `void DxWaterAABB::Render ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, const BOOL bDynamicLoad, const DWORD& dwColor, const float& fScale, const D3DXVECTOR2& vAddTex1 )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L408–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L408-L434) `void DxWaterAABB::Render ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, DxWaterTree* pTree, const BOOL bDynamicLoad, const DWORD& dwColor, const float& fScale, const D3DXVECTOR2& vAddTex1 )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L436–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L436-L439) `void DxWaterAABB::Save ( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L441–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L441-L456) `void DxWaterAABB::Save ( CSerialFile& SFile, DxWaterTree* pTree )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L458–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L458-L461) `void DxWaterAABB::Load ( CSerialFile& SFile )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L463–480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L463-L480) `void DxWaterAABB::Load ( CSerialFile& SFile, PDXWATERTREE& pTree )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L482–485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L482-L485) `void DxWaterAABB::DynamicLoad ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, const CLIPVOLUME &sCV )` → [`DynamicLoad`](../../../symbols/51.md#sym-51187fe337aaaccad06f0c4d98811171f411fe90)
- [L487–497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L487-L497) `void DxWaterAABB::DynamicLoad ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, const CLIPVOLUME &sCV, DxWaterTree* pTree )` → [`DynamicLoad`](../../../symbols/51.md#sym-51187fe337aaaccad06f0c4d98811171f411fe90)
- [L504–513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L504-L513) `BOOL IsFaceFront ( D3DXVECTOR3* pSrc, const D3DXPLANE& sPlane )` → [`IsFaceFront`](../../../symbols/a9.md#sym-a9f8172391642c3740d33e979d81ca35c92c78cd)
- [L515–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L515-L535) `void DivideFace ( D3DXVECTOR3* pSrc, D3DXVECTOR3* pLeft, D3DXVECTOR3* pRight, DWORD dwFace, DWORD& dwLeft, DWORD& dwRight, const D3DXPLANE& sPlane )` → [`DivideFace`](../../../symbols/34.md#sym-3467865afbe0e3a0bf3c5c9f866a1fc42e9df261)
- [L540–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L540-L656) `void MakeOctree ( PDXWATERTREE& pTree )` → [`MakeOctree`](../../../symbols/a2.md#sym-a208b78f8618ea9cb119fddcfccef928a0f096e7)
- [L658–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L658-L684) `void DivideMesh ( PDXWATERTREE& pTree, D3DXVECTOR3* pVertex, DWORD dwFace )` → [`DivideMesh`](../../../symbols/2a.md#sym-2a5209811e9c40f01c19da40b09bda76b09a3c78)
- [L689–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L689-L697) `void MakeMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxWaterTree* pTree )` → [`MakeMesh`](../../../symbols/7a.md#sym-7a64eb3ef5b783d405807cd6280bae7e4e73763f)
- [L702–714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L702-L714) `void MakeOptimizeMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxWaterTree* pTree )` → [`MakeOptimizeMesh`](../../../symbols/d7.md#sym-d7f7863d9388468064c4c6e58f0024c98c6b0a16)
- [L717–729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L717-L729) `void MakeVBIB ( LPDIRECT3DDEVICEQ pd3dDevice, DxWaterTree* pTree )` → [`MakeVBIB`](../../../symbols/22.md#sym-22faf854df47f6d11fda929b6c9153fc9db1fd2d)


### DxWaterTree::CleanUp — [L36–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L36-L44)

`void DxWaterTree::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L38) **call_expression** `SAFE_RELEASE ( m_pOcMesh )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L40) **call_expression** `SAFE_DELETE_ARRAY ( m_pPosSRC )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L41) **call_expression** `SAFE_DELETE_ARRAY ( m_pTexUV )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L42) **call_expression** `SAFE_RELEASE ( m_pVB )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L43) **call_expression** `SAFE_RELEASE ( m_pIB )`


### DxWaterTree::CreateSampleMesh — [L46–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L46-L71)

`void DxWaterTree::CreateSampleMesh ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L48) **if_statement** `if ( !m_pPosSRC )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L48) **return_statement** `return;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L48) **unary_expression** `!m_pPosSRC`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L50) **call_expression** `SAFE_RELEASE ( m_pOcMesh )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L51) **binary_expression** `m_dwFaceNUM*3`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L51) **call_expression** `D3DXCreateMeshFVF ( m_dwFaceNUM, m_dwFaceNUM*3, D3DXMESH_MANAGED, D3DFVF_XYZ, pd3dDevice, &m_pOcMesh )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L52) **if_statement** `if ( !m_pOcMesh )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L52) **return_statement** `return;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L52) **unary_expression** `!m_pOcMesh`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L55) **call_expression** `m_pOcMesh->LockVertexBuffer ( 0L, (VOID**)&pVertices )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L55) **cast_expression** `(VOID**)&pVertices`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L56) **binary_expression** `i<m_dwFaceNUM*3`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L56) **binary_expression** `m_dwFaceNUM*3`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L56) **for_statement** `for ( DWORD i=0; i<m_dwFaceNUM*3; ++i )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L56) **init_declarator** `i=0`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L56) **update_expression** `++i`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L58) **assignment_expression** `pVertices[i] = m_pPosSRC[i]`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L60) **call_expression** `m_pOcMesh->UnlockVertexBuffer()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L63) **call_expression** `m_pOcMesh->LockIndexBuffer ( 0L, (VOID**)&pIndices )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L63) **cast_expression** `(VOID**)&pIndices`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L64) **binary_expression** `i<m_dwFaceNUM*3`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L64) **binary_expression** `m_dwFaceNUM*3`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L64) **for_statement** `for ( DWORD i=0; i<m_dwFaceNUM*3; ++i )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L64) **init_declarator** `i=0`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L64) **update_expression** `++i`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L66) **assignment_expression** `pIndices[i] = (WORD)i`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L66) **cast_expression** `(WORD)i`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L68) **call_expression** `m_pOcMesh->UnlockIndexBuffer()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L70) **call_expression** `SAFE_DELETE_ARRAY ( m_pPosSRC )`


### DxWaterTree::CreateVBIB — [L73–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L73-L109)

`void DxWaterTree::CreateVBIB ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L75) **assignment_expression** `m_dwVertNUM = m_pOcMesh->GetNumVertices()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L75) **call_expression** `m_pOcMesh->GetNumVertices()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L76) **assignment_expression** `m_dwFaceNUM = m_pOcMesh->GetNumFaces()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L76) **call_expression** `m_pOcMesh->GetNumFaces()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L79) **call_expression** `SAFE_DELETE_ARRAY ( m_pPosSRC )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L80) **assignment_expression** `m_pPosSRC = new D3DXVECTOR3[m_dwVertNUM]`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L80) **new_expression** `new D3DXVECTOR3[m_dwVertNUM]`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L82) **call_expression** `m_pOcMesh->LockVertexBuffer ( 0L, (VOID**)&pVertSRC )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L82) **cast_expression** `(VOID**)&pVertSRC`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L83) **binary_expression** `i<m_dwVertNUM`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L83) **for_statement** `for ( DWORD i=0; i<m_dwVertNUM; ++i )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L83) **init_declarator** `i=0`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L83) **update_expression** `++i`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L85) **assignment_expression** `m_pPosSRC[i] = pVertSRC[i]`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L87) **call_expression** `m_pOcMesh->UnlockVertexBuffer ()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L90) **call_expression** `CreateVB_TexUV ( pd3dDevice, m_pPosSRC )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L93) **call_expression** `SAFE_RELEASE ( m_pIB )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L94) **binary_expression** `sizeof(WORD)*m_dwFaceNUM`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L94) **binary_expression** `sizeof(WORD)*m_dwFaceNUM*3`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L94) **call_expression** `pd3dDevice->CreateIndexBuffer ( sizeof(WORD)*m_dwFaceNUM*3, 0L, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L94) **sizeof_expression** `sizeof(WORD)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L99) **call_expression** `m_pIB->Lock ( 0, 0, (VOID**)&pIndexDEST, 0L )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L99) **cast_expression** `(VOID**)&pIndexDEST`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L100) **call_expression** `m_pOcMesh->LockIndexBuffer ( 0L, (VOID**)&pIndexSRC )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L100) **cast_expression** `(VOID**)&pIndexSRC`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L101) **binary_expression** `i<m_dwFaceNUM*3`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L101) **binary_expression** `m_dwFaceNUM*3`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L101) **for_statement** `for ( DWORD i=0; i<m_dwFaceNUM*3; ++i )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L101) **init_declarator** `i=0`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L101) **update_expression** `++i`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L103) **assignment_expression** `pIndexDEST[i] = pIndexSRC[i]`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L105) **call_expression** `m_pOcMesh->UnlockIndexBuffer ()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L106) **call_expression** `m_pIB->Unlock ()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L108) **call_expression** `SAFE_RELEASE ( m_pOcMesh )`


### DxWaterTree::CreateVB_TexUV — [L111–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L111-L134)

`void DxWaterTree::CreateVB_TexUV ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3* pPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L113) **call_expression** `SAFE_RELEASE ( m_pVB )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L114) **binary_expression** `D3DUSAGE_DYNAMIC\|D3DUSAGE_WRITEONLY`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L114) **binary_expression** `sizeof(D3DWATERVERTEX)*m_dwVertNUM`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L114) **call_expression** `pd3dDevice->CreateVertexBuffer ( sizeof(D3DWATERVERTEX)*m_dwVertNUM, D3DUSAGE_DYNAMIC\|D3DUSAGE_WRITEONLY, D3DWATERVERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pVB, NULL )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L114) **sizeof_expression** `sizeof(D3DWATERVERTEX)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L116) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pVert, D3DLOCK_DISCARD )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L116) **cast_expression** `(VOID**)&pVert`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L117) **binary_expression** `i<m_dwVertNUM`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L117) **for_statement** `for ( DWORD i=0; i<m_dwVertNUM; ++i )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L117) **init_declarator** `i=0`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L117) **update_expression** `++i`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L119) **assignment_expression** `pVert[i].vPos = pPos[i]`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L120) **assignment_expression** `pVert[i].vColor = 0xffffffff`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L121) **assignment_expression** `pVert[i].vTex1 = D3DXVECTOR2( 0.f, 0.f )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L121) **call_expression** `D3DXVECTOR2( 0.f, 0.f )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L122) **assignment_expression** `pVert[i].vTex2 = D3DXVECTOR2( 0.f, 0.f )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L122) **call_expression** `D3DXVECTOR2( 0.f, 0.f )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L124) **call_expression** `m_pVB->Unlock ()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L127) **call_expression** `SAFE_DELETE_ARRAY ( m_pTexUV )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L128) **assignment_expression** `m_pTexUV = new D3DXVECTOR2[m_dwVertNUM]`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L128) **new_expression** `new D3DXVECTOR2[m_dwVertNUM]`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L129) **binary_expression** `i<m_dwVertNUM`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L129) **for_statement** `for ( DWORD i=0; i<m_dwVertNUM; ++i )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L129) **init_declarator** `i=0`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L129) **update_expression** `++i`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L131) **assignment_expression** `m_pTexUV[i].x = pPos[i].x - m_vMin.x`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L131) **binary_expression** `pPos[i].x - m_vMin.x`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L132) **assignment_expression** `m_pTexUV[i].y = pPos[i].z - m_vMin.z`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L132) **binary_expression** `pPos[i].z - m_vMin.z`


### DxWaterTree::CloneData — [L136–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L136-L175)

`void DxWaterTree::CloneData ( LPDIRECT3DDEVICEQ pd3dDevice, DxWaterTree* pSrc )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L138) **call_expression** `CleanUp()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L140) **assignment_expression** `m_vMin = pSrc->m_vMin`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L141) **assignment_expression** `m_vMax = pSrc->m_vMax`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L143) **assignment_expression** `m_fDisX = pSrc->m_fDisX`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L144) **assignment_expression** `m_fDisY = pSrc->m_fDisY`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L145) **assignment_expression** `m_fDisZ = pSrc->m_fDisZ`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L147) **assignment_expression** `m_dwVertNUM = pSrc->m_dwVertNUM`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L148) **assignment_expression** `m_dwFaceNUM = pSrc->m_dwFaceNUM`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L150) **binary_expression** `m_dwVertNUM && m_dwFaceNUM`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L150) **if_statement** `if ( m_dwVertNUM && m_dwFaceNUM )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L153) **call_expression** `SAFE_DELETE_ARRAY ( m_pPosSRC )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L154) **assignment_expression** `m_pPosSRC = new D3DXVECTOR3[m_dwVertNUM]`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L154) **new_expression** `new D3DXVECTOR3[m_dwVertNUM]`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L155) **binary_expression** `sizeof(D3DXVECTOR3)*m_dwVertNUM`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L155) **call_expression** `memcpy ( m_pPosSRC, pSrc->m_pPosSRC, sizeof(D3DXVECTOR3)*m_dwVertNUM )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L155) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L158) **call_expression** `CreateVB_TexUV ( pd3dDevice, m_pPosSRC )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L161) **binary_expression** `sizeof(WORD)*m_dwFaceNUM`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L161) **binary_expression** `sizeof(WORD)*m_dwFaceNUM*3`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L161) **call_expression** `pd3dDevice->CreateIndexBuffer ( sizeof(WORD)*m_dwFaceNUM*3, 0L, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L161) **sizeof_expression** `sizeof(WORD)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L166) **call_expression** `m_pIB->Lock( 0, 0, (VOID**)&pIndexDEST, 0L )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L166) **cast_expression** `(VOID**)&pIndexDEST`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L167) **call_expression** `pSrc->m_pIB->Lock ( 0, 0, (VOID**)&pIndexSRC, 0L )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L167) **cast_expression** `(VOID**)&pIndexSRC`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L168) **binary_expression** `i<m_dwFaceNUM*3`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L168) **binary_expression** `m_dwFaceNUM*3`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L168) **for_statement** `for ( DWORD i=0; i<m_dwFaceNUM*3; ++i )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L168) **init_declarator** `i=0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L168) **update_expression** `++i`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L170) **assignment_expression** `pIndexDEST[i] = pIndexSRC[i]`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L172) **call_expression** `pSrc->m_pIB->Unlock ()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L173) **call_expression** `m_pIB->Unlock ()`


### DxWaterTree::FrameMove — [L177–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L177-L192)

`void DxWaterTree::FrameMove ( const DWORD& dwColor, const float& fScale, const D3DXVECTOR2& vAddTex1 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L179) **if_statement** `if ( !m_pVB )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L179) **return_statement** `return;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L179) **unary_expression** `!m_pVB`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L182) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pVert, D3DLOCK_DISCARD )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L182) **cast_expression** `(VOID**)&pVert`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L183) **binary_expression** `i<m_dwVertNUM`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L183) **for_statement** `for ( DWORD i=0; i<m_dwVertNUM; ++i )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L183) **init_declarator** `i=0`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L183) **update_expression** `++i`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L185) **assignment_expression** `pVert[i].vPos = m_pPosSRC[i]`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L186) **assignment_expression** `pVert[i].vColor = dwColor`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L187) **assignment_expression** `pVert[i].vTex1.x = (m_pTexUV[i].x*fScale) + vAddTex1.x`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L187) **binary_expression** `(m_pTexUV[i].x*fScale) + vAddTex1.x`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L187) **binary_expression** `m_pTexUV[i].x*fScale`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L188) **assignment_expression** `pVert[i].vTex1.y = (m_pTexUV[i].y*fScale) + vAddTex1.y`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L188) **binary_expression** `(m_pTexUV[i].y*fScale) + vAddTex1.y`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L188) **binary_expression** `m_pTexUV[i].y*fScale`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L189) **assignment_expression** `pVert[i].vTex2 = D3DXVECTOR2( 0.f, 0.f )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L189) **call_expression** `D3DXVECTOR2( 0.f, 0.f )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L191) **call_expression** `m_pVB->Unlock()`


### DxWaterTree::FrameMove — [L194–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L194-L210)

`void DxWaterTree::FrameMove ( const DWORD& dwColor, const float& fScale, const D3DXVECTOR2& vAddTex1, const D3DXVECTOR2& vAddTex2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L196) **if_statement** `if ( !m_pVB )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L196) **return_statement** `return;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L196) **unary_expression** `!m_pVB`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L199) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pVert, D3DLOCK_DISCARD )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L199) **cast_expression** `(VOID**)&pVert`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L200) **binary_expression** `i<m_dwVertNUM`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L200) **for_statement** `for ( DWORD i=0; i<m_dwVertNUM; ++i )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L200) **init_declarator** `i=0`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L200) **update_expression** `++i`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L202) **assignment_expression** `pVert[i].vPos = m_pPosSRC[i]`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L203) **assignment_expression** `pVert[i].vColor = dwColor`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L204) **assignment_expression** `pVert[i].vTex1.x = (m_pTexUV[i].x*fScale) + vAddTex1.x`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L204) **binary_expression** `(m_pTexUV[i].x*fScale) + vAddTex1.x`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L204) **binary_expression** `m_pTexUV[i].x*fScale`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L205) **assignment_expression** `pVert[i].vTex1.y = (m_pTexUV[i].y*fScale) + vAddTex1.y`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L205) **binary_expression** `(m_pTexUV[i].y*fScale) + vAddTex1.y`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L205) **binary_expression** `m_pTexUV[i].y*fScale`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L206) **assignment_expression** `pVert[i].vTex2.x = ((1.f-m_pTexUV[i].x)*fScale) + vAddTex2.x`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L206) **binary_expression** `((1.f-m_pTexUV[i].x)*fScale) + vAddTex2.x`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L206) **binary_expression** `(1.f-m_pTexUV[i].x)*fScale`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L206) **binary_expression** `1.f-m_pTexUV[i].x`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L207) **assignment_expression** `pVert[i].vTex2.y = ((1.f-m_pTexUV[i].y)*fScale) + vAddTex2.y`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L207) **binary_expression** `((1.f-m_pTexUV[i].y)*fScale) + vAddTex2.y`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L207) **binary_expression** `(1.f-m_pTexUV[i].y)*fScale`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L207) **binary_expression** `1.f-m_pTexUV[i].y`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L209) **call_expression** `m_pVB->Unlock()`


### DxWaterTree::Render — [L212–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L212-L220)

`void DxWaterTree::Render ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L214) **binary_expression** `!m_pVB \|\| !m_pIB`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L214) **if_statement** `if ( !m_pVB \|\| !m_pIB )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L214) **return_statement** `return;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L214) **unary_expression** `!m_pIB`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L214) **unary_expression** `!m_pVB`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L216) **call_expression** `pd3dDevice->SetIndices ( m_pIB )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L217) **call_expression** `pd3dDevice->SetStreamSource ( 0, m_pVB, 0, sizeof(D3DWATERVERTEX) )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L217) **sizeof_expression** `sizeof(D3DWATERVERTEX)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L219) **call_expression** `pd3dDevice->DrawIndexedPrimitive ( D3DPT_TRIANGLELIST, 0, 0, m_dwVertNUM, 0, m_dwFaceNUM )`


### DxWaterTree::Save — [L222–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L222-L247)

`void DxWaterTree::Save ( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L224) **binary_expression** `SFile << m_vMin`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L225) **binary_expression** `SFile << m_vMax`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L227) **binary_expression** `SFile << m_fDisX`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L228) **binary_expression** `SFile << m_fDisY`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L229) **binary_expression** `SFile << m_fDisZ`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L231) **binary_expression** `SFile << m_dwVertNUM`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L232) **binary_expression** `SFile << m_dwFaceNUM`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L234) **binary_expression** `sizeof(D3DXVECTOR3)*m_dwVertNUM`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L234) **binary_expression** `sizeof(D3DXVECTOR3)*m_dwVertNUM + sizeof(WORD)*m_dwFaceNUM*3`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L234) **binary_expression** `sizeof(WORD)*m_dwFaceNUM`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L234) **binary_expression** `sizeof(WORD)*m_dwFaceNUM*3`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L234) **init_declarator** `dwBufferSize = sizeof(D3DXVECTOR3)*m_dwVertNUM + sizeof(WORD)*m_dwFaceNUM*3`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L234) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L234) **sizeof_expression** `sizeof(WORD)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L236) **binary_expression** `SFile << dwBufferSize`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L238) **binary_expression** `m_dwVertNUM && m_dwFaceNUM`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L238) **if_statement** `if ( m_dwVertNUM && m_dwFaceNUM )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L240) **binary_expression** `sizeof(D3DXVECTOR3)*m_dwVertNUM`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L240) **call_expression** `SFile.WriteBuffer ( m_pPosSRC, sizeof(D3DXVECTOR3)*m_dwVertNUM )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L240) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L243) **call_expression** `m_pIB->Lock ( 0, 0, (VOID**)&pIndex, 0L )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L243) **cast_expression** `(VOID**)&pIndex`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L244) **binary_expression** `sizeof(WORD)*m_dwFaceNUM`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L244) **binary_expression** `sizeof(WORD)*m_dwFaceNUM*3`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L244) **call_expression** `SFile.WriteBuffer ( pIndex, sizeof(WORD)*m_dwFaceNUM*3 )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L244) **sizeof_expression** `sizeof(WORD)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L245) **call_expression** `m_pIB->Unlock ()`


### DxWaterTree::Load — [L249–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L249-L266)

`void DxWaterTree::Load ( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L251) **binary_expression** `SFile >> m_vMin`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L252) **binary_expression** `SFile >> m_vMax`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L254) **binary_expression** `SFile >> m_fDisX`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L255) **binary_expression** `SFile >> m_fDisY`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L256) **binary_expression** `SFile >> m_fDisZ`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L258) **binary_expression** `SFile >> m_dwVertNUM`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L259) **binary_expression** `SFile >> m_dwFaceNUM`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L262) **binary_expression** `SFile >> dwBufferSize`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L264) **assignment_expression** `m_dwFileCur = SFile.GetfTell()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L264) **call_expression** `SFile.GetfTell()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L265) **binary_expression** `m_dwFileCur+dwBufferSize`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L265) **call_expression** `SFile.SetOffSet ( m_dwFileCur+dwBufferSize )`


### DxWaterTree::DynamicLoad — [L268–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L268-L291)

`void DxWaterTree::DynamicLoad ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L270) **call_expression** `IsLoad()`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L270) **if_statement** `if ( IsLoad() )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L270) **return_statement** `return;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L271) **if_statement** `if ( !m_dwFileCur )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L271) **return_statement** `return;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L271) **unary_expression** `!m_dwFileCur`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L273) **call_expression** `SFile.SetOffSet ( m_dwFileCur )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L275) **binary_expression** `m_dwVertNUM && m_dwFaceNUM`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L275) **if_statement** `if ( m_dwVertNUM && m_dwFaceNUM )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L277) **call_expression** `SAFE_DELETE_ARRAY ( m_pPosSRC )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L278) **assignment_expression** `m_pPosSRC = new D3DXVECTOR3[m_dwVertNUM]`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L278) **new_expression** `new D3DXVECTOR3[m_dwVertNUM]`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L279) **binary_expression** `sizeof(D3DXVECTOR3)*m_dwVertNUM`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L279) **call_expression** `SFile.ReadBuffer ( m_pPosSRC, sizeof(D3DXVECTOR3)*m_dwVertNUM )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L279) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L281) **call_expression** `SAFE_RELEASE ( m_pIB )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L282) **binary_expression** `sizeof(WORD)*m_dwFaceNUM`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L282) **binary_expression** `sizeof(WORD)*m_dwFaceNUM*3`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L282) **call_expression** `pd3dDevice->CreateIndexBuffer ( sizeof(WORD)*m_dwFaceNUM*3, 0L, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L282) **sizeof_expression** `sizeof(WORD)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L284) **call_expression** `m_pIB->Lock ( 0, 0, (VOID**)&pIndex, 0L )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L284) **cast_expression** `(VOID**)&pIndex`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L285) **binary_expression** `sizeof(WORD)*m_dwFaceNUM`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L285) **binary_expression** `sizeof(WORD)*m_dwFaceNUM*3`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L285) **call_expression** `SFile.ReadBuffer ( pIndex, sizeof(WORD)*m_dwFaceNUM*3 )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L285) **sizeof_expression** `sizeof(WORD)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L286) **call_expression** `m_pIB->Unlock ()`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L289) **call_expression** `CreateVB_TexUV ( pd3dDevice, m_pPosSRC )`


### DxWaterAABB::DxWaterAABB — [L296–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L296-L299)

`DxWaterAABB::DxWaterAABB() : m_pTree(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxWaterAABB::~DxWaterAABB — [L301–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L301-L304)

`DxWaterAABB::~DxWaterAABB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L303) **call_expression** `CleanUp ()`


### DxWaterAABB::CleanUp — [L306–309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L306-L309)

`void DxWaterAABB::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L308) **call_expression** `SAFE_DELETE ( m_pTree )`


### DxWaterAABB::Create — [L311–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L311-L342)

`void DxWaterAABB::Create ( LPDIRECT3DDEVICEQ pd3dDevice, BYTE* pVert, WORD* pIndex, DWORD dwFace, D3DXMATRIX& matWorld, const DWORD dwFVF )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L313) **call_expression** `CleanUp()`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L315) **call_expression** `D3DXGetFVFVertexSize ( dwFVF )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L315) **init_declarator** `nSIZE = D3DXGetFVFVertexSize ( dwFVF )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L318) **binary_expression** `dwFace*3`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L318) **init_declarator** `* pVertex = new D3DXVECTOR3[dwFace*3]`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L318) **new_expression** `new D3DXVECTOR3[dwFace*3]`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L319) **binary_expression** `i<dwFace`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L319) **for_statement** `for ( DWORD i=0; i<dwFace; ++i )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L319) **init_declarator** `i=0`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L319) **update_expression** `++i`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L321) **assignment_expression** `pVector = (D3DXVECTOR3*) ( pVert + pIndex[i*3+0]*nSIZE )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L321) **binary_expression** `i*3`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L321) **binary_expression** `i*3+0`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L321) **binary_expression** `pIndex[i*3+0]*nSIZE`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L321) **binary_expression** `pVert + pIndex[i*3+0]*nSIZE`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L321) **cast_expression** `(D3DXVECTOR3*) ( pVert + pIndex[i*3+0]*nSIZE )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L322) **binary_expression** `i*3`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L322) **binary_expression** `i*3+0`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L322) **call_expression** `D3DXVec3TransformCoord ( &pVertex[i*3+0], pVector, &matWorld )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L323) **assignment_expression** `pVector = (D3DXVECTOR3*) ( pVert + pIndex[i*3+1]*nSIZE )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L323) **binary_expression** `i*3`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L323) **binary_expression** `i*3+1`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L323) **binary_expression** `pIndex[i*3+1]*nSIZE`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L323) **binary_expression** `pVert + pIndex[i*3+1]*nSIZE`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L323) **cast_expression** `(D3DXVECTOR3*) ( pVert + pIndex[i*3+1]*nSIZE )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L324) **binary_expression** `i*3`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L324) **binary_expression** `i*3+1`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L324) **call_expression** `D3DXVec3TransformCoord ( &pVertex[i*3+1], pVector, &matWorld )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L325) **assignment_expression** `pVector = (D3DXVECTOR3*) ( pVert + pIndex[i*3+2]*nSIZE )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L325) **binary_expression** `i*3`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L325) **binary_expression** `i*3+2`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L325) **binary_expression** `pIndex[i*3+2]*nSIZE`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L325) **binary_expression** `pVert + pIndex[i*3+2]*nSIZE`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L325) **cast_expression** `(D3DXVECTOR3*) ( pVert + pIndex[i*3+2]*nSIZE )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L326) **binary_expression** `i*3`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L326) **binary_expression** `i*3+2`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L326) **call_expression** `D3DXVec3TransformCoord ( &pVertex[i*3+2], pVector, &matWorld )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L330) **call_expression** `NSWATER::DivideMesh ( m_pTree, pVertex, dwFace )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L333) **call_expression** `NSWATER::MakeMesh ( pd3dDevice, m_pTree )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L336) **call_expression** `NSWATER::MakeOptimizeMesh ( pd3dDevice, m_pTree )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L339) **call_expression** `NSWATER::MakeVBIB ( pd3dDevice, m_pTree )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L341) **call_expression** `SAFE_DELETE_ARRAY ( pVertex )`


### DxWaterAABB::CloneTree — [L344–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L344-L349)

`void DxWaterAABB::CloneTree ( LPDIRECT3DDEVICEQ pd3dDevice, DxWaterTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L346) **call_expression** `CleanUp()`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L348) **call_expression** `CloneTree ( pd3dDevice, m_pTree, pTree )`


### DxWaterAABB::CloneTree — [L351–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L351-L366)

`void DxWaterAABB::CloneTree ( LPDIRECT3DDEVICEQ pd3dDevice, PDXWATERTREE& pSrc, DxWaterTree* pDest )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L353) **if_statement** `if ( !pDest )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L353) **return_statement** `return;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L353) **unary_expression** `!pDest`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L355) **assignment_expression** `pSrc = new DxWaterTree`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L355) **new_expression** `new DxWaterTree`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L356) **call_expression** `pSrc->CloneData ( pd3dDevice, pDest )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L358) **if_statement** `if ( pDest->m_pLeftChild )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L360) **call_expression** `CloneTree ( pd3dDevice, pSrc->m_pLeftChild, pDest->m_pLeftChild )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L362) **if_statement** `if ( pDest->m_pRightChild )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L364) **call_expression** `CloneTree ( pd3dDevice, pSrc->m_pRightChild, pDest->m_pRightChild )`


### DxWaterAABB::Render — [L368–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L368-L372)

`void DxWaterAABB::Render ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, const BOOL bDynamicLoad, const DWORD& dwColor, const float& fScale, const D3DXVECTOR2& vAddTex1, const D3DXVECTOR2& vAddTex2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L371) **call_expression** `Render ( pd3dDevice, sCV, m_pTree, bDynamicLoad, dwColor, fScale, vAddTex1, vAddTex2 )`


### DxWaterAABB::Render — [L374–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L374-L400)

`void DxWaterAABB::Render ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, DxWaterTree* pTree, const BOOL bDynamicLoad, const DWORD& dwColor, const float& fScale, const D3DXVECTOR2& vAddTex1, const D3DXVECTOR2& vAddTex2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L377) **if_statement** `if ( !pTree )`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L377) **return_statement** `return;`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L377) **unary_expression** `!pTree`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L379) **call_expression** `COLLISION::IsCollisionVolume ( sCV, pTree->m_vMax, pTree->m_vMin )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L379) **if_statement** `if ( !COLLISION::IsCollisionVolume ( sCV, pTree->m_vMax, pTree->m_vMin ) )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L379) **return_statement** `return;`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L379) **unary_expression** `!COLLISION::IsCollisionVolume ( sCV, pTree->m_vMax, pTree->m_vMin )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L381) **call_expression** `pTree->IsVB()`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L381) **if_statement** `if ( pTree->IsVB() )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L383) **if_statement** `if ( bDynamicLoad )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L385) **call_expression** `pTree->IsLoad()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L385) **if_statement** `if ( pTree->IsLoad() ) // 로딩 되어 있을 때만 렌더`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L387) **call_expression** `pTree->FrameMove ( dwColor, fScale, vAddTex1, vAddTex2 )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L388) **call_expression** `pTree->Render ( pd3dDevice )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L393) **call_expression** `pTree->FrameMove ( dwColor, fScale, vAddTex1, vAddTex2 )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L394) **call_expression** `pTree->Render ( pd3dDevice )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L398) **call_expression** `Render ( pd3dDevice, sCV, pTree->m_pLeftChild, bDynamicLoad, dwColor, fScale, vAddTex1, vAddTex2 )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L398) **if_statement** `if ( pTree->m_pLeftChild )`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L399) **call_expression** `Render ( pd3dDevice, sCV, pTree->m_pRightChild, bDynamicLoad, dwColor, fScale, vAddTex1, vAddTex2 )`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L399) **if_statement** `if ( pTree->m_pRightChild )`


### DxWaterAABB::Render — [L402–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L402-L406)

`void DxWaterAABB::Render ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, const BOOL bDynamicLoad, const DWORD& dwColor, const float& fScale, const D3DXVECTOR2& vAddTex1 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L405) **call_expression** `Render ( pd3dDevice, sCV, m_pTree, bDynamicLoad, dwColor, fScale, vAddTex1 )`


### DxWaterAABB::Render — [L408–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L408-L434)

`void DxWaterAABB::Render ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, DxWaterTree* pTree, const BOOL bDynamicLoad, const DWORD& dwColor, const float& fScale, const D3DXVECTOR2& vAddTex1 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L411) **if_statement** `if ( !pTree )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L411) **return_statement** `return;`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L411) **unary_expression** `!pTree`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L413) **call_expression** `COLLISION::IsCollisionVolume ( sCV, pTree->m_vMax, pTree->m_vMin )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L413) **if_statement** `if ( !COLLISION::IsCollisionVolume ( sCV, pTree->m_vMax, pTree->m_vMin ) )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L413) **return_statement** `return;`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L413) **unary_expression** `!COLLISION::IsCollisionVolume ( sCV, pTree->m_vMax, pTree->m_vMin )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L415) **call_expression** `pTree->IsVB()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L415) **if_statement** `if ( pTree->IsVB() )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L417) **if_statement** `if ( bDynamicLoad )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L419) **call_expression** `pTree->IsLoad()`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L419) **if_statement** `if ( pTree->IsLoad() ) // 로딩 되어 있을 때만 렌더`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L421) **call_expression** `pTree->FrameMove ( dwColor, fScale, vAddTex1 )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L422) **call_expression** `pTree->Render ( pd3dDevice )`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L427) **call_expression** `pTree->FrameMove ( dwColor, fScale, vAddTex1 )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L428) **call_expression** `pTree->Render ( pd3dDevice )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L432) **call_expression** `Render ( pd3dDevice, sCV, pTree->m_pLeftChild, bDynamicLoad, dwColor, fScale, vAddTex1 )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L432) **if_statement** `if ( pTree->m_pLeftChild )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L433) **call_expression** `Render ( pd3dDevice, sCV, pTree->m_pRightChild, bDynamicLoad, dwColor, fScale, vAddTex1)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L433) **if_statement** `if ( pTree->m_pRightChild )`


### DxWaterAABB::Save — [L436–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L436-L439)

`void DxWaterAABB::Save ( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L438) **call_expression** `Save ( SFile, m_pTree )`


### DxWaterAABB::Save — [L441–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L441-L456)

`void DxWaterAABB::Save ( CSerialFile& SFile, DxWaterTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L443) **if_statement** `if ( pTree )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L445) **binary_expression** `SFile << (BOOL)TRUE`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L445) **cast_expression** `(BOOL)TRUE`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L446) **call_expression** `pTree->Save ( SFile )`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L450) **binary_expression** `SFile << (BOOL)FALSE`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L450) **cast_expression** `(BOOL)FALSE`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L451) **return_statement** `return;`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L454) **call_expression** `Save ( SFile, pTree->m_pLeftChild )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L455) **call_expression** `Save ( SFile, pTree->m_pRightChild )`


### DxWaterAABB::Load — [L458–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L458-L461)

`void DxWaterAABB::Load ( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L460) **call_expression** `Load ( SFile, m_pTree )`


### DxWaterAABB::Load — [L463–480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L463-L480)

`void DxWaterAABB::Load ( CSerialFile& SFile, PDXWATERTREE& pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L465) **init_declarator** `bUse = TRUE`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L466) **binary_expression** `SFile >> bUse`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L468) **if_statement** `if ( bUse )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L470) **assignment_expression** `pTree = new DxWaterTree`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L470) **new_expression** `new DxWaterTree`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L471) **call_expression** `pTree->Load ( SFile )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L475) **return_statement** `return;`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L478) **call_expression** `Load ( SFile, pTree->m_pLeftChild )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L479) **call_expression** `Load ( SFile, pTree->m_pRightChild )`


### DxWaterAABB::DynamicLoad — [L482–485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L482-L485)

`void DxWaterAABB::DynamicLoad ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, const CLIPVOLUME &sCV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L484) **call_expression** `DynamicLoad ( pd3dDevice, SFile, sCV, m_pTree )`


### DxWaterAABB::DynamicLoad — [L487–497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L487-L497)

`void DxWaterAABB::DynamicLoad ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, const CLIPVOLUME &sCV, DxWaterTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L489) **if_statement** `if ( !pTree )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L489) **return_statement** `return;`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L489) **unary_expression** `!pTree`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L491) **call_expression** `COLLISION::IsCollisionVolume ( sCV, pTree->m_vMax, pTree->m_vMin )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L491) **if_statement** `if ( !COLLISION::IsCollisionVolume ( sCV, pTree->m_vMax, pTree->m_vMin ) )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L491) **return_statement** `return;`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L491) **unary_expression** `!COLLISION::IsCollisionVolume ( sCV, pTree->m_vMax, pTree->m_vMin )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L493) **call_expression** `pTree->DynamicLoad ( pd3dDevice, SFile )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L495) **call_expression** `DynamicLoad ( pd3dDevice, SFile, sCV, pTree->m_pLeftChild )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L495) **if_statement** `if ( pTree->m_pLeftChild )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L496) **call_expression** `DynamicLoad ( pd3dDevice, SFile, sCV, pTree->m_pRightChild )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L496) **if_statement** `if ( pTree->m_pRightChild )`


### IsFaceFront — [L504–513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L504-L513)

`BOOL IsFaceFront ( D3DXVECTOR3* pSrc, const D3DXPLANE& sPlane )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L507) **binary_expression** `i<3`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L507) **for_statement** `for ( DWORD i=0; i<3; ++i )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L507) **init_declarator** `i=0`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L507) **update_expression** `++i`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L509) **assignment_expression** `fResult = D3DXPlaneDotCoord ( &sPlane, &pSrc[i] )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L509) **call_expression** `D3DXPlaneDotCoord ( &sPlane, &pSrc[i] )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L510) **binary_expression** `fResult >= 0.f`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L510) **if_statement** `if ( fResult >= 0.f )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L510) **return_statement** `return TRUE;`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L512) **return_statement** `return FALSE;`


### DivideFace — [L515–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L515-L535)

`void DivideFace ( D3DXVECTOR3* pSrc, D3DXVECTOR3* pLeft, D3DXVECTOR3* pRight, DWORD dwFace, DWORD& dwLeft, DWORD& dwRight, const D3DXPLANE& sPlane )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L517) **binary_expression** `i<dwFace`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L517) **for_statement** `for ( DWORD i=0; i<dwFace; ++i )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L517) **init_declarator** `i=0`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L517) **update_expression** `++i`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L520) **binary_expression** `i*3`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L520) **call_expression** `IsFaceFront ( &pSrc[i*3], sPlane )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L520) **if_statement** `if ( IsFaceFront ( &pSrc[i*3], sPlane ) )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L522) **assignment_expression** `pLeft[dwLeft*3+0] = pSrc[i*3+0]`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L522) **binary_expression** `dwLeft*3`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L522) **binary_expression** `dwLeft*3+0`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L522) **binary_expression** `i*3`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L522) **binary_expression** `i*3+0`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L523) **assignment_expression** `pLeft[dwLeft*3+1] = pSrc[i*3+1]`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L523) **binary_expression** `dwLeft*3`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L523) **binary_expression** `dwLeft*3+1`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L523) **binary_expression** `i*3`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L523) **binary_expression** `i*3+1`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L524) **assignment_expression** `pLeft[dwLeft*3+2] = pSrc[i*3+2]`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L524) **binary_expression** `dwLeft*3`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L524) **binary_expression** `dwLeft*3+2`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L524) **binary_expression** `i*3`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L524) **binary_expression** `i*3+2`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L525) **update_expression** `++dwLeft`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L529) **assignment_expression** `pRight[dwRight*3+0] = pSrc[i*3+0]`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L529) **binary_expression** `dwRight*3`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L529) **binary_expression** `dwRight*3+0`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L529) **binary_expression** `i*3`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L529) **binary_expression** `i*3+0`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L530) **assignment_expression** `pRight[dwRight*3+1] = pSrc[i*3+1]`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L530) **binary_expression** `dwRight*3`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L530) **binary_expression** `dwRight*3+1`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L530) **binary_expression** `i*3`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L530) **binary_expression** `i*3+1`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L531) **assignment_expression** `pRight[dwRight*3+2] = pSrc[i*3+2]`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L531) **binary_expression** `dwRight*3`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L531) **binary_expression** `dwRight*3+2`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L531) **binary_expression** `i*3`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L531) **binary_expression** `i*3+2`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L532) **update_expression** `++dwRight`


### MakeOctree — [L540–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L540-L656)

`void MakeOctree ( PDXWATERTREE& pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L543) **binary_expression** `(pTree->m_fDisX<DISMAX) && (pTree->m_fDisY<DISMAX)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L543) **binary_expression** `(pTree->m_fDisX<DISMAX) && (pTree->m_fDisY<DISMAX) && (pTree->m_fDisZ<DISMAX)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L543) **binary_expression** `(pTree->m_fDisX<DISMAX) && (pTree->m_fDisY<DISMAX) && (pTree->m_fDisZ<DISMAX) && (pTree->m_dwFaceNUM<FACEMAX)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L543) **binary_expression** `pTree->m_dwFaceNUM<FACEMAX`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L543) **binary_expression** `pTree->m_fDisX<DISMAX`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L543) **binary_expression** `pTree->m_fDisY<DISMAX`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L543) **binary_expression** `pTree->m_fDisZ<DISMAX`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L543) **if_statement** `if ( (pTree->m_fDisX<DISMAX) && (pTree->m_fDisY<DISMAX) && (pTree->m_fDisZ<DISMAX) && (pTree->m_dwFaceNUM<FACEMAX) )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L545) **return_statement** `return;`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L549) **init_declarator** `dwLeftFace = 0`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L550) **init_declarator** `dwRightFace = 0`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L551) **binary_expression** `pTree->m_dwFaceNUM*3`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L551) **init_declarator** `* pLeftVertex = new D3DXVECTOR3[pTree->m_dwFaceNUM*3]`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L551) **new_expression** `new D3DXVECTOR3[pTree->m_dwFaceNUM*3]`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L552) **binary_expression** `pTree->m_dwFaceNUM*3`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L552) **init_declarator** `* pRightVertex = new D3DXVECTOR3[pTree->m_dwFaceNUM*3]`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L552) **new_expression** `new D3DXVECTOR3[pTree->m_dwFaceNUM*3]`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L555) **init_declarator** `vCenter = pTree->m_vMin`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L556) **assignment_expression** `vCenter.x += (pTree->m_fDisX*0.5f)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L556) **binary_expression** `pTree->m_fDisX*0.5f`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L557) **assignment_expression** `vCenter.y += (pTree->m_fDisY*0.5f)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L557) **binary_expression** `pTree->m_fDisY*0.5f`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L558) **assignment_expression** `vCenter.z += (pTree->m_fDisZ*0.5f)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L558) **binary_expression** `pTree->m_fDisZ*0.5f`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L559) **binary_expression** `(pTree->m_fDisX>pTree->m_fDisY) && (pTree->m_fDisX>pTree->m_fDisZ)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L559) **binary_expression** `pTree->m_fDisX>pTree->m_fDisY`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L559) **binary_expression** `pTree->m_fDisX>pTree->m_fDisZ`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L559) **if_statement** `if ( (pTree->m_fDisX>pTree->m_fDisY) && (pTree->m_fDisX>pTree->m_fDisZ) ) // X 길다.`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L561) **init_declarator** `v0 = vCenter`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L562) **init_declarator** `v1 = vCenter`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L563) **init_declarator** `v2 = vCenter`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L564) **assignment_expression** `v1.z += 1.f`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L565) **assignment_expression** `v2.y += 1.f`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L566) **call_expression** `D3DXPlaneFromPoints ( &sPlane, &v0, &v1, &v2 )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L568) **binary_expression** `pTree->m_fDisZ>pTree->m_fDisY`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L568) **if_statement** `if (pTree->m_fDisZ>pTree->m_fDisY) // Z 길다.`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L570) **init_declarator** `v0 = vCenter`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L571) **init_declarator** `v1 = vCenter`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L572) **init_declarator** `v2 = vCenter`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L573) **assignment_expression** `v1.x += 1.f`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L574) **assignment_expression** `v2.y += 1.f`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L575) **call_expression** `D3DXPlaneFromPoints ( &sPlane, &v0, &v1, &v2 )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L579) **init_declarator** `v0 = vCenter`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L580) **init_declarator** `v1 = vCenter`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L581) **init_declarator** `v2 = vCenter`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L582) **assignment_expression** `v1.x += 1.f`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L583) **assignment_expression** `v2.z += 1.f`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L584) **call_expression** `D3DXPlaneFromPoints ( &sPlane, &v0, &v1, &v2 )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L587) **call_expression** `DivideFace ( pTree->m_pPosSRC, pLeftVertex, pRightVertex, pTree->m_dwFaceNUM, dwLeftFace, dwRightFace, sPlane )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L590) **call_expression** `SAFE_DELETE_ARRAY ( pTree->m_pPosSRC )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L591) **assignment_expression** `pTree->m_dwFaceNUM = 0`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L594) **if_statement** `if ( dwLeftFace )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L596) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L596) **init_declarator** `vMax = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L596) **unary_expression** `-FLT_MAX`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L597) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L597) **init_declarator** `vMin = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L598) **binary_expression** `dwLeftFace*3`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L598) **binary_expression** `i<dwLeftFace*3`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L598) **for_statement** `for ( DWORD i=0; i<dwLeftFace*3; ++i )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L598) **init_declarator** `i=0`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L598) **update_expression** `++i`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L600) **assignment_expression** `vMax.x = pLeftVertex[i].x`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L600) **binary_expression** `vMax.x < pLeftVertex[i].x`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L600) **if_statement** `if ( vMax.x < pLeftVertex[i].x )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L601) **assignment_expression** `vMax.y = pLeftVertex[i].y`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L601) **binary_expression** `vMax.y < pLeftVertex[i].y`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L601) **if_statement** `if ( vMax.y < pLeftVertex[i].y )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L602) **assignment_expression** `vMax.z = pLeftVertex[i].z`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L602) **binary_expression** `vMax.z < pLeftVertex[i].z`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L602) **if_statement** `if ( vMax.z < pLeftVertex[i].z )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L604) **assignment_expression** `vMin.x = pLeftVertex[i].x`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L604) **binary_expression** `vMin.x > pLeftVertex[i].x`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L604) **if_statement** `if ( vMin.x > pLeftVertex[i].x )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L605) **assignment_expression** `vMin.y = pLeftVertex[i].y`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L605) **binary_expression** `vMin.y > pLeftVertex[i].y`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L605) **if_statement** `if ( vMin.y > pLeftVertex[i].y )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L606) **assignment_expression** `vMin.z = pLeftVertex[i].z`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L606) **binary_expression** `vMin.z > pLeftVertex[i].z`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L606) **if_statement** `if ( vMin.z > pLeftVertex[i].z )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L609) **assignment_expression** `pTree->m_pLeftChild = new DxWaterTree`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L609) **new_expression** `new DxWaterTree`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L610) **assignment_expression** `pTree->m_pLeftChild->m_vMax = vMax`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L611) **assignment_expression** `pTree->m_pLeftChild->m_vMin = vMin`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L612) **assignment_expression** `pTree->m_pLeftChild->m_fDisX = vMax.x - vMin.x`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L612) **binary_expression** `vMax.x - vMin.x`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L613) **assignment_expression** `pTree->m_pLeftChild->m_fDisY = vMax.y - vMin.y`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L613) **binary_expression** `vMax.y - vMin.y`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L614) **assignment_expression** `pTree->m_pLeftChild->m_fDisZ = vMax.z - vMin.z`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L614) **binary_expression** `vMax.z - vMin.z`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L615) **assignment_expression** `pTree->m_pLeftChild->m_pPosSRC = pLeftVertex`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L616) **assignment_expression** `pTree->m_pLeftChild->m_dwFaceNUM = dwLeftFace`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L618) **call_expression** `MakeOctree ( pTree->m_pLeftChild )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L622) **call_expression** `SAFE_DELETE_ARRAY ( pLeftVertex )`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L626) **if_statement** `if ( dwRightFace )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L628) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L628) **init_declarator** `vMax = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L628) **unary_expression** `-FLT_MAX`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L629) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L629) **init_declarator** `vMin = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L630) **binary_expression** `dwRightFace*3`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L630) **binary_expression** `i<dwRightFace*3`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L630) **for_statement** `for ( DWORD i=0; i<dwRightFace*3; ++i )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L630) **init_declarator** `i=0`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L630) **update_expression** `++i`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L632) **assignment_expression** `vMax.x = pRightVertex[i].x`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L632) **binary_expression** `vMax.x < pRightVertex[i].x`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L632) **if_statement** `if ( vMax.x < pRightVertex[i].x )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L633) **assignment_expression** `vMax.y = pRightVertex[i].y`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L633) **binary_expression** `vMax.y < pRightVertex[i].y`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L633) **if_statement** `if ( vMax.y < pRightVertex[i].y )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L634) **assignment_expression** `vMax.z = pRightVertex[i].z`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L634) **binary_expression** `vMax.z < pRightVertex[i].z`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L634) **if_statement** `if ( vMax.z < pRightVertex[i].z )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L636) **assignment_expression** `vMin.x = pRightVertex[i].x`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L636) **binary_expression** `vMin.x > pRightVertex[i].x`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L636) **if_statement** `if ( vMin.x > pRightVertex[i].x )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L637) **assignment_expression** `vMin.y = pRightVertex[i].y`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L637) **binary_expression** `vMin.y > pRightVertex[i].y`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L637) **if_statement** `if ( vMin.y > pRightVertex[i].y )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L638) **assignment_expression** `vMin.z = pRightVertex[i].z`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L638) **binary_expression** `vMin.z > pRightVertex[i].z`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L638) **if_statement** `if ( vMin.z > pRightVertex[i].z )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L641) **assignment_expression** `pTree->m_pRightChild = new DxWaterTree`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L641) **new_expression** `new DxWaterTree`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L642) **assignment_expression** `pTree->m_pRightChild->m_vMax = vMax`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L643) **assignment_expression** `pTree->m_pRightChild->m_vMin = vMin`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L644) **assignment_expression** `pTree->m_pRightChild->m_fDisX = vMax.x - vMin.x`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L644) **binary_expression** `vMax.x - vMin.x`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L645) **assignment_expression** `pTree->m_pRightChild->m_fDisY = vMax.y - vMin.y`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L645) **binary_expression** `vMax.y - vMin.y`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L646) **assignment_expression** `pTree->m_pRightChild->m_fDisZ = vMax.z - vMin.z`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L646) **binary_expression** `vMax.z - vMin.z`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L647) **assignment_expression** `pTree->m_pRightChild->m_pPosSRC = pRightVertex`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L648) **assignment_expression** `pTree->m_pRightChild->m_dwFaceNUM = dwRightFace`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L650) **call_expression** `MakeOctree ( pTree->m_pRightChild )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L654) **call_expression** `SAFE_DELETE_ARRAY ( pRightVertex )`


### DivideMesh — [L658–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L658-L684)

`void DivideMesh ( PDXWATERTREE& pTree, D3DXVECTOR3* pVertex, DWORD dwFace )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L660) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L660) **init_declarator** `vMax = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L660) **unary_expression** `-FLT_MAX`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L661) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L661) **init_declarator** `vMin = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L662) **binary_expression** `dwFace*3`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L662) **binary_expression** `i<dwFace*3`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L662) **for_statement** `for ( DWORD i=0; i<dwFace*3; ++i )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L662) **init_declarator** `i=0`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L662) **update_expression** `++i`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L664) **assignment_expression** `vMax.x = pVertex[i].x`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L664) **binary_expression** `vMax.x < pVertex[i].x`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L664) **if_statement** `if ( vMax.x < pVertex[i].x )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L665) **assignment_expression** `vMax.y = pVertex[i].y`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L665) **binary_expression** `vMax.y < pVertex[i].y`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L665) **if_statement** `if ( vMax.y < pVertex[i].y )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L666) **assignment_expression** `vMax.z = pVertex[i].z`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L666) **binary_expression** `vMax.z < pVertex[i].z`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L666) **if_statement** `if ( vMax.z < pVertex[i].z )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L668) **assignment_expression** `vMin.x = pVertex[i].x`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L668) **binary_expression** `vMin.x > pVertex[i].x`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L668) **if_statement** `if ( vMin.x > pVertex[i].x )`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L669) **assignment_expression** `vMin.y = pVertex[i].y`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L669) **binary_expression** `vMin.y > pVertex[i].y`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L669) **if_statement** `if ( vMin.y > pVertex[i].y )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L670) **assignment_expression** `vMin.z = pVertex[i].z`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L670) **binary_expression** `vMin.z > pVertex[i].z`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L670) **if_statement** `if ( vMin.z > pVertex[i].z )`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L673) **assignment_expression** `pTree = new DxWaterTree`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L673) **new_expression** `new DxWaterTree`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L674) **assignment_expression** `pTree->m_vMax = vMax`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L675) **assignment_expression** `pTree->m_vMin = vMin`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L676) **assignment_expression** `pTree->m_fDisX = vMax.x - vMin.x`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L676) **binary_expression** `vMax.x - vMin.x`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L677) **assignment_expression** `pTree->m_fDisY = vMax.y - vMin.y`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L677) **binary_expression** `vMax.y - vMin.y`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L678) **assignment_expression** `pTree->m_fDisZ = vMax.z - vMin.z`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L678) **binary_expression** `vMax.z - vMin.z`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L679) **assignment_expression** `pTree->m_pPosSRC = new D3DXVECTOR3[dwFace*3]`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L679) **binary_expression** `dwFace*3`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L679) **new_expression** `new D3DXVECTOR3[dwFace*3]`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L680) **binary_expression** `sizeof(D3DXVECTOR3)*dwFace`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L680) **binary_expression** `sizeof(D3DXVECTOR3)*dwFace*3`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L680) **call_expression** `memcpy ( pTree->m_pPosSRC, pVertex, sizeof(D3DXVECTOR3)*dwFace*3 )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L680) **sizeof_expression** `sizeof(D3DXVECTOR3)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L681) **assignment_expression** `pTree->m_dwFaceNUM = dwFace`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L683) **call_expression** `MakeOctree ( pTree )`


### MakeMesh — [L689–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L689-L697)

`void MakeMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxWaterTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L691) **if_statement** `if ( !pTree )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L691) **return_statement** `return;`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L691) **unary_expression** `!pTree`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L693) **call_expression** `pTree->CreateSampleMesh ( pd3dDevice )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L695) **call_expression** `MakeMesh ( pd3dDevice, pTree->m_pLeftChild )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L695) **if_statement** `if ( pTree->m_pLeftChild )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L696) **call_expression** `MakeMesh ( pd3dDevice, pTree->m_pRightChild )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L696) **if_statement** `if ( pTree->m_pRightChild )`


### MakeOptimizeMesh — [L702–714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L702-L714)

`void MakeOptimizeMesh ( LPDIRECT3DDEVICEQ pd3dDevice, DxWaterTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L704) **if_statement** `if ( !pTree )`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L704) **return_statement** `return;`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L704) **unary_expression** `!pTree`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L706) **if_statement** `if ( pTree->m_pOcMesh )`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L708) **call_expression** `NSOPTIMIZEMESH::MakeOptimizeMesh ( pd3dDevice, pTree->m_pOcMesh )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L709) **return_statement** `return;`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L712) **call_expression** `MakeOptimizeMesh ( pd3dDevice, pTree->m_pLeftChild )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L712) **if_statement** `if ( pTree->m_pLeftChild )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L713) **call_expression** `MakeOptimizeMesh ( pd3dDevice, pTree->m_pRightChild )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L713) **if_statement** `if ( pTree->m_pRightChild )`


### MakeVBIB — [L717–729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L717-L729)

`void MakeVBIB ( LPDIRECT3DDEVICEQ pd3dDevice, DxWaterTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L719) **if_statement** `if ( !pTree )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L719) **return_statement** `return;`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L719) **unary_expression** `!pTree`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L721) **if_statement** `if ( pTree->m_pOcMesh )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L723) **call_expression** `pTree->CreateVBIB ( pd3dDevice )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L724) **return_statement** `return;`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L727) **call_expression** `MakeVBIB ( pd3dDevice, pTree->m_pLeftChild )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L727) **if_statement** `if ( pTree->m_pLeftChild )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L728) **call_expression** `MakeVBIB ( pd3dDevice, pTree->m_pRightChild )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L728) **if_statement** `if ( pTree->m_pRightChild )`


## Global, member initializer and inline expression evidence
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L537) **init_declarator** `DISMAX = 1500.f`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L538) **init_declarator** `FACEMAX = 2000`


## Call-name cross-reference candidates
- [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L138), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L303), [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L313), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L346)
- [`CloneData`](../../../symbols/5e.md#sym-5ed6fd017e6d0cc4aff6142221afb592bb7ecff9): [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L356)
- [`CloneTree`](../../../symbols/ce.md#sym-ce3f081760102b24f22172ced3a5fb5eec3fb8dc): [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L348), [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L360), [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L364)
- [`CreateIndexBuffer`](../../../symbols/f1.md#sym-f10ec244bf9fc514d0f06ee6e0de2c0a7a61e4e3): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L94), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L161), [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L282)
- [`CreateSampleMesh`](../../../symbols/bd.md#sym-bd8abe19096ecd0ded457a1fc9d4704099e22cec): [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L693)
- [`CreateVBIB`](../../../symbols/b8.md#sym-b80bbcf985734a0cb47e7e31044f776e035ec0dc): [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L723)
- [`CreateVB_TexUV`](../../../symbols/7f.md#sym-7f108fd7bcda1e5d9dd1ff7a1036b12d72207a6e): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L90), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L158), [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L289)
- [`CreateVertexBuffer`](../../../symbols/d3.md#sym-d3441ab8cfd63095889fe30cde36e690222b393a): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L114)
- [`D3DXCreateMeshFVF`](../../../symbols/8e.md#sym-8e3dc3503fc1024be3943a4996dc02423652db8f): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L51)
- [`D3DXGetFVFVertexSize`](../../../symbols/7a.md#sym-7a8a42a979403037b46cb6a34febe7cd06d8dc1e): [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L315)
- [`D3DXPlaneDotCoord`](../../../symbols/49.md#sym-49e0ceff5fb65215adaf06b7af51fd2b0017038b): [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L509)
- [`D3DXPlaneFromPoints`](../../../symbols/c0.md#sym-c09aa59ac2bdc15df29adba65182f99855d9a831): [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L566), [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L575), [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L584)
- [`D3DXVECTOR2`](../../../symbols/51.md#sym-51f8e8bad3457f6d711d00bd94b2473dc6ff6b18): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L121), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L122), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L189)
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L596), [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L597), [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L628), [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L629), [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L660), [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L661)
- [`D3DXVec3TransformCoord`](../../../symbols/dd.md#sym-dd068d78ad8c20d02997315585552bb0467d9c0c): [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L322), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L324), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L326)
- [`DivideFace`](../../../symbols/34.md#sym-3467865afbe0e3a0bf3c5c9f866a1fc42e9df261): [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp#L587)
