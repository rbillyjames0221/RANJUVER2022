# RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp — part 1

[Back to file index](DxEffectTilingEX.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L7) `../DxCommon/TextureManager.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/TextureManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/TextureManager.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L9) `../DxCommon/EditMeshs.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/EditMeshs.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/EditMeshs.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L10) `../Meshs/DxMaterial.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxMaterial.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L11) `../Meshs/DxFrameMesh.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxFrameMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L12) `../DxEffect/DxEffectDefine.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectDefine.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L13) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L15) `../DxCommon/Collision.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/Collision.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L16) `../DxOctree/DxLandMan.h` — relative-exact: [RanSource/Lib_Engine/DxOctree/DxLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandMan.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L18) `../DxEffect/DxEffectMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L19) `../DxEffect/DxStaticMeshThread.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L20) `./DxEffectTiling.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectTiling.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h)


## Types, fields, declarations, enumerators and macros
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L24-L25) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L23) `#ifdef _DEBUG`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L24) `#define new DEBUG_NEW`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L25) `#endif`


## Function list
- [L30–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L30-L38) `DxEffectTiling::MATERIALEX::~MATERIALEX()` → [`~MATERIALEX`](../../../symbols/10.md#sym-1060cb5608ab408c82ef968c16bdc42a6e80e51f)
- [L43–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L43-L80) `void DxEffectTiling::SetBaseQuad ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs )` → [`SetBaseQuad`](../../../symbols/df.md#sym-df64caca90c0da096b4a0bc5cbb41b1adc427482)
- [L82–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L82-L157) `void DxEffectTiling::SetPointData ( VERTEX* pVertices, WORD* pIndices )` → [`SetPointData`](../../../symbols/6d.md#sym-6dacfa56250c4e44e6957cee6a814f9499457c9a)
- [L159–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L159-L189) `BOOL DxEffectTiling::DxFindPoint ( D3DXVECTOR3 vPos, DWORD _dwIndex )` → [`DxFindPoint`](../../../symbols/54.md#sym-5484bd359df2aefa3480cf77826aa1f7fd00dec8)
- [L191–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L191-L223) `void DxEffectTiling::SetTriangleData ( DxMeshes *pmsMeshs )` → [`SetTriangleData`](../../../symbols/b0.md#sym-b0d14e9a57c2d30da886e6f42988e663647c38c9)
- [L228–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L228-L239) `char* DxEffectTiling::GetStrList ( DWORD i )` → [`GetStrList`](../../../symbols/78.md#sym-782e605021d6216c087b60b8b68e7e38c3863d4b)
- [L241–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L241-L265) `BOOL DxEffectTiling::SetStrList ( LPDIRECT3DDEVICEQ pd3dDevice, const char* cName )` → [`SetStrList`](../../../symbols/b6.md#sym-b67fa71a7f855d955e2fd050f93f3aa87e2860a1)
- [L270–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L270-L372) `void DxEffectTiling::TileEdit ( D3DXVECTOR3 vPickRayOrig, D3DXVECTOR3 vPickRayDir )` → [`TileEdit`](../../../symbols/19.md#sym-19afd29e7cf5dcb6c71adaaeeeab0407e3304416)
- [L374–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L374-L380) `void DxEffectTiling::DxLeftMouseClick ()` → [`DxLeftMouseClick`](../../../symbols/8e.md#sym-8e138d200b4bf4f9b4ba8ba40f48353331598db9)
- [L382–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L382-L434) `void DxEffectTiling::BaseTileSetting ()` → [`BaseTileSetting`](../../../symbols/b7.md#sym-b7dbe93a53dd67dc8aefc2862eff35354c4504d1)
- [L436–476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L436-L476) `void DxEffectTiling::BlendTileSetting ()` → [`BlendTileSetting`](../../../symbols/f0.md#sym-f06e723845867dfbf031109706cc5a102b804fcd)
- [L478–487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L478-L487) `BOOL DxEffectTiling::CheckTriangleUSE ( MATERIALMAP_ITER& iter, TRIANGLELIST_ITER &iterTriangle, DWORD dwFaceNUM )` → [`CheckTriangleUSE`](../../../symbols/08.md#sym-087833a0db7e27e5f1cfe6e43d35f49e7d6a05db)
- [L489–528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L489-L528) `void DxEffectTiling::DeleteClick ()` → [`DeleteClick`](../../../symbols/81.md#sym-81fe4807f7c53ce83408132ec99190dae708da06)
- [L530–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L530-L570) `BOOL DxEffectTiling::IsTriangle ( D3DXVECTOR3 vPickRayOrig, D3DXVECTOR3 vPickRayDir )` → [`IsTriangle`](../../../symbols/66.md#sym-66fa1e92e884c420c143d352012df8380da2be30)
- [L572–578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L572-L578) `void DxEffectTiling::SetListBox ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`SetListBox`](../../../symbols/08.md#sym-08c138e7958d63f8a94f3ec2182298ac35f41e9c)
- [L580–605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L580-L605) `void DxEffectTiling::DeleteColorALL()` → [`DeleteColorALL`](../../../symbols/a8.md#sym-a854b50b82428d58f87ac39d4803510cd9df272e)
- [L610–617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L610-L617) `void DxEffectTiling::CreateTiles ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`CreateTiles`](../../../symbols/0d.md#sym-0ddc875e57b93e771638f82798d9ada3be5e4ebe)
- [L619–674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L619-L674) `void DxEffectTiling::CreateTile ( LPDIRECT3DDEVICEQ pd3dDevice, MATERIALMAP_ITER& iterMaterial )` → [`CreateTile`](../../../symbols/44.md#sym-44b5da9591036a2d7b239a35336ad3377ab5710c)
- [L676–755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L676-L755) `void DxEffectTiling::OneSrcTriangle ( VERTEXDATA* pData, FACELIST& pRoot )` → [`OneSrcTriangle`](../../../symbols/99.md#sym-997116535932c14021099efd068eb376b7573419)
- [L757–899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L757-L899) `void DxEffectTiling::TwoSrcTriangle ( VERTEXDATA* pData, FACELIST& pRoot )` → [`TwoSrcTriangle`](../../../symbols/7b.md#sym-7b5803c6b12d7a49a960898281381a89e76dea65)
- [L901–920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L901-L920) `void DxEffectTiling::ThrSrcTriangle ( VERTEXDATA* pData, FACELIST& pRoot )` → [`ThrSrcTriangle`](../../../symbols/6c.md#sym-6c6762cfd69730edf99a39a0a3259267663c61d4)
- [L922–931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L922-L931) `void DxEffectTiling::SetSeparateList ( FACELIST& pRoot, const VERTEXCOLOR& sVertex_0, const VERTEXCOLOR& sVertex_1, const VERTEXCOLOR& sVertex_2 )` → [`SetSeparateList`](../../../symbols/fd.md#sym-fd7745de0755bf3f56114eb7d98415c4b0ca7ec0)


### DxEffectTiling::MATERIALEX::~MATERIALEX — [L30–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L30-L38)

`DxEffectTiling::MATERIALEX::~MATERIALEX()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L32) **call_expression** `TextureManager::ReleaseTexture( strTexture.c_str(), pTexture )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L32) **call_expression** `strTexture.c_str()`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L34) **call_expression** `listFace.clear()`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L35) **call_expression** `listTriangle.clear()`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L37) **call_expression** `SAFE_DELETE ( m_pMeshList )`


### DxEffectTiling::SetBaseQuad — [L43–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L43-L80)

`void DxEffectTiling::SetBaseQuad ( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L47) **if_statement** `if ( !pmsMeshs->m_pLocalMesh )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L47) **return_statement** `return;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L47) **unary_expression** `!pmsMeshs->m_pLocalMesh`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L49) **assignment_expression** `m_dwVertices = pmsMeshs->m_pLocalMesh->GetNumVertices ( )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L49) **call_expression** `pmsMeshs->m_pLocalMesh->GetNumVertices ( )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L50) **assignment_expression** `m_dwFaces = pmsMeshs->m_pLocalMesh->GetNumFaces ( )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L50) **call_expression** `pmsMeshs->m_pLocalMesh->GetNumFaces ( )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L55) **call_expression** `pmsMeshs->m_pLocalMesh->LockVertexBuffer ( 0L, (VOID**)&pSrcVertices )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L55) **cast_expression** `(VOID**)&pSrcVertices`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L56) **call_expression** `pmsMeshs->m_pLocalMesh->LockIndexBuffer ( 0L, (VOID**)&pSrcIndices )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L56) **cast_expression** `(VOID**)&pSrcIndices`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L59) **assignment_expression** `m_vMax = m_vMin = pSrcVertices[0].vPos`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L59) **assignment_expression** `m_vMin = pSrcVertices[0].vPos`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L61) **binary_expression** `i<m_dwVertices`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L61) **for_statement** `for ( DWORD i=0; i<m_dwVertices; i++ )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L61) **init_declarator** `i=0`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L61) **update_expression** `i++`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L63) **assignment_expression** `m_vMax.x = (pSrcVertices[i].vPos.x > m_vMax.x) ? pSrcVertices[i].vPos.x : m_vMax.x`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L63) **binary_expression** `pSrcVertices[i].vPos.x > m_vMax.x`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L63) **conditional_expression** `(pSrcVertices[i].vPos.x > m_vMax.x) ? pSrcVertices[i].vPos.x : m_vMax.x`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L64) **assignment_expression** `m_vMax.y = (pSrcVertices[i].vPos.y > m_vMax.y) ? pSrcVertices[i].vPos.y : m_vMax.y`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L64) **binary_expression** `pSrcVertices[i].vPos.y > m_vMax.y`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L64) **conditional_expression** `(pSrcVertices[i].vPos.y > m_vMax.y) ? pSrcVertices[i].vPos.y : m_vMax.y`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L65) **assignment_expression** `m_vMax.z = (pSrcVertices[i].vPos.z > m_vMax.z) ? pSrcVertices[i].vPos.z : m_vMax.z`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L65) **binary_expression** `pSrcVertices[i].vPos.z > m_vMax.z`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L65) **conditional_expression** `(pSrcVertices[i].vPos.z > m_vMax.z) ? pSrcVertices[i].vPos.z : m_vMax.z`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L67) **assignment_expression** `m_vMin.x = (pSrcVertices[i].vPos.x < m_vMin.x) ? pSrcVertices[i].vPos.x : m_vMin.x`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L67) **binary_expression** `pSrcVertices[i].vPos.x < m_vMin.x`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L67) **conditional_expression** `(pSrcVertices[i].vPos.x < m_vMin.x) ? pSrcVertices[i].vPos.x : m_vMin.x`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L68) **assignment_expression** `m_vMin.y = (pSrcVertices[i].vPos.y < m_vMin.y) ? pSrcVertices[i].vPos.y : m_vMin.y`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L68) **binary_expression** `pSrcVertices[i].vPos.y < m_vMin.y`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L68) **conditional_expression** `(pSrcVertices[i].vPos.y < m_vMin.y) ? pSrcVertices[i].vPos.y : m_vMin.y`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L69) **assignment_expression** `m_vMin.z = (pSrcVertices[i].vPos.z < m_vMin.z) ? pSrcVertices[i].vPos.z : m_vMin.z`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L69) **binary_expression** `pSrcVertices[i].vPos.z < m_vMin.z`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L69) **conditional_expression** `(pSrcVertices[i].vPos.z < m_vMin.z) ? pSrcVertices[i].vPos.z : m_vMin.z`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L73) **call_expression** `SetPointData( pSrcVertices, pSrcIndices )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L76) **call_expression** `SetTriangleData ( pmsMeshs )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L78) **call_expression** `pmsMeshs->m_pLocalMesh->UnlockVertexBuffer ()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L79) **call_expression** `pmsMeshs->m_pLocalMesh->UnlockIndexBuffer ()`


### DxEffectTiling::SetPointData — [L82–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L82-L157)

`void DxEffectTiling::SetPointData ( VERTEX* pVertices, WORD* pIndices )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L84) **call_expression** `SAFE_DELETE_ARRAY ( m_pPoint )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L85) **assignment_expression** `m_pPoint = new POINT [ m_dwFaces*3 ]`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L85) **binary_expression** `m_dwFaces*3`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L85) **new_expression** `new POINT [ m_dwFaces*3 ]`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L91) **call_expression** `D3DXMatrixMultiply ( &matWorld, m_pmatLocal, &m_matFrameComb )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L96) **binary_expression** `i<m_dwFaces`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L96) **for_statement** `for ( DWORD i=0; i<m_dwFaces; ++i )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L96) **init_declarator** `i=0`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L96) **update_expression** `++i`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L101) **assignment_expression** `dwPoint_NUM = (i*3)+0`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L101) **binary_expression** `(i*3)+0`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L101) **binary_expression** `i*3`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L102) **assignment_expression** `dwVertex_NUM = pIndices[ dwPoint_NUM ]`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L103) **call_expression** `D3DXVec3TransformCoord ( &m_pPoint[dwPoint_NUM].vPos, &pVertices[dwVertex_NUM].vPos, &matWorld )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L104) **assignment_expression** `m_pPoint [ dwPoint_NUM ].vNor = pVertices [ dwVertex_NUM ].vNor`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L105) **assignment_expression** `m_pPoint [ dwPoint_NUM ].vTex = pVertices [ dwVertex_NUM ].vTex`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L108) **assignment_expression** `m_pPoint [ dwPoint_NUM ].dwFace_NUM = i`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L110) **assignment_expression** `dwPoint_NUM = (i*3)+1`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L110) **binary_expression** `(i*3)+1`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L110) **binary_expression** `i*3`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L111) **assignment_expression** `dwVertex_NUM = pIndices[ dwPoint_NUM ]`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L112) **call_expression** `D3DXVec3TransformCoord ( &m_pPoint[dwPoint_NUM].vPos, &pVertices[dwVertex_NUM].vPos, &matWorld )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L113) **assignment_expression** `m_pPoint [ dwPoint_NUM ].vNor = pVertices [ dwVertex_NUM ].vNor`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L114) **assignment_expression** `m_pPoint [ dwPoint_NUM ].vTex = pVertices [ dwVertex_NUM ].vTex`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L117) **assignment_expression** `m_pPoint [ dwPoint_NUM ].dwFace_NUM = i`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L119) **assignment_expression** `dwPoint_NUM = (i*3)+2`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L119) **binary_expression** `(i*3)+2`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L119) **binary_expression** `i*3`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L120) **assignment_expression** `dwVertex_NUM = pIndices[ dwPoint_NUM ]`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L121) **call_expression** `D3DXVec3TransformCoord ( &m_pPoint[dwPoint_NUM].vPos, &pVertices[dwVertex_NUM].vPos, &matWorld )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L122) **assignment_expression** `m_pPoint [ dwPoint_NUM ].vNor = pVertices [ dwVertex_NUM ].vNor`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L123) **assignment_expression** `m_pPoint [ dwPoint_NUM ].vTex = pVertices [ dwVertex_NUM ].vTex`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L126) **assignment_expression** `m_pPoint [ dwPoint_NUM ].dwFace_NUM = i`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L132) **call_expression** `m_mapFindEX.clear()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L134) **assignment_expression** `m_dwPointEX = 0L`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L135) **call_expression** `SAFE_DELETE_ARRAY ( m_pPointEX )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L136) **assignment_expression** `m_pPointEX = new POINTEX [ m_dwFaces*3 ]`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L136) **binary_expression** `m_dwFaces*3`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L136) **new_expression** `new POINTEX [ m_dwFaces*3 ]`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L138) **binary_expression** `i<m_dwFaces*3`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L138) **binary_expression** `m_dwFaces*3`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L138) **for_statement** `for ( DWORD i=0; i<m_dwFaces*3; ++i )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L138) **init_declarator** `i=0`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L138) **update_expression** `++i`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L140) **call_expression** `DxFindPoint ( m_pPoint[i].vPos, i )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L140) **if_statement** `if ( !DxFindPoint ( m_pPoint[i].vPos, i ) ) // 값이 없다면..`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L140) **unary_expression** `!DxFindPoint ( m_pPoint[i].vPos, i )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L142) **assignment_expression** `m_pPointEX [ m_dwPointEX ].pPoint = new POINTA`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L142) **new_expression** `new POINTA`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L143) **assignment_expression** `m_pPointEX [ m_dwPointEX ].pPoint->dwIndex = i`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L144) **assignment_expression** `m_pPointEX [ m_dwPointEX ].vPos = m_pPoint[i].vPos`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L146) **assignment_expression** `m_pPoint[i].dwPointEx = m_dwPointEX`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L148) **assignment_expression** `sFindEX.dwEX = m_dwPointEX`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L149) **assignment_expression** `sFindEX.vPos = m_pPointEX[m_dwPointEX].vPos`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L150) **call_expression** `m_mapFindEX.insert ( std::make_pair(sFindEX.vPos.x,sFindEX) )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L150) **call_expression** `std::make_pair(sFindEX.vPos.x,sFindEX)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L152) **update_expression** `++m_dwPointEX`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L156) **return_statement** `return;`


### DxEffectTiling::DxFindPoint — [L159–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L159-L189)

`BOOL DxEffectTiling::DxFindPoint ( D3DXVECTOR3 vPos, DWORD _dwIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L162) **binary_expression** `vPos.x-0.01f`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L162) **call_expression** `m_mapFindEX.lower_bound ( vPos.x-0.01f )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L162) **init_declarator** `iter = m_mapFindEX.lower_bound ( vPos.x-0.01f )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L163) **binary_expression** `iter!=m_mapFindEX.end()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L163) **call_expression** `m_mapFindEX.end()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L163) **for_statement** `for ( ; iter!=m_mapFindEX.end(); ++iter )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L163) **update_expression** `++iter`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L165) **assignment_expression** `vTemp = (*iter).second.vPos`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L167) **binary_expression** `((vTemp.x+0.01f)>vPos.x) && (vTemp.x<(vPos.x+0.01f))`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L167) **binary_expression** `(vTemp.x+0.01f)>vPos.x`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L167) **binary_expression** `vPos.x+0.01f`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L167) **binary_expression** `vTemp.x+0.01f`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L167) **binary_expression** `vTemp.x<(vPos.x+0.01f)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L167) **if_statement** `if ( ((vTemp.x+0.01f)>vPos.x) && (vTemp.x<(vPos.x+0.01f)) && ((vTemp.y+0.01f)>vPos.y) && (vTemp.y<(vPos.y+0.01f)) && ((vTemp.z+0.01f)>vPos.z) && (vTemp.z<(vPos.z+0.01f)) )`
- [L167–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L167-L168) **binary_expression** `((vTemp.x+0.01f)>vPos.x) && (vTemp.x<(vPos.x+0.01f)) && ((vTemp.y+0.01f)>vPos.y)`
- [L167–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L167-L168) **binary_expression** `((vTemp.x+0.01f)>vPos.x) && (vTemp.x<(vPos.x+0.01f)) && ((vTemp.y+0.01f)>vPos.y) && (vTemp.y<(vPos.y+0.01f))`
- [L167–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L167-L169) **binary_expression** `((vTemp.x+0.01f)>vPos.x) && (vTemp.x<(vPos.x+0.01f)) && ((vTemp.y+0.01f)>vPos.y) && (vTemp.y<(vPos.y+0.01f)) && ((vTemp.z+0.01f)>vPos.z)`
- [L167–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L167-L169) **binary_expression** `((vTemp.x+0.01f)>vPos.x) && (vTemp.x<(vPos.x+0.01f)) && ((vTemp.y+0.01f)>vPos.y) && (vTemp.y<(vPos.y+0.01f)) && ((vTemp.z+0.01f)>vPos.z) && (vTemp.z<(vPos.z+0.01f))`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L168) **binary_expression** `(vTemp.y+0.01f)>vPos.y`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L168) **binary_expression** `vPos.y+0.01f`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L168) **binary_expression** `vTemp.y+0.01f`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L168) **binary_expression** `vTemp.y<(vPos.y+0.01f)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L169) **binary_expression** `(vTemp.z+0.01f)>vPos.z`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L169) **binary_expression** `vPos.z+0.01f`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L169) **binary_expression** `vTemp.z+0.01f`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L169) **binary_expression** `vTemp.z<(vPos.z+0.01f)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L171) **init_declarator** `dwEX = (*iter).second.dwEX`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L173) **init_declarator** `* pNew = new POINTA`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L173) **new_expression** `new POINTA`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L174) **assignment_expression** `pNew->dwIndex = _dwIndex`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L175) **assignment_expression** `pNew->pNext = m_pPointEX [ dwEX ].pPoint`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L176) **assignment_expression** `m_pPointEX [ dwEX ].pPoint = pNew`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L178) **assignment_expression** `m_pPoint[_dwIndex].dwPointEx = dwEX`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L180) **return_statement** `return TRUE;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L182) **binary_expression** `vPos.x + 0.01f`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L182) **binary_expression** `vTemp.x > (vPos.x + 0.01f)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L182) **if_statement** `if ( vTemp.x > (vPos.x + 0.01f) )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L184) **return_statement** `return FALSE;`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L188) **return_statement** `return FALSE;`


### DxEffectTiling::SetTriangleData — [L191–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L191-L223)

`void DxEffectTiling::SetTriangleData ( DxMeshes *pmsMeshs )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L193) **assignment_expression** `m_pTriangle = new TRIANGLE [ m_dwFaces ]`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L193) **new_expression** `new TRIANGLE [ m_dwFaces ]`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L196) **call_expression** `pmsMeshs->m_pLocalMesh->GetAttributeTable ( NULL, &dwAttribTableSize )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L199) **assignment_expression** `pAttribTable = new D3DXATTRIBUTERANGE [ dwAttribTableSize ]`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L199) **new_expression** `new D3DXATTRIBUTERANGE [ dwAttribTableSize ]`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L201) **call_expression** `pmsMeshs->m_pLocalMesh->GetAttributeTable( pAttribTable, &dwAttribTableSize )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L203) **assignment_expression** `m_dwMaterials = pmsMeshs->cMaterials`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L204) **assignment_expression** `m_pMaterials = new DXMATERIAL[m_dwMaterials]`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L204) **new_expression** `new DXMATERIAL[m_dwMaterials]`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L206) **binary_expression** `i<m_dwMaterials`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L206) **for_statement** `for ( DWORD i=0; i<m_dwMaterials; i++ )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L206) **init_declarator** `i=0`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L206) **update_expression** `i++`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L208) **assignment_expression** `m_pMaterials[i].strTexture = pmsMeshs->strTextureFiles[i].GetString()`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L208) **call_expression** `pmsMeshs->strTextureFiles[i].GetString()`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L212) **binary_expression** `i<dwAttribTableSize`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L212) **for_statement** `for ( DWORD i=0; i<dwAttribTableSize; ++i )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L212) **init_declarator** `i=0`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L212) **update_expression** `++i`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L214) **assignment_expression** `dwIndex = pAttribTable[i].AttribId`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L216) **binary_expression** `j<pAttribTable[i].FaceStart+pAttribTable[i].FaceCount`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L216) **binary_expression** `pAttribTable[i].FaceStart+pAttribTable[i].FaceCount`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L216) **for_statement** `for ( DWORD j=pAttribTable[i].FaceStart; j<pAttribTable[i].FaceStart+pAttribTable[i].FaceCount; ++j )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L216) **init_declarator** `j=pAttribTable[i].FaceStart`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L216) **update_expression** `++j`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L218) **assignment_expression** `m_pTriangle[j].dwMaterial = dwIndex`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L222) **call_expression** `SAFE_DELETE_ARRAY ( pAttribTable )`


### DxEffectTiling::GetStrList — [L228–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L228-L239)

`char* DxEffectTiling::GetStrList ( DWORD i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L232) **call_expression** `m_mapMaterials.find ( i )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L232) **init_declarator** `iter = m_mapMaterials.find ( i )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L233) **binary_expression** `iter!=m_mapMaterials.end()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L233) **call_expression** `m_mapMaterials.end()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L233) **if_statement** `if ( iter!=m_mapMaterials.end() )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L235) **call_expression** `(*iter).second->strTexture.c_str()`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L235) **call_expression** `StringCchPrintf( szStrEdit, 256, "<string>", (*iter).first, (*iter).second->strTexture.c_str() )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L238) **return_statement** `return szStrEdit;`


### DxEffectTiling::SetStrList — [L241–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L241-L265)

`BOOL DxEffectTiling::SetStrList ( LPDIRECT3DDEVICEQ pd3dDevice, const char* cName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L243) **call_expression** `m_mapMaterials.begin()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L243) **init_declarator** `iter = m_mapMaterials.begin()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L244) **binary_expression** `iter!=m_mapMaterials.end()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L244) **call_expression** `m_mapMaterials.end()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L244) **for_statement** `for ( ; iter!=m_mapMaterials.end(); ++iter )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L244) **update_expression** `++iter`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L246) **call_expression** `iter->second->strTexture.c_str()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L246) **call_expression** `strcmp ( iter->second->strTexture.c_str(), cName )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L246) **if_statement** `if ( !strcmp ( iter->second->strTexture.c_str(), cName ) )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L246) **unary_expression** `!strcmp ( iter->second->strTexture.c_str(), cName )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L248) **assignment_expression** `m_dwCurTILE = iter->first`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L249) **return_statement** `return FALSE;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L253) **init_declarator** `* pMaterials = new MATERIALEX`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L253) **new_expression** `new MATERIALEX`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L255) **assignment_expression** `pMaterials->strTexture = cName`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L256) **call_expression** `TextureManager::LoadTexture ( cName, pd3dDevice, pMaterials->pTexture, 0, 0 )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L258) **assignment_expression** `pMaterials->m_bAlpha = (BOOL)TextureManager::GetTexType( cName )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L258) **call_expression** `TextureManager::GetTexType( cName )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L258) **cast_expression** `(BOOL)TextureManager::GetTexType( cName )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L260) **call_expression** `m_mapMaterials.insert ( std::make_pair(m_dwUNIQUE_NUMBER,pMaterials) )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L260) **call_expression** `std::make_pair(m_dwUNIQUE_NUMBER,pMaterials)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L262) **assignment_expression** `m_dwCurTILE = m_dwUNIQUE_NUMBER`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L264) **return_statement** `return TRUE;`


### DxEffectTiling::TileEdit — [L270–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L270-L372)

`void DxEffectTiling::TileEdit ( D3DXVECTOR3 vPickRayOrig, D3DXVECTOR3 vPickRayDir )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L277) **call_expression** `D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L277) **init_declarator** `vPos = D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L280) **init_declarator** `nCount = 0`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L281) **init_declarator** `fDistPrev = 0.f`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L290) **binary_expression** `i<m_dwFaces`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L290) **for_statement** `for( DWORD i=0; i<m_dwFaces; i++ )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L290) **init_declarator** `i=0`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L290) **update_expression** `i++`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L292) **assignment_expression** `v0 = m_pPoint[3*i+0].vPos`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L292) **binary_expression** `3*i`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L292) **binary_expression** `3*i+0`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L293) **assignment_expression** `v1 = m_pPoint[3*i+1].vPos`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L293) **binary_expression** `3*i`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L293) **binary_expression** `3*i+1`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L294) **assignment_expression** `v2 = m_pPoint[3*i+2].vPos`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L294) **binary_expression** `3*i`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L294) **binary_expression** `3*i+2`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L297) **call_expression** `DxEffectMan::GetInstance()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L297) **if_statement** `if( DxEffectMan::GetInstance().IntersectTriangle( vPickRayOrig, vPickRayDir, v0, v1, v2, &fDist, &fBary1, &fBary2 ) )`
- [L297–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L297-L298) **call_expression** `DxEffectMan::GetInstance().IntersectTriangle( vPickRayOrig, vPickRayDir, v0, v1, v2, &fDist, &fBary1, &fBary2 )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L300) **binary_expression** `(nCount==0) \|\| (fDist < fDistPrev)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L300) **binary_expression** `fDist < fDistPrev`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L300) **binary_expression** `nCount==0`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L300) **if_statement** `if( (nCount==0) \|\| (fDist < fDistPrev) )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L302) **assignment_expression** `_v0 = v0`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L303) **assignment_expression** `_v1 = v1`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L304) **assignment_expression** `_v2 = v2`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L305) **assignment_expression** `_fBary1 = fBary1`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L306) **assignment_expression** `_fBary2 = fBary2`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L308) **assignment_expression** `fDistPrev = fDist`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L311) **update_expression** `++nCount`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L315) **if_statement** `if ( nCount )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L319) **assignment_expression** `vPos = _v0 + ((_v1 - _v0)*_fBary1) + ((_v2 - _v0)*_fBary2)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L319) **binary_expression** `(_v1 - _v0)*_fBary1`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L319) **binary_expression** `(_v2 - _v0)*_fBary2`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L319) **binary_expression** `_v0 + ((_v1 - _v0)*_fBary1)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L319) **binary_expression** `_v0 + ((_v1 - _v0)*_fBary1) + ((_v2 - _v0)*_fBary2)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L319) **binary_expression** `_v1 - _v0`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L319) **binary_expression** `_v2 - _v0`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L321) **assignment_expression** `vTemp = vPos - _v0`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L321) **binary_expression** `vPos - _v0`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L322) **assignment_expression** `fDis0 = D3DXVec3Length ( &vTemp )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L322) **call_expression** `D3DXVec3Length ( &vTemp )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L324) **assignment_expression** `vTemp = vPos - _v1`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L324) **binary_expression** `vPos - _v1`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L325) **assignment_expression** `fDis1 = D3DXVec3Length ( &vTemp )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L325) **call_expression** `D3DXVec3Length ( &vTemp )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L327) **assignment_expression** `vTemp = vPos - _v2`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L327) **binary_expression** `vPos - _v2`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L328) **assignment_expression** `fDis2 = D3DXVec3Length ( &vTemp )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L328) **call_expression** `D3DXVec3Length ( &vTemp )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L330) **assignment_expression** `vPos = _v0`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L330) **binary_expression** `(fDis0<=fDis1) && (fDis0<=fDis2)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L330) **binary_expression** `fDis0<=fDis1`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L330) **binary_expression** `fDis0<=fDis2`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L330) **if_statement** `if ( (fDis0<=fDis1) && (fDis0<=fDis2) )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L331) **assignment_expression** `vPos = _v1`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L331) **binary_expression** `(fDis1<=fDis0) && (fDis1<=fDis2)`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L331) **binary_expression** `fDis1<=fDis0`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L331) **binary_expression** `fDis1<=fDis2`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L331) **if_statement** `if ( (fDis1<=fDis0) && (fDis1<=fDis2) )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L332) **assignment_expression** `vPos = _v2`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L332) **binary_expression** `(fDis2<=fDis0) && (fDis2<=fDis1)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L332) **binary_expression** `fDis2<=fDis0`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L332) **binary_expression** `fDis2<=fDis1`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L332) **if_statement** `if ( (fDis2<=fDis0) && (fDis2<=fDis1) )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L336) **binary_expression** `vPos.x-0.01f`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L336) **call_expression** `m_mapFindEX.lower_bound ( vPos.x-0.01f )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L336) **init_declarator** `iter = m_mapFindEX.lower_bound ( vPos.x-0.01f )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L337) **binary_expression** `iter!=m_mapFindEX.end()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L337) **call_expression** `m_mapFindEX.end()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L337) **for_statement** `for ( ; iter!=m_mapFindEX.end(); ++iter )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L337) **update_expression** `++iter`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L339) **assignment_expression** `vTemp = (*iter).second.vPos`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L341) **binary_expression** `((vTemp.x+0.01f)>vPos.x) && (vTemp.x<(vPos.x+0.01f))`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L341) **binary_expression** `(vTemp.x+0.01f)>vPos.x`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L341) **binary_expression** `vPos.x+0.01f`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L341) **binary_expression** `vTemp.x+0.01f`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L341) **binary_expression** `vTemp.x<(vPos.x+0.01f)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L341) **if_statement** `if ( ((vTemp.x+0.01f)>vPos.x) && (vTemp.x<(vPos.x+0.01f)) && ((vTemp.y+0.01f)>vPos.y) && (vTemp.y<(vPos.y+0.01f)) && ((vTemp.z+0.01f)>vPos.z) && (vTemp.z<(vPos.z+0.01f)) )`
- [L341–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L341-L342) **binary_expression** `((vTemp.x+0.01f)>vPos.x) && (vTemp.x<(vPos.x+0.01f)) && ((vTemp.y+0.01f)>vPos.y)`
- [L341–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L341-L342) **binary_expression** `((vTemp.x+0.01f)>vPos.x) && (vTemp.x<(vPos.x+0.01f)) && ((vTemp.y+0.01f)>vPos.y) && (vTemp.y<(vPos.y+0.01f))`
- [L341–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L341-L343) **binary_expression** `((vTemp.x+0.01f)>vPos.x) && (vTemp.x<(vPos.x+0.01f)) && ((vTemp.y+0.01f)>vPos.y) && (vTemp.y<(vPos.y+0.01f)) && ((vTemp.z+0.01f)>vPos.z)`
- [L341–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L341-L343) **binary_expression** `((vTemp.x+0.01f)>vPos.x) && (vTemp.x<(vPos.x+0.01f)) && ((vTemp.y+0.01f)>vPos.y) && (vTemp.y<(vPos.y+0.01f)) && ((vTemp.z+0.01f)>vPos.z) && (vTemp.z<(vPos.z+0.01f))`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L342) **binary_expression** `(vTemp.y+0.01f)>vPos.y`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L342) **binary_expression** `vPos.y+0.01f`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L342) **binary_expression** `vTemp.y+0.01f`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L342) **binary_expression** `vTemp.y<(vPos.y+0.01f)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L343) **binary_expression** `(vTemp.z+0.01f)>vPos.z`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L343) **binary_expression** `vPos.z+0.01f`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L343) **binary_expression** `vTemp.z+0.01f`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L343) **binary_expression** `vTemp.z<(vPos.z+0.01f)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L345) **assignment_expression** `m_dwCurPOINT = (*iter).second.dwEX`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L346) **goto_statement** `goto _RETURN;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L348) **binary_expression** `vPos.x + 0.01f`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L348) **binary_expression** `vTemp.x > (vPos.x + 0.01f)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L348) **if_statement** `if ( vTemp.x > (vPos.x + 0.01f) )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L350) **return_statement** `return;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L357) **assignment_expression** `pCur = m_pPointEX [ m_dwCurPOINT ].pPoint`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L358) **while_statement** `while ( pCur )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L360) **assignment_expression** `dwFaceNUM = m_pPoint [ pCur->dwIndex ].dwFace_NUM`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L362) **init_declarator** `bNew = TRUE`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L363) **call_expression** `m_listSelectTriangle.begin()`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L363) **init_declarator** `iter = m_listSelectTriangle.begin()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L364) **binary_expression** `iter!=m_listSelectTriangle.end()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L364) **call_expression** `m_listSelectTriangle.end()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L364) **for_statement** `for ( ; iter!=m_listSelectTriangle.end(); ++iter )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L364) **update_expression** `++iter`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L366) **assignment_expression** `bNew = FALSE`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L366) **binary_expression** `(*iter) == dwFaceNUM`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L366) **if_statement** `if ( (*iter) == dwFaceNUM )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L368) **call_expression** `m_listSelectTriangle.push_back ( dwFaceNUM )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L368) **if_statement** `if ( bNew )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L370) **assignment_expression** `pCur = pCur->pNext`


### DxEffectTiling::DxLeftMouseClick — [L374–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L374-L380)

`void DxEffectTiling::DxLeftMouseClick ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L378) **binary_expression** `m_dwFlag & USE_TEX_DRAW`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L378) **call_expression** `BlendTileSetting ()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L378) **if_statement** `if ( m_dwFlag & USE_TEX_DRAW )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L379) **binary_expression** `m_dwFlag & USE_COLOR_DRAW`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L379) **call_expression** `BaseTileSetting ()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L379) **if_statement** `if ( m_dwFlag & USE_COLOR_DRAW )`


### DxEffectTiling::BaseTileSetting — [L382–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L382-L434)

`void DxEffectTiling::BaseTileSetting ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L385) **assignment_expression** `cColor.r = m_cCurCOLOR.r + m_cCurRANDOM.r*RANDOM_POS`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L385) **binary_expression** `m_cCurCOLOR.r + m_cCurRANDOM.r*RANDOM_POS`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L385) **binary_expression** `m_cCurRANDOM.r*RANDOM_POS`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L386) **assignment_expression** `cColor.g = m_cCurCOLOR.g + m_cCurRANDOM.g*RANDOM_POS`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L386) **binary_expression** `m_cCurCOLOR.g + m_cCurRANDOM.g*RANDOM_POS`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L386) **binary_expression** `m_cCurRANDOM.g*RANDOM_POS`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L387) **assignment_expression** `cColor.b = m_cCurCOLOR.b + m_cCurRANDOM.b*RANDOM_POS`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L387) **binary_expression** `m_cCurCOLOR.b + m_cCurRANDOM.b*RANDOM_POS`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L387) **binary_expression** `m_cCurRANDOM.b*RANDOM_POS`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L389) **assignment_expression** `cColor.r = 1.f`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L389) **binary_expression** `cColor.r>1.f`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L389) **if_statement** `if ( cColor.r>1.f )`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L390) **assignment_expression** `cColor.r = 0.f`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L390) **binary_expression** `cColor.r<0.f`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L390) **if_statement** `if ( cColor.r<0.f )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L391) **assignment_expression** `cColor.g = 1.f`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L391) **binary_expression** `cColor.g>1.f`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L391) **if_statement** `if ( cColor.g>1.f )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L392) **assignment_expression** `cColor.g = 0.f`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L392) **binary_expression** `cColor.g<0.f`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L392) **if_statement** `if ( cColor.g<0.f )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L393) **assignment_expression** `cColor.b = 1.f`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L393) **binary_expression** `cColor.b>1.f`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L393) **if_statement** `if ( cColor.b>1.f )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L394) **assignment_expression** `cColor.b = 0.f`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L394) **binary_expression** `cColor.b<0.f`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L394) **if_statement** `if ( cColor.b<0.f )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L396) **binary_expression** `cColor.r*255.f`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L396) **cast_expression** `(int)(cColor.r*255.f)`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L396) **init_declarator** `R = (int)(cColor.r*255.f)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L397) **binary_expression** `cColor.g*255.f`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L397) **cast_expression** `(int)(cColor.g*255.f)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L397) **init_declarator** `G = (int)(cColor.g*255.f)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L398) **binary_expression** `cColor.b*255.f`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L398) **cast_expression** `(int)(cColor.b*255.f)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L398) **init_declarator** `B = (int)(cColor.b*255.f)`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L400) **init_declarator** `dwColor = m_pPointEX [ m_dwCurPOINT ].dwColor`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L401) **assignment_expression** `dwColor = dwColor&(0xff000000)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L401) **binary_expression** `dwColor&(0xff000000)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L402) **assignment_expression** `dwColor = dwColor + (R<<16) + (G<<8) + B`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L402) **binary_expression** `G<<8`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L402) **binary_expression** `R<<16`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L402) **binary_expression** `dwColor + (R<<16)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L402) **binary_expression** `dwColor + (R<<16) + (G<<8)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L402) **binary_expression** `dwColor + (R<<16) + (G<<8) + B`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L405) **assignment_expression** `m_pPointEX [ m_dwCurPOINT ].dwColor = dwColor`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L408) **init_declarator** `bUse = FALSE`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L412) **init_declarator** `* pPoint = m_pPointEX [ m_dwCurPOINT ].pPoint`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L413) **while_statement** `while ( pPoint )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L415) **assignment_expression** `dwFace_NUM = m_pPoint [ pPoint->dwIndex ].dwFace_NUM`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L416) **assignment_expression** `dwMaterial = m_pTriangle [ dwFace_NUM ].dwMaterial`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L418) **assignment_expression** `bUse = FALSE`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L419) **call_expression** `listTriangle.begin()`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L419) **init_declarator** `iter = listTriangle.begin()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L420) **binary_expression** `iter!=listTriangle.end()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L420) **call_expression** `listTriangle.end()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L420) **for_statement** `for ( ; iter!=listTriangle.end(); ++iter )`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L420) **update_expression** `++iter`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L422) **assignment_expression** `bUse = TRUE`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L422) **binary_expression** `(*iter) == dwMaterial`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L422) **if_statement** `if ( (*iter) == dwMaterial )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L426) **if_statement** `if ( !bUse )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L426) **unary_expression** `!bUse`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L428) **call_expression** `listTriangle.push_back ( dwMaterial )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L431) **assignment_expression** `pPoint = pPoint->pNext`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L433) **call_expression** `listTriangle.clear()`


### DxEffectTiling::BlendTileSetting — [L436–476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L436-L476)

`void DxEffectTiling::BlendTileSetting ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L438) **if_statement** `if ( !m_dwCurTILE )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L438) **return_statement** `return;`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L438) **unary_expression** `!m_dwCurTILE`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L444) **assignment_expression** `cColor.a = m_cCurCOLOR.a + m_cCurRANDOM.a*RANDOM_POS`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L444) **binary_expression** `m_cCurCOLOR.a + m_cCurRANDOM.a*RANDOM_POS`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L444) **binary_expression** `m_cCurRANDOM.a*RANDOM_POS`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L445) **assignment_expression** `cColor.a = 1.f`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L445) **binary_expression** `cColor.a>1.f`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L445) **if_statement** `if ( cColor.a>1.f )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L446) **assignment_expression** `cColor.a = 0.f`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L446) **binary_expression** `cColor.a<0.f`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L446) **if_statement** `if ( cColor.a<0.f )`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L447) **binary_expression** `cColor.a*255.f`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L447) **cast_expression** `(int)(cColor.a*255.f)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L447) **init_declarator** `A = (int)(cColor.a*255.f)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L449) **init_declarator** `dwColor = m_pPointEX [ m_dwCurPOINT ].dwColor`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L450) **assignment_expression** `dwColor = (dwColor & 0xffffff)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L450) **binary_expression** `dwColor & 0xffffff`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L451) **assignment_expression** `dwColor = dwColor + (A<<24)`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L451) **binary_expression** `A<<24`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L451) **binary_expression** `dwColor + (A<<24)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L454) **assignment_expression** `m_pPointEX [ m_dwCurPOINT ].dwMaterial = m_dwCurTILE`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L455) **assignment_expression** `m_pPointEX [ m_dwCurPOINT ].dwColor = dwColor`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L459) **call_expression** `m_mapMaterials.find ( m_dwCurTILE )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L459) **init_declarator** `iter = m_mapMaterials.find ( m_dwCurTILE )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L460) **binary_expression** `iter!=m_mapMaterials.end()`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L460) **call_expression** `m_mapMaterials.end()`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L460) **if_statement** `if ( iter!=m_mapMaterials.end() )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L462) **assignment_expression** `pCur = m_pPointEX [ m_dwCurPOINT ].pPoint`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L463) **while_statement** `while ( pCur )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L465) **assignment_expression** `dwFaceNUM = m_pPoint [ pCur->dwIndex ].dwFace_NUM`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L468) **call_expression** `CheckTriangleUSE ( iter, iterTriangle, dwFaceNUM )`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L468) **if_statement** `if ( !CheckTriangleUSE ( iter, iterTriangle, dwFaceNUM ) )`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L468) **unary_expression** `!CheckTriangleUSE ( iter, iterTriangle, dwFaceNUM )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L470) **call_expression** `(*iter).second->listTriangle.push_back ( dwFaceNUM )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L473) **assignment_expression** `pCur = pCur->pNext`


### DxEffectTiling::CheckTriangleUSE — [L478–487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L478-L487)

`BOOL DxEffectTiling::CheckTriangleUSE ( MATERIALMAP_ITER& iter, TRIANGLELIST_ITER &iterTriangle, DWORD dwFaceNUM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L480) **assignment_expression** `iterTriangle = (*iter).second->listTriangle.begin()`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L480) **call_expression** `(*iter).second->listTriangle.begin()`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L481) **binary_expression** `iterTriangle!=(*iter).second->listTriangle.end()`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L481) **call_expression** `(*iter).second->listTriangle.end()`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L481) **for_statement** `for ( ; iterTriangle!=(*iter).second->listTriangle.end(); ++iterTriangle )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L481) **update_expression** `++iterTriangle`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L483) **binary_expression** `(*iterTriangle) == dwFaceNUM`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L483) **if_statement** `if ( (*iterTriangle) == dwFaceNUM )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L483) **return_statement** `return TRUE;`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L486) **return_statement** `return FALSE;`


### DxEffectTiling::DeleteClick — [L489–528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L489-L528)

`void DxEffectTiling::DeleteClick ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L493) **init_declarator** `* pCur = m_pPointEX [ m_dwCurPOINT ].pPoint`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L494) **while_statement** `while ( pCur )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L496) **assignment_expression** `dwFaceNUM = m_pPoint [ pCur->dwIndex ].dwFace_NUM`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L497) **assignment_expression** `dwMaterial = m_pPointEX [ m_pPoint [ pCur->dwIndex ].dwPointEx ].dwMaterial`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L499) **call_expression** `m_mapMaterials.find ( dwMaterial )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L499) **init_declarator** `iter = m_mapMaterials.find ( dwMaterial )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L500) **binary_expression** `iter != m_mapMaterials.end()`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L500) **call_expression** `m_mapMaterials.end()`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L500) **if_statement** `if ( iter != m_mapMaterials.end() )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L502) **init_declarator** `bNew = TRUE`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L504) **call_expression** `(*iter).second->listTriangle.begin()`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L504) **init_declarator** `iter2 = (*iter).second->listTriangle.begin()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L505) **binary_expression** `iter2!=(*iter).second->listTriangle.end()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L505) **call_expression** `(*iter).second->listTriangle.end()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L505) **for_statement** `for ( ; iter2!=(*iter).second->listTriangle.end(); )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L507) **binary_expression** `(*iter2) == dwFaceNUM`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L507) **if_statement** `if ( (*iter2) == dwFaceNUM )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L509) **assignment_expression** `iter_Del = iter2`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L510) **update_expression** `++iter2`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L511) **call_expression** `(*iter).second->listTriangle.erase ( iter_Del )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L515) **update_expression** `++iter2`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L520) **assignment_expression** `pCur = pCur->pNext`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L523) **assignment_expression** `pCur = m_pPointEX [ m_dwCurPOINT ].pPoint`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L524) **if_statement** `if ( pCur )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L526) **assignment_expression** `m_pPointEX [ m_pPoint [ pCur->dwIndex ].dwPointEx ].dwMaterial = 0`


### DxEffectTiling::IsTriangle — [L530–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L530-L570)

`BOOL DxEffectTiling::IsTriangle ( D3DXVECTOR3 vPickRayOrig, D3DXVECTOR3 vPickRayDir )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L532) **init_declarator** `nCount = 0`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L533) **init_declarator** `fDistPrev = 0.f`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L534) **init_declarator** `bUse = FALSE`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L535) **init_declarator** `bNew = TRUE`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L541) **binary_expression** `i<m_dwFaces`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L541) **for_statement** `for( DWORD i=0; i<m_dwFaces; i++ )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L541) **init_declarator** `i=0`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L541) **update_expression** `i++`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L543) **assignment_expression** `v0 = m_pPoint[3*i+0].vPos`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L543) **binary_expression** `3*i`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L543) **binary_expression** `3*i+0`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L544) **assignment_expression** `v1 = m_pPoint[3*i+1].vPos`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L544) **binary_expression** `3*i`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L544) **binary_expression** `3*i+1`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L545) **assignment_expression** `v2 = m_pPoint[3*i+2].vPos`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L545) **binary_expression** `3*i`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L545) **binary_expression** `3*i+2`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L548) **call_expression** `DxEffectMan::GetInstance()`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L548) **if_statement** `if( DxEffectMan::GetInstance().IntersectTriangle( vPickRayOrig, vPickRayDir, v0, v1, v2, &fDist, &fBary1, &fBary2 ) )`
- [L548–549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L548-L549) **call_expression** `DxEffectMan::GetInstance().IntersectTriangle( vPickRayOrig, vPickRayDir, v0, v1, v2, &fDist, &fBary1, &fBary2 )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L551) **binary_expression** `(nCount==0) \|\| (fDist < fDistPrev)`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L551) **binary_expression** `fDist < fDistPrev`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L551) **binary_expression** `nCount==0`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L551) **if_statement** `if( (nCount==0) \|\| (fDist < fDistPrev) )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L553) **assignment_expression** `fDistPrev = fDist`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L553) **binary_expression** `nCount == 0`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L553) **if_statement** `if ( nCount == 0 )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L554) **assignment_expression** `m_dwCurTILE = m_pTriangle[i].dwMaterial`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L555) **update_expression** `++nCount`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L557) **call_expression** `m_listSelectTriangle.begin()`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L557) **init_declarator** `iter = m_listSelectTriangle.begin()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L558) **binary_expression** `iter!=m_listSelectTriangle.end()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L558) **call_expression** `m_listSelectTriangle.end()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L558) **for_statement** `for ( ; iter!=m_listSelectTriangle.end(); ++iter )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L558) **update_expression** `++iter`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L560) **assignment_expression** `bNew = FALSE`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L560) **binary_expression** `(*iter) == i`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L560) **if_statement** `if ( (*iter) == i )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L562) **call_expression** `m_listSelectTriangle.push_back ( i )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L562) **if_statement** `if ( bNew )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L564) **assignment_expression** `bUse = TRUE`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L568) **if_statement** `if ( bUse )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L568) **return_statement** `return TRUE;`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L569) **return_statement** `return FALSE;`


### DxEffectTiling::SetListBox — [L572–578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L572-L578)

`void DxEffectTiling::SetListBox ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L574) **call_expression** `SetStrList ( pd3dDevice, m_pMaterials [ m_dwCurTILE ].strTexture.c_str() )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L574) **call_expression** `m_pMaterials [ m_dwCurTILE ].strTexture.c_str()`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L574) **if_statement** `if ( SetStrList ( pd3dDevice, m_pMaterials [ m_dwCurTILE ].strTexture.c_str() ) )`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L576) **update_expression** `++m_dwUNIQUE_NUMBER`


### DxEffectTiling::DeleteColorALL — [L580–605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L580-L605)

`void DxEffectTiling::DeleteColorALL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L582) **call_expression** `m_mapMaterials.find( m_dwCurTILE )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L582) **init_declarator** `iter = m_mapMaterials.find( m_dwCurTILE )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L586) **binary_expression** `iter!=m_mapMaterials.end()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L586) **call_expression** `m_mapMaterials.end()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L586) **if_statement** `if( iter!=m_mapMaterials.end() )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L588) **init_declarator** `* pMaterialEX = (*iter).second`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L590) **call_expression** `pMaterialEX->listTriangle.begin()`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L590) **init_declarator** `iter_S = pMaterialEX->listTriangle.begin()`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L592) **binary_expression** `iter_S!=pMaterialEX->listTriangle.end()`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L592) **call_expression** `pMaterialEX->listTriangle.end()`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L592) **for_statement** `for( ; iter_S!=pMaterialEX->listTriangle.end(); ++iter_S )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L592) **update_expression** `++iter_S`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L594) **init_declarator** `dwFacesNUM = (*iter_S)`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L596) **binary_expression** `i<3`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L596) **for_statement** `for ( DWORD i=0; i<3; ++i )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L596) **init_declarator** `i=0`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L596) **update_expression** `++i`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L598) **assignment_expression** `sVertex.dwNUM = (dwFacesNUM*3) + i`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L598) **binary_expression** `(dwFacesNUM*3) + i`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L598) **binary_expression** `dwFacesNUM*3`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L599) **assignment_expression** `sVertex.dwNUM_EX = m_pPoint[sVertex.dwNUM].dwPointEx`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L601) **assignment_expression** `m_pPointEX [ sVertex.dwNUM_EX ].dwColor = 0xffffffff`


### DxEffectTiling::CreateTiles — [L610–617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L610-L617)

`void DxEffectTiling::CreateTiles ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L612) **call_expression** `m_mapMaterials.begin()`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L612) **init_declarator** `iter = m_mapMaterials.begin()`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L613) **binary_expression** `iter!=m_mapMaterials.end()`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L613) **call_expression** `m_mapMaterials.end()`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L613) **for_statement** `for ( ; iter!=m_mapMaterials.end(); ++iter )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L613) **update_expression** `++iter`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L615) **call_expression** `CreateTile ( pd3dDevice, iter )`


### DxEffectTiling::CreateTile — [L619–674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L619-L674)

`void DxEffectTiling::CreateTile ( LPDIRECT3DDEVICEQ pd3dDevice, MATERIALMAP_ITER& iterMaterial )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L621) **call_expression** `(*iterMaterial).second->listFace.clear()`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L623) **init_declarator** `Numbering = 0`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L630) **assignment_expression** `dwMaterial = (*iterMaterial).first`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L631) **init_declarator** `* pSeparateRoot = NULL`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L634) **call_expression** `(*iterMaterial).second->listTriangle.begin()`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L634) **init_declarator** `iter = (*iterMaterial).second->listTriangle.begin()`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L635) **binary_expression** `iter!=(*iterMaterial).second->listTriangle.end()`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L635) **call_expression** `(*iterMaterial).second->listTriangle.end()`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L635) **for_statement** `for ( ; iter!=(*iterMaterial).second->listTriangle.end(); )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L637) **assignment_expression** `dwFacesNUM = (*iter)`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L639) **assignment_expression** `nCount = 0`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L641) **binary_expression** `i<3`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L641) **for_statement** `for ( DWORD i=0; i<3; ++i )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L641) **init_declarator** `i=0`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L641) **update_expression** `++i`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L643) **assignment_expression** `sVertex[i].dwNUM = (dwFacesNUM*3) + i`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L643) **binary_expression** `(dwFacesNUM*3) + i`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L643) **binary_expression** `dwFacesNUM*3`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L644) **assignment_expression** `sVertex[i].bEqual = FALSE`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L646) **assignment_expression** `sVertex[i].dwNUM_EX = m_pPoint[sVertex[i].dwNUM].dwPointEx`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L647) **binary_expression** `m_pPointEX [ sVertex[i].dwNUM_EX ].dwMaterial == dwMaterial`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L647) **if_statement** `if ( m_pPointEX [ sVertex[i].dwNUM_EX ].dwMaterial == dwMaterial )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L649) **assignment_expression** `sVertex[i].bEqual = TRUE`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L650) **update_expression** `++nCount`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L654) **assignment_expression** `m_pTriangle[dwFacesNUM].bBase = TRUE`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L656) **binary_expression** `nCount==1`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L656) **call_expression** `OneSrcTriangle ( sVertex, (*iterMaterial).second->listFace )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L656) **if_statement** `if ( nCount==1 )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L657) **binary_expression** `nCount==2`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L657) **call_expression** `TwoSrcTriangle ( sVertex, (*iterMaterial).second->listFace )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L657) **if_statement** `if ( nCount==2 )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L658) **binary_expression** `nCount==3`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L658) **if_statement** `if ( nCount==3 )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L660) **assignment_expression** `m_pTriangle[dwFacesNUM].bBase = FALSE`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L661) **call_expression** `ThrSrcTriangle ( sVertex, (*iterMaterial).second->listFace )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L665) **assignment_expression** `iter_DEL = iter`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L666) **update_expression** `++iter`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L667) **call_expression** `(*iterMaterial).second->listTriangle.erase ( iter_DEL )`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L669) **continue_statement** `continue;`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L672) **update_expression** `++iter`


### DxEffectTiling::OneSrcTriangle — [L676–755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L676-L755)

`void DxEffectTiling::OneSrcTriangle ( VERTEXDATA* pData, FACELIST& pRoot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L678) **init_declarator** `bUse=FALSE`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L688) **binary_expression** `i<3`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L688) **for_statement** `for ( DWORD i=0; i<3; ++i )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L688) **init_declarator** `i=0`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L688) **update_expression** `++i`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L690) **assignment_expression** `dwCenter = pData[i].dwNUM`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L690) **if_statement** `if ( pData[i].bEqual )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L693) **if_statement** `if ( !bUse )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L693) **unary_expression** `!bUse`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L695) **assignment_expression** `dwTemp_1 = pData[i].dwNUM`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L696) **assignment_expression** `bUse = TRUE`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L698) **assignment_expression** `dwTemp_2 = pData[i].dwNUM`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L703) **assignment_expression** `sCenter.vPos = m_pPoint[dwCenter].vPos`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L704) **assignment_expression** `sCenter.vTex = m_pPoint[dwCenter].vTex`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L705) **assignment_expression** `sTemp_1.vPos = m_pPoint[dwTemp_1].vPos`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L706) **assignment_expression** `sTemp_1.vTex = m_pPoint[dwTemp_1].vTex`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L707) **assignment_expression** `sTemp_2.vPos = m_pPoint[dwTemp_2].vPos`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L708) **assignment_expression** `sTemp_2.vTex = m_pPoint[dwTemp_2].vTex`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L710) **assignment_expression** `sTemp_1.vPos = (sTemp_1.vPos-sCenter.vPos)*0.5f`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L710) **binary_expression** `(sTemp_1.vPos-sCenter.vPos)*0.5f`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L710) **binary_expression** `sTemp_1.vPos-sCenter.vPos`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L711) **assignment_expression** `sTemp_1.vPos = sCenter.vPos + sTemp_1.vPos`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L711) **binary_expression** `sCenter.vPos + sTemp_1.vPos`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L712) **assignment_expression** `sTemp_2.vPos = (sTemp_2.vPos-sCenter.vPos)*0.5f`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L712) **binary_expression** `(sTemp_2.vPos-sCenter.vPos)*0.5f`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L712) **binary_expression** `sTemp_2.vPos-sCenter.vPos`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L713) **assignment_expression** `sTemp_2.vPos = sCenter.vPos + sTemp_2.vPos`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L713) **binary_expression** `sCenter.vPos + sTemp_2.vPos`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L715) **assignment_expression** `sTemp_1.vTex = (sTemp_1.vTex-sCenter.vTex)*0.5f`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L715) **binary_expression** `(sTemp_1.vTex-sCenter.vTex)*0.5f`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L715) **binary_expression** `sTemp_1.vTex-sCenter.vTex`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L716) **assignment_expression** `sTemp_1.vTex = sCenter.vTex + sTemp_1.vTex`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L716) **binary_expression** `sCenter.vTex + sTemp_1.vTex`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L717) **assignment_expression** `sTemp_2.vTex = (sTemp_2.vTex-sCenter.vTex)*0.5f`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L717) **binary_expression** `(sTemp_2.vTex-sCenter.vTex)*0.5f`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L717) **binary_expression** `sTemp_2.vTex-sCenter.vTex`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L718) **assignment_expression** `sTemp_2.vTex = sCenter.vTex + sTemp_2.vTex`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L718) **binary_expression** `sCenter.vTex + sTemp_2.vTex`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L722) **init_declarator** `Numbering = 0`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L726) **init_declarator** `dwColor = m_pPointEX [ m_pPoint[dwCenter].dwPointEx ].dwColor`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L727) **binary_expression** `dwColor&0xffffff`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L727) **init_declarator** `dwColor_NOALPHA = (dwColor&0xffffff)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L729) **binary_expression** `i<3`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L729) **for_statement** `for ( DWORD i=0; i<3; ++i )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L729) **init_declarator** `i=0`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L729) **update_expression** `++i`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L731) **assignment_expression** `dwVertexNUM = pData[i].dwNUM`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L732) **assignment_expression** `sVertex[Numbering].vPos = m_pPoint[dwVertexNUM].vPos`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L733) **assignment_expression** `sVertex[Numbering].vNor = m_pPoint[dwVertexNUM].vNor`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L734) **assignment_expression** `sVertex[Numbering].dwColor = dwColor`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L735) **assignment_expression** `sVertex[Numbering].vTex = m_pPoint[dwVertexNUM].vTex`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L737) **binary_expression** `dwVertexNUM==dwTemp_1`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L737) **if_statement** `if ( dwVertexNUM==dwTemp_1 )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L739) **assignment_expression** `sVertex[Numbering].dwColor = dwColor_NOALPHA`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L740) **assignment_expression** `sVertex[Numbering].vPos = sTemp_1.vPos`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L741) **assignment_expression** `sVertex[Numbering].vTex = sTemp_1.vTex`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L743) **binary_expression** `dwVertexNUM==dwTemp_2`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L743) **if_statement** `if ( dwVertexNUM==dwTemp_2 )`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L745) **assignment_expression** `sVertex[Numbering].dwColor = dwColor_NOALPHA`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L746) **assignment_expression** `sVertex[Numbering].vPos = sTemp_2.vPos`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L747) **assignment_expression** `sVertex[Numbering].vTex = sTemp_2.vTex`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L750) **update_expression** `++Numbering`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L754) **call_expression** `SetSeparateList ( pRoot, sVertex[0], sVertex[1], sVertex[2] )`


### DxEffectTiling::TwoSrcTriangle — [L757–899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L757-L899)

`void DxEffectTiling::TwoSrcTriangle ( VERTEXDATA* pData, FACELIST& pRoot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L759) **init_declarator** `bCCW=TRUE`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L760) **init_declarator** `bUse=FALSE`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L770) **binary_expression** `i<3`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L770) **for_statement** `for ( DWORD i=0; i<3; ++i )`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L770) **init_declarator** `i=0`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L770) **update_expression** `++i`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L772) **if_statement** `if ( !pData[i].bEqual )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L772) **unary_expression** `!pData[i].bEqual`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L774) **assignment_expression** `dwCenter = pData[i].dwNUM`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L775) **assignment_expression** `bCCW=FALSE`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L775) **binary_expression** `i==1`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L775) **if_statement** `if ( i==1 )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L779) **if_statement** `if ( !bUse )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L779) **unary_expression** `!bUse`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L781) **assignment_expression** `dwTemp_1 = pData[i].dwNUM`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L782) **assignment_expression** `bUse = TRUE`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L784) **assignment_expression** `dwTemp_2 = pData[i].dwNUM`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L789) **assignment_expression** `sCenter.vPos = m_pPoint[dwCenter].vPos`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L790) **assignment_expression** `sCenter.vTex = m_pPoint[dwCenter].vTex`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L791) **assignment_expression** `sTemp_1.vPos = m_pPoint[dwTemp_1].vPos`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L792) **assignment_expression** `sTemp_1.vTex = m_pPoint[dwTemp_1].vTex`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L793) **assignment_expression** `sTemp_2.vPos = m_pPoint[dwTemp_2].vPos`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L794) **assignment_expression** `sTemp_2.vTex = m_pPoint[dwTemp_2].vTex`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L796) **assignment_expression** `sTemp_1.vPos = (sTemp_1.vPos-sCenter.vPos)*0.5f`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L796) **binary_expression** `(sTemp_1.vPos-sCenter.vPos)*0.5f`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L796) **binary_expression** `sTemp_1.vPos-sCenter.vPos`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L797) **assignment_expression** `sTemp_1.vPos = sCenter.vPos + sTemp_1.vPos`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L797) **binary_expression** `sCenter.vPos + sTemp_1.vPos`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L798) **assignment_expression** `sTemp_2.vPos = (sTemp_2.vPos-sCenter.vPos)*0.5f`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L798) **binary_expression** `(sTemp_2.vPos-sCenter.vPos)*0.5f`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L798) **binary_expression** `sTemp_2.vPos-sCenter.vPos`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L799) **assignment_expression** `sTemp_2.vPos = sCenter.vPos + sTemp_2.vPos`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L799) **binary_expression** `sCenter.vPos + sTemp_2.vPos`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L801) **assignment_expression** `sTemp_1.vTex = (sTemp_1.vTex-sCenter.vTex)*0.5f`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L801) **binary_expression** `(sTemp_1.vTex-sCenter.vTex)*0.5f`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L801) **binary_expression** `sTemp_1.vTex-sCenter.vTex`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L802) **assignment_expression** `sTemp_1.vTex = sCenter.vTex + sTemp_1.vTex`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L802) **binary_expression** `sCenter.vTex + sTemp_1.vTex`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L803) **assignment_expression** `sTemp_2.vTex = (sTemp_2.vTex-sCenter.vTex)*0.5f`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L803) **binary_expression** `(sTemp_2.vTex-sCenter.vTex)*0.5f`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L803) **binary_expression** `sTemp_2.vTex-sCenter.vTex`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L804) **assignment_expression** `sTemp_2.vTex = sCenter.vTex + sTemp_2.vTex`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L804) **binary_expression** `sCenter.vTex + sTemp_2.vTex`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L806) **init_declarator** `dwColor1 = m_pPointEX [ m_pPoint[dwTemp_1].dwPointEx ].dwColor`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L807) **init_declarator** `dwColor2 = m_pPointEX [ m_pPoint[dwTemp_2].dwPointEx ].dwColor`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L808) **assignment_expression** `dwColor1 = (dwColor1&0xffffff)`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L808) **binary_expression** `dwColor1&0xffffff`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L809) **assignment_expression** `dwColor2 = (dwColor2&0xffffff)`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L809) **binary_expression** `dwColor2&0xffffff`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L811) **init_declarator** `Numbering = 0`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L815) **if_statement** `if ( bCCW )`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L817) **assignment_expression** `sVertex[Numbering].vPos = sTemp_1.vPos`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L818) **assignment_expression** `sVertex[Numbering].vNor = m_pPoint[dwCenter].vNor`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L819) **assignment_expression** `sVertex[Numbering].dwColor = dwColor1`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L820) **assignment_expression** `sVertex[Numbering].vTex = sTemp_1.vTex`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L821) **update_expression** `++Numbering`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L823) **assignment_expression** `sVertex[Numbering].vPos = m_pPoint[dwTemp_1].vPos`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L824) **assignment_expression** `sVertex[Numbering].vNor = m_pPoint[dwTemp_1].vNor`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L825) **assignment_expression** `sVertex[Numbering].dwColor = m_pPointEX [ m_pPoint[dwTemp_1].dwPointEx ].dwColor`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L826) **assignment_expression** `sVertex[Numbering].vTex = m_pPoint[dwTemp_1].vTex`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L827) **update_expression** `++Numbering`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L829) **assignment_expression** `sVertex[Numbering].vPos = sTemp_2.vPos`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L830) **assignment_expression** `sVertex[Numbering].vNor = m_pPoint[dwCenter].vNor`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L831) **assignment_expression** `sVertex[Numbering].dwColor = dwColor2`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L832) **assignment_expression** `sVertex[Numbering].vTex = sTemp_2.vTex`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L833) **update_expression** `++Numbering`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L837) **assignment_expression** `sVertex[Numbering].vPos = m_pPoint[dwTemp_1].vPos`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L838) **assignment_expression** `sVertex[Numbering].vNor = m_pPoint[dwTemp_1].vNor`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L839) **assignment_expression** `sVertex[Numbering].dwColor = m_pPointEX [ m_pPoint[dwTemp_1].dwPointEx ].dwColor`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L840) **assignment_expression** `sVertex[Numbering].vTex = m_pPoint[dwTemp_1].vTex`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L841) **update_expression** `++Numbering`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L843) **assignment_expression** `sVertex[Numbering].vPos = m_pPoint[dwTemp_2].vPos`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L844) **assignment_expression** `sVertex[Numbering].vNor = m_pPoint[dwTemp_2].vNor`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L845) **assignment_expression** `sVertex[Numbering].dwColor = m_pPointEX [ m_pPoint[dwTemp_2].dwPointEx ].dwColor`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L846) **assignment_expression** `sVertex[Numbering].vTex = m_pPoint[dwTemp_2].vTex`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L847) **update_expression** `++Numbering`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L849) **assignment_expression** `sVertex[Numbering].vPos = sTemp_2.vPos`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L850) **assignment_expression** `sVertex[Numbering].vNor = m_pPoint[dwCenter].vNor`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L851) **assignment_expression** `sVertex[Numbering].dwColor = dwColor2`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp#L852) **assignment_expression** `sVertex[Numbering].vTex = sTemp_2.vTex`
