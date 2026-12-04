# RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp — part 1

[Back to file index](DXUTMesh.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L9) `dxfile.h` — basename-candidate: [RanSource/Tik/DXInclude/dxfile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxfile.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L10) `rmxfguid.h` — basename-candidate: [RanSource/Tik/DXInclude/rmxfguid.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/rmxfguid.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L11) `rmxftmpl.h` — basename-candidate: [RanSource/Tik/DXInclude/rmxftmpl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/rmxftmpl.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L12) `DXUTMesh.h` — relative-exact: [RanSource/Lib_Engine/DxCommon9/DXUTMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h)


## Conditional compilation and directives
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L13) `#undef min`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L14) `#undef max`


## Function list
- [L23–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L23-L32) `CDXUTMesh::CDXUTMesh( LPCWSTR strName )` → [`CDXUTMesh`](../../../symbols/fd.md#sym-fdc67f8a10aaa315050e50ab98f109713705e5f3)
- [L41–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L41-L44) `CDXUTMesh::~CDXUTMesh()` → [`~CDXUTMesh`](../../../symbols/9d.md#sym-9d6120572460ad60aee23d468a822958f4b92ebc)
- [L53–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L53-L94) `HRESULT CDXUTMesh::Create( LPDIRECT3DDEVICEQ pd3dDevice, LPCWSTR strFilename )` → [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L103–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L103-L134) `HRESULT CDXUTMesh::Create( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXFILEDATA pFileData )` → [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L137–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L137-L227) `HRESULT CDXUTMesh::CreateMaterials( LPCWSTR strPath, IDirect3DDevice9 *pd3dDevice, ID3DXBuffer *pAdjacencyBuffer, ID3DXBuffer *pMtrlBuffer )` → [`CreateMaterials`](../../../symbols/a9.md#sym-a9c1668215946e65a6946b222046beb03846210a)
- [L233–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L233-L276) `HRESULT CDXUTMesh::SetFVF( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwFVF )` → [`SetFVF`](../../../symbols/f3.md#sym-f3c1be28672d35b31c7e6db4869eaff18e8014fd)
- [L286–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L286-L360) `HRESULT CDXUTMesh::SetVertexDecl( LPDIRECT3DDEVICEQ pd3dDevice, const D3DVERTEXELEMENT9 *pDecl )` → [`SetVertexDecl`](../../../symbols/a6.md#sym-a62c54660d3059596280f1065ccd003a922b3dec)
- [L369–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L369-L382) `HRESULT CDXUTMesh::RestoreDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L391–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L391-L396) `HRESULT CDXUTMesh::InvalidateDeviceObjects()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L405–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L405-L418) `HRESULT CDXUTMesh::Destroy()` → [`Destroy`](../../../symbols/57.md#sym-577ef7dc1516f4b3c43ddbe63327a8a039a0edec)
- [L427–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L427-L465) `HRESULT CDXUTMesh::Render( LPDIRECT3DDEVICEQ pd3dDevice, bool bDrawOpaqueSubsets, bool bDrawAlphaSubsets )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L474–561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L474-L561) `HRESULT CDXUTMesh::Render( ID3DXEffect *pEffect, D3DXHANDLE hTexture, D3DXHANDLE hDiffuse, D3DXHANDLE hAmbient, D3DXHANDLE hSpecular, D3DXHANDLE hEmissive, D3DXHANDLE hPower, bool bDrawOpaqueSubsets, bool bDrawAlphaSubsets )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L570–578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L570-L578) `CDXUTMeshFrame::CDXUTMeshFrame( LPCWSTR strName )` → [`CDXUTMeshFrame`](../../../symbols/e5.md#sym-e5598ee0b113e520620e9313a125c7d55153ffc4)
- [L587–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L587-L591) `CDXUTMeshFrame::~CDXUTMeshFrame()` → [`~CDXUTMeshFrame`](../../../symbols/10.md#sym-105d51a25e4a35b316a2e0f6ce199fb7f4b9978a)
- [L600–611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L600-L611) `bool CDXUTMeshFrame::EnumMeshes( bool (*EnumMeshCB)(CDXUTMesh*,void*), void* pContext )` → [`EnumMeshes`](../../../symbols/8f.md#sym-8f4f6504cb9554b894c1bc525673f0986aa571be)
- [L620–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L620-L637) `CDXUTMesh* CDXUTMeshFrame::FindMesh( LPCWSTR strMeshName )` → [`FindMesh`](../../../symbols/74.md#sym-74fa7b3d2e488d6eef198f22b3da052aad38241f)
- [L646–662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L646-L662) `CDXUTMeshFrame* CDXUTMeshFrame::FindFrame( LPCWSTR strFrameName )` → [`FindFrame`](../../../symbols/c9.md#sym-c9eddb2a5ed2565958475def495bcd6fee3ef9c6)
- [L671–682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L671-L682) `HRESULT CDXUTMeshFrame::Destroy()` → [`Destroy`](../../../symbols/57.md#sym-577ef7dc1516f4b3c43ddbe63327a8a039a0edec)
- [L691–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L691-L697) `HRESULT CDXUTMeshFrame::RestoreDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L706–712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L706-L712) `HRESULT CDXUTMeshFrame::InvalidateDeviceObjects()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L721–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L721-L749) `HRESULT CDXUTMeshFrame::Render( LPDIRECT3DDEVICEQ pd3dDevice, bool bDrawOpaqueSubsets, bool bDrawAlphaSubsets, D3DXMATRIX* pmatWorldMatrix )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L758–827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L758-L827) `HRESULT CDXUTMeshFile::LoadFrame( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXFILEDATA pFileData, CDXUTMeshFrame* pParentFrame )` → [`LoadFrame`](../../../symbols/95.md#sym-95bfd54f072854c07b146816bb8dc8586c1e7ef2)
- [L836–862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L836-L862) `HRESULT CDXUTMeshFile::LoadMesh( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXFILEDATA pFileData, CDXUTMeshFrame* pParentFrame )` → [`LoadMesh`](../../../symbols/b5.md#sym-b51024b1652edae9b153a424ca75e9cc1593f675)
- [L871–937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L871-L937) `HRESULT CDXUTMeshFile::CreateFromResource( LPDIRECT3DDEVICEQ pd3dDevice, LPCWSTR strResource, LPCWSTR strType )` → [`CreateFromResource`](../../../symbols/b5.md#sym-b56019038a794fdd8db036b7dea264ec08b6334a)
- [L946–1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L946-L1008) `HRESULT CDXUTMeshFile::Create( LPDIRECT3DDEVICEQ pd3dDevice, LPCWSTR strFilename )` → [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L1017–1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1017-L1052) `HRESULT CDXUTMeshFile::Render( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX* pmatWorldMatrix )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)


### CDXUTMesh::CDXUTMesh — [L23–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L23-L32)

`CDXUTMesh::CDXUTMesh( LPCWSTR strName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L25) **call_expression** `StringCchCopyW( m_strName, 512, strName )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L26) **assignment_expression** `m_pSysMemMesh = NULL`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L27) **assignment_expression** `m_pLocalMesh = NULL`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L28) **assignment_expression** `m_dwNumMaterials = 0L`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L29) **assignment_expression** `m_pMaterials = NULL`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L30) **assignment_expression** `m_pTextures = NULL`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L31) **assignment_expression** `m_bUseMaterials = TRUE`


### CDXUTMesh::~CDXUTMesh — [L41–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L41-L44)

`CDXUTMesh::~CDXUTMesh()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L43) **call_expression** `Destroy()`


### CDXUTMesh::Create — [L53–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L53-L94)

`HRESULT CDXUTMesh::Create( LPDIRECT3DDEVICEQ pd3dDevice, LPCWSTR strFilename )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L56) **init_declarator** `pAdjacencyBuffer = NULL`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L57) **init_declarator** `pMtrlBuffer = NULL`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L61) **binary_expression** `sizeof(strPath) / sizeof(WCHAR)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L61) **call_expression** `DXUTFindDXSDKMediaFileCch( strPath, sizeof(strPath) / sizeof(WCHAR), strFilename )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L61) **sizeof_expression** `sizeof(WCHAR)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L61) **sizeof_expression** `sizeof(strPath)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L64) **if_statement** `if( FAILED( hr = D3DXLoadMeshFromXW( strPath, D3DXMESH_SYSTEMMEM, pd3dDevice, &pAdjacencyBuffer, &pMtrlBuffer, NULL, &m_dwNumMaterials, &m_pSysMemMesh ) ) )`
- [L64–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L64-L66) **assignment_expression** `hr = D3DXLoadMeshFromXW( strPath, D3DXMESH_SYSTEMMEM, pd3dDevice, &pAdjacencyBuffer, &pMtrlBuffer, NULL, &m_dwNumMaterials, &m_pSysMemMesh )`
- [L64–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L64-L66) **call_expression** `D3DXLoadMeshFromXW( strPath, D3DXMESH_SYSTEMMEM, pd3dDevice, &pAdjacencyBuffer, &pMtrlBuffer, NULL, &m_dwNumMaterials, &m_pSysMemMesh )`
- [L64–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L64-L66) **call_expression** `FAILED( hr = D3DXLoadMeshFromXW( strPath, D3DXMESH_SYSTEMMEM, pd3dDevice, &pAdjacencyBuffer, &pMtrlBuffer, NULL, &m_dwNumMaterials, &m_pSysMemMesh ) )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L68) **return_statement** `return hr;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L72) **if_statement** `if( FAILED( hr = m_pSysMemMesh->OptimizeInplace( D3DXMESHOPT_COMPACT \| D3DXMESHOPT_ATTRSORT \| D3DXMESHOPT_VERTEXCACHE, (DWORD*)pAdjacencyBuffer->GetBufferPointer(), NULL, NULL, NULL ) ) )`
- [L72–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L72-L74) **assignment_expression** `hr = m_pSysMemMesh->OptimizeInplace( D3DXMESHOPT_COMPACT \| D3DXMESHOPT_ATTRSORT \| D3DXMESHOPT_VERTEXCACHE, (DWORD*)pAdjacencyBuffer->GetBufferPointer(), NULL, NULL, NULL )`
- [L72–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L72-L74) **call_expression** `FAILED( hr = m_pSysMemMesh->OptimizeInplace( D3DXMESHOPT_COMPACT \| D3DXMESHOPT_ATTRSORT \| D3DXMESHOPT_VERTEXCACHE, (DWORD*)pAdjacencyBuffer->GetBufferPointer(), NULL, NULL, NULL ) )`
- [L72–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L72-L74) **call_expression** `m_pSysMemMesh->OptimizeInplace( D3DXMESHOPT_COMPACT \| D3DXMESHOPT_ATTRSORT \| D3DXMESHOPT_VERTEXCACHE, (DWORD*)pAdjacencyBuffer->GetBufferPointer(), NULL, NULL, NULL )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L73) **binary_expression** `D3DXMESHOPT_COMPACT \| D3DXMESHOPT_ATTRSORT`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L73) **binary_expression** `D3DXMESHOPT_COMPACT \| D3DXMESHOPT_ATTRSORT \| D3DXMESHOPT_VERTEXCACHE`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L74) **call_expression** `pAdjacencyBuffer->GetBufferPointer()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L74) **cast_expression** `(DWORD*)pAdjacencyBuffer->GetBufferPointer()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L76) **call_expression** `SAFE_RELEASE( pAdjacencyBuffer )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L77) **call_expression** `SAFE_RELEASE( pMtrlBuffer )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L78) **return_statement** `return hr;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L82) **call_expression** `wcsrchr( strPath, L"<string>" )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L82) **init_declarator** `*pLastBSlash = wcsrchr( strPath, L"<string>" )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L83) **if_statement** `if( pLastBSlash )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L84) **assignment_expression** `*(pLastBSlash + 1) = L"<string>"`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L84) **binary_expression** `pLastBSlash + 1`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L86) **assignment_expression** `*strPath = L"<string>"`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L88) **assignment_expression** `hr = CreateMaterials( strPath, pd3dDevice, pAdjacencyBuffer, pMtrlBuffer )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L88) **call_expression** `CreateMaterials( strPath, pd3dDevice, pAdjacencyBuffer, pMtrlBuffer )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L90) **call_expression** `SAFE_RELEASE( pAdjacencyBuffer )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L91) **call_expression** `SAFE_RELEASE( pMtrlBuffer )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L93) **return_statement** `return hr;`


### CDXUTMesh::Create — [L103–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L103-L134)

`HRESULT CDXUTMesh::Create( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXFILEDATA pFileData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L106) **init_declarator** `pMtrlBuffer = NULL`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L107) **init_declarator** `pAdjacencyBuffer = NULL`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L111) **if_statement** `if( FAILED( hr = D3DXLoadMeshFromXof( pFileData, D3DXMESH_SYSTEMMEM, pd3dDevice, &pAdjacencyBuffer, &pMtrlBuffer, NULL, &m_dwNumMaterials, &m_pSysMemMesh ) ) )`
- [L111–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L111-L113) **assignment_expression** `hr = D3DXLoadMeshFromXof( pFileData, D3DXMESH_SYSTEMMEM, pd3dDevice, &pAdjacencyBuffer, &pMtrlBuffer, NULL, &m_dwNumMaterials, &m_pSysMemMesh )`
- [L111–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L111-L113) **call_expression** `D3DXLoadMeshFromXof( pFileData, D3DXMESH_SYSTEMMEM, pd3dDevice, &pAdjacencyBuffer, &pMtrlBuffer, NULL, &m_dwNumMaterials, &m_pSysMemMesh )`
- [L111–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L111-L113) **call_expression** `FAILED( hr = D3DXLoadMeshFromXof( pFileData, D3DXMESH_SYSTEMMEM, pd3dDevice, &pAdjacencyBuffer, &pMtrlBuffer, NULL, &m_dwNumMaterials, &m_pSysMemMesh ) )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L115) **return_statement** `return hr;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L119) **if_statement** `if( FAILED( hr = m_pSysMemMesh->OptimizeInplace( D3DXMESHOPT_COMPACT \| D3DXMESHOPT_ATTRSORT \| D3DXMESHOPT_VERTEXCACHE, (DWORD*)pAdjacencyBuffer->GetBufferPointer(), NULL, NULL, NULL ) ) )`
- [L119–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L119-L121) **assignment_expression** `hr = m_pSysMemMesh->OptimizeInplace( D3DXMESHOPT_COMPACT \| D3DXMESHOPT_ATTRSORT \| D3DXMESHOPT_VERTEXCACHE, (DWORD*)pAdjacencyBuffer->GetBufferPointer(), NULL, NULL, NULL )`
- [L119–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L119-L121) **call_expression** `FAILED( hr = m_pSysMemMesh->OptimizeInplace( D3DXMESHOPT_COMPACT \| D3DXMESHOPT_ATTRSORT \| D3DXMESHOPT_VERTEXCACHE, (DWORD*)pAdjacencyBuffer->GetBufferPointer(), NULL, NULL, NULL ) )`
- [L119–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L119-L121) **call_expression** `m_pSysMemMesh->OptimizeInplace( D3DXMESHOPT_COMPACT \| D3DXMESHOPT_ATTRSORT \| D3DXMESHOPT_VERTEXCACHE, (DWORD*)pAdjacencyBuffer->GetBufferPointer(), NULL, NULL, NULL )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L120) **binary_expression** `D3DXMESHOPT_COMPACT \| D3DXMESHOPT_ATTRSORT`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L120) **binary_expression** `D3DXMESHOPT_COMPACT \| D3DXMESHOPT_ATTRSORT \| D3DXMESHOPT_VERTEXCACHE`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L121) **call_expression** `pAdjacencyBuffer->GetBufferPointer()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L121) **cast_expression** `(DWORD*)pAdjacencyBuffer->GetBufferPointer()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L123) **call_expression** `SAFE_RELEASE( pAdjacencyBuffer )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L124) **call_expression** `SAFE_RELEASE( pMtrlBuffer )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L125) **return_statement** `return hr;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L128) **assignment_expression** `hr = CreateMaterials( L"<string>", pd3dDevice, pAdjacencyBuffer, pMtrlBuffer )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L128) **call_expression** `CreateMaterials( L"<string>", pd3dDevice, pAdjacencyBuffer, pMtrlBuffer )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L130) **call_expression** `SAFE_RELEASE( pAdjacencyBuffer )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L131) **call_expression** `SAFE_RELEASE( pMtrlBuffer )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L133) **return_statement** `return hr;`


### CDXUTMesh::CreateMaterials — [L137–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L137-L227)

`HRESULT CDXUTMesh::CreateMaterials( LPCWSTR strPath, IDirect3DDevice9 *pd3dDevice, ID3DXBuffer *pAdjacencyBuffer, ID3DXBuffer *pMtrlBuffer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L141) **binary_expression** `m_dwNumMaterials > 0`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L141) **binary_expression** `pMtrlBuffer && m_dwNumMaterials > 0`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L141) **if_statement** `if( pMtrlBuffer && m_dwNumMaterials > 0 )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L144) **call_expression** `pMtrlBuffer->GetBufferPointer()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L144) **cast_expression** `(D3DXMATERIAL*)pMtrlBuffer->GetBufferPointer()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L144) **init_declarator** `* d3dxMtrls = (D3DXMATERIAL*)pMtrlBuffer->GetBufferPointer()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L145) **assignment_expression** `m_pMaterials = new D3DMATERIALQ[m_dwNumMaterials]`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L145) **new_expression** `new D3DMATERIALQ[m_dwNumMaterials]`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L146) **binary_expression** `m_pMaterials == NULL`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L146) **if_statement** `if( m_pMaterials == NULL )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L147) **return_statement** `return E_OUTOFMEMORY;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L148) **assignment_expression** `m_pTextures = new LPDIRECT3DBASETEXTURE9[m_dwNumMaterials]`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L148) **new_expression** `new LPDIRECT3DBASETEXTURE9[m_dwNumMaterials]`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L149) **binary_expression** `m_pTextures == NULL`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L149) **if_statement** `if( m_pTextures == NULL )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L150) **return_statement** `return E_OUTOFMEMORY;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L153) **binary_expression** `i<m_dwNumMaterials`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L153) **for_statement** `for( DWORD i=0; i<m_dwNumMaterials; i++ )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L153) **init_declarator** `i=0`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L153) **update_expression** `i++`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L156) **assignment_expression** `m_pMaterials[i] = d3dxMtrls[i].MatD3D`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L157) **assignment_expression** `m_pTextures[i] = NULL`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L160) **if_statement** `if( d3dxMtrls[i].pTextureFilename )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L167) **call_expression** `MultiByteToWideChar( CP_ACP, 0, d3dxMtrls[i].pTextureFilename, -1, strTextureTemp, MAX_PATH )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L168) **assignment_expression** `strTextureTemp[MAX_PATH-1] = 0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L168) **binary_expression** `MAX_PATH-1`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L170) **call_expression** `StringCchCopyW( strTexture, MAX_PATH, strPath )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L171) **call_expression** `StringCchCatW( strTexture, MAX_PATH, strTextureTemp )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L174) **call_expression** `D3DXGetImageInfoFromFileW( strTexture, &ImgInfo )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L174) **call_expression** `FAILED( D3DXGetImageInfoFromFileW( strTexture, &ImgInfo ) )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L174) **if_statement** `if( FAILED( D3DXGetImageInfoFromFileW( strTexture, &ImgInfo ) ) )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L177) **call_expression** `DXUTFindDXSDKMediaFileCch( strTexture, MAX_PATH, strTextureTemp )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L177) **call_expression** `FAILED( DXUTFindDXSDKMediaFileCch( strTexture, MAX_PATH, strTextureTemp ) )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L177) **if_statement** `if( FAILED( DXUTFindDXSDKMediaFileCch( strTexture, MAX_PATH, strTextureTemp ) ) )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L178) **continue_statement** `continue;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L180) **call_expression** `D3DXGetImageInfoFromFileW( strTexture, &ImgInfo )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L184) **switch_statement** `switch( ImgInfo.ResourceType )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L186) **case_statement** `case D3DRTYPE_TEXTURE`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L189) **call_expression** `D3DXCreateTextureFromFileW( pd3dDevice, strTexture, &pTex )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L189) **call_expression** `SUCCEEDED( D3DXCreateTextureFromFileW( pd3dDevice, strTexture, &pTex ) )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L189) **if_statement** `if( SUCCEEDED( D3DXCreateTextureFromFileW( pd3dDevice, strTexture, &pTex ) ) )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L192) **call_expression** `pTex->QueryInterface( IID_IDirect3DBaseTexture9, (LPVOID*)&m_pTextures[i] )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L192) **cast_expression** `(LPVOID*)&m_pTextures[i]`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L194) **call_expression** `pTex->Release()`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L196) **break_statement** `break;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L198) **case_statement** `case D3DRTYPE_CUBETEXTURE`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L201) **call_expression** `D3DXCreateCubeTextureFromFileW( pd3dDevice, strTexture, &pTex )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L201) **call_expression** `SUCCEEDED( D3DXCreateCubeTextureFromFileW( pd3dDevice, strTexture, &pTex ) )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L201) **if_statement** `if( SUCCEEDED( D3DXCreateCubeTextureFromFileW( pd3dDevice, strTexture, &pTex ) ) )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L204) **call_expression** `pTex->QueryInterface( IID_IDirect3DBaseTexture9, (LPVOID*)&m_pTextures[i] )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L204) **cast_expression** `(LPVOID*)&m_pTextures[i]`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L206) **call_expression** `pTex->Release()`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L208) **break_statement** `break;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L210) **case_statement** `case D3DRTYPE_VOLUMETEXTURE`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L213) **call_expression** `D3DXCreateVolumeTextureFromFileW( pd3dDevice, strTexture, &pTex )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L213) **call_expression** `SUCCEEDED( D3DXCreateVolumeTextureFromFileW( pd3dDevice, strTexture, &pTex ) )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L213) **if_statement** `if( SUCCEEDED( D3DXCreateVolumeTextureFromFileW( pd3dDevice, strTexture, &pTex ) ) )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L216) **call_expression** `pTex->QueryInterface( IID_IDirect3DBaseTexture9, (LPVOID*)&m_pTextures[i] )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L216) **cast_expression** `(LPVOID*)&m_pTextures[i]`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L218) **call_expression** `pTex->Release()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L220) **break_statement** `break;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L226) **return_statement** `return S_OK;`


### CDXUTMesh::SetFVF — [L233–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L233-L276)

`HRESULT CDXUTMesh::SetFVF( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwFVF )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L235) **init_declarator** `pTempSysMemMesh = NULL`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L236) **init_declarator** `pTempLocalMesh = NULL`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L238) **if_statement** `if( m_pSysMemMesh )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L240) **call_expression** `m_pSysMemMesh->GetOptions()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L240) **if_statement** `if( FAILED( m_pSysMemMesh->CloneMeshFVF( m_pSysMemMesh->GetOptions(), dwFVF, pd3dDevice, &pTempSysMemMesh ) ) )`
- [L240–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L240-L241) **call_expression** `FAILED( m_pSysMemMesh->CloneMeshFVF( m_pSysMemMesh->GetOptions(), dwFVF, pd3dDevice, &pTempSysMemMesh ) )`
- [L240–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L240-L241) **call_expression** `m_pSysMemMesh->CloneMeshFVF( m_pSysMemMesh->GetOptions(), dwFVF, pd3dDevice, &pTempSysMemMesh )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L242) **return_statement** `return E_FAIL;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L244) **if_statement** `if( m_pLocalMesh )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L246) **call_expression** `m_pLocalMesh->GetOptions()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L246) **if_statement** `if( FAILED( m_pLocalMesh->CloneMeshFVF( m_pLocalMesh->GetOptions(), dwFVF, pd3dDevice, &pTempLocalMesh ) ) )`
- [L246–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L246-L247) **call_expression** `FAILED( m_pLocalMesh->CloneMeshFVF( m_pLocalMesh->GetOptions(), dwFVF, pd3dDevice, &pTempLocalMesh ) )`
- [L246–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L246-L247) **call_expression** `m_pLocalMesh->CloneMeshFVF( m_pLocalMesh->GetOptions(), dwFVF, pd3dDevice, &pTempLocalMesh )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L249) **call_expression** `SAFE_RELEASE( pTempSysMemMesh )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L250) **return_statement** `return E_FAIL;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L254) **init_declarator** `dwOldFVF = 0`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L256) **if_statement** `if( m_pSysMemMesh )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L257) **assignment_expression** `dwOldFVF = m_pSysMemMesh->GetFVF()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L257) **call_expression** `m_pSysMemMesh->GetFVF()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L259) **call_expression** `SAFE_RELEASE( m_pSysMemMesh )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L260) **call_expression** `SAFE_RELEASE( m_pLocalMesh )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L262) **assignment_expression** `m_pSysMemMesh = pTempSysMemMesh`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L262) **if_statement** `if( pTempSysMemMesh )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L263) **assignment_expression** `m_pLocalMesh = pTempLocalMesh`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L263) **if_statement** `if( pTempLocalMesh )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L267) **binary_expression** `!(dwOldFVF & D3DFVF_NORMAL) && dwFVF & D3DFVF_NORMAL`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L267) **binary_expression** `dwFVF & D3DFVF_NORMAL`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L267) **binary_expression** `dwOldFVF & D3DFVF_NORMAL`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L267) **if_statement** `if( !(dwOldFVF & D3DFVF_NORMAL) && dwFVF & D3DFVF_NORMAL )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L267) **unary_expression** `!(dwOldFVF & D3DFVF_NORMAL)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L269) **if_statement** `if( m_pSysMemMesh )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L270) **call_expression** `D3DXComputeNormals( m_pSysMemMesh, NULL )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L271) **if_statement** `if( m_pLocalMesh )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L272) **call_expression** `D3DXComputeNormals( m_pLocalMesh, NULL )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L275) **return_statement** `return S_OK;`


### CDXUTMesh::SetVertexDecl — [L286–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L286-L360)

`HRESULT CDXUTMesh::SetVertexDecl( LPDIRECT3DDEVICEQ pd3dDevice, const D3DVERTEXELEMENT9 *pDecl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L288) **init_declarator** `pTempSysMemMesh = NULL`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L289) **init_declarator** `pTempLocalMesh = NULL`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L291) **if_statement** `if( m_pSysMemMesh )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L293) **call_expression** `m_pSysMemMesh->GetOptions()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L293) **if_statement** `if( FAILED( m_pSysMemMesh->CloneMesh( m_pSysMemMesh->GetOptions(), pDecl, pd3dDevice, &pTempSysMemMesh ) ) )`
- [L293–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L293-L294) **call_expression** `FAILED( m_pSysMemMesh->CloneMesh( m_pSysMemMesh->GetOptions(), pDecl, pd3dDevice, &pTempSysMemMesh ) )`
- [L293–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L293-L294) **call_expression** `m_pSysMemMesh->CloneMesh( m_pSysMemMesh->GetOptions(), pDecl, pd3dDevice, &pTempSysMemMesh )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L295) **return_statement** `return E_FAIL;`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L298) **if_statement** `if( m_pLocalMesh )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L300) **call_expression** `m_pLocalMesh->GetOptions()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L300) **if_statement** `if( FAILED( m_pLocalMesh->CloneMesh( m_pLocalMesh->GetOptions(), pDecl, pd3dDevice, &pTempLocalMesh ) ) )`
- [L300–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L300-L301) **call_expression** `FAILED( m_pLocalMesh->CloneMesh( m_pLocalMesh->GetOptions(), pDecl, pd3dDevice, &pTempLocalMesh ) )`
- [L300–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L300-L301) **call_expression** `m_pLocalMesh->CloneMesh( m_pLocalMesh->GetOptions(), pDecl, pd3dDevice, &pTempLocalMesh )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L303) **call_expression** `SAFE_RELEASE( pTempSysMemMesh )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L304) **return_statement** `return E_FAIL;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L309) **init_declarator** `bHadNormal = false`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L311) **binary_expression** `m_pSysMemMesh && SUCCEEDED( m_pSysMemMesh->GetDeclaration( aOldDecl ) )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L311) **call_expression** `SUCCEEDED( m_pSysMemMesh->GetDeclaration( aOldDecl ) )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L311) **call_expression** `m_pSysMemMesh->GetDeclaration( aOldDecl )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L311) **if_statement** `if( m_pSysMemMesh && SUCCEEDED( m_pSysMemMesh->GetDeclaration( aOldDecl ) ) )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L313) **binary_expression** `index < D3DXGetDeclLength( aOldDecl )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L313) **call_expression** `D3DXGetDeclLength( aOldDecl )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L313) **for_statement** `for( UINT index = 0; index < D3DXGetDeclLength( aOldDecl ); ++index )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L313) **init_declarator** `index = 0`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L313) **update_expression** `++index`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L314) **binary_expression** `aOldDecl[index].Usage == D3DDECLUSAGE_NORMAL`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L314) **if_statement** `if( aOldDecl[index].Usage == D3DDECLUSAGE_NORMAL )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L316) **assignment_expression** `bHadNormal = true`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L317) **break_statement** `break;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L322) **init_declarator** `bHaveNormalNow = false`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L324) **binary_expression** `pTempSysMemMesh && SUCCEEDED( pTempSysMemMesh->GetDeclaration( aNewDecl ) )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L324) **call_expression** `SUCCEEDED( pTempSysMemMesh->GetDeclaration( aNewDecl ) )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L324) **call_expression** `pTempSysMemMesh->GetDeclaration( aNewDecl )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L324) **if_statement** `if( pTempSysMemMesh && SUCCEEDED( pTempSysMemMesh->GetDeclaration( aNewDecl ) ) )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L326) **binary_expression** `index < D3DXGetDeclLength( aNewDecl )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L326) **call_expression** `D3DXGetDeclLength( aNewDecl )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L326) **for_statement** `for( UINT index = 0; index < D3DXGetDeclLength( aNewDecl ); ++index )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L326) **init_declarator** `index = 0`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L326) **update_expression** `++index`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L327) **binary_expression** `aNewDecl[index].Usage == D3DDECLUSAGE_NORMAL`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L327) **if_statement** `if( aNewDecl[index].Usage == D3DDECLUSAGE_NORMAL )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L329) **assignment_expression** `bHaveNormalNow = true`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L330) **break_statement** `break;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L334) **call_expression** `SAFE_RELEASE( m_pSysMemMesh )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L335) **call_expression** `SAFE_RELEASE( m_pLocalMesh )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L337) **if_statement** `if( pTempSysMemMesh )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L339) **assignment_expression** `m_pSysMemMesh = pTempSysMemMesh`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L341) **binary_expression** `!bHadNormal && bHaveNormalNow`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L341) **if_statement** `if( !bHadNormal && bHaveNormalNow )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L341) **unary_expression** `!bHadNormal`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L344) **call_expression** `D3DXComputeNormals( m_pSysMemMesh, NULL )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L348) **if_statement** `if( pTempLocalMesh )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L350) **assignment_expression** `m_pLocalMesh = pTempLocalMesh`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L352) **binary_expression** `!bHadNormal && bHaveNormalNow`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L352) **if_statement** `if( !bHadNormal && bHaveNormalNow )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L352) **unary_expression** `!bHadNormal`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L355) **call_expression** `D3DXComputeNormals( m_pLocalMesh, NULL )`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L359) **return_statement** `return S_OK;`


### CDXUTMesh::RestoreDeviceObjects — [L369–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L369-L382)

`HRESULT CDXUTMesh::RestoreDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L371) **binary_expression** `NULL == m_pSysMemMesh`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L371) **if_statement** `if( NULL == m_pSysMemMesh )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L372) **return_statement** `return E_FAIL;`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L376) **binary_expression** `D3DXMESH_MANAGED \| ( m_pSysMemMesh->GetOptions() & ~D3DXMESH_SYSTEMMEM )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L376) **binary_expression** `m_pSysMemMesh->GetOptions() & ~D3DXMESH_SYSTEMMEM`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L376) **call_expression** `m_pSysMemMesh->GetOptions()`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L376) **if_statement** `if( FAILED( m_pSysMemMesh->CloneMeshFVF( D3DXMESH_MANAGED \| ( m_pSysMemMesh->GetOptions() & ~D3DXMESH_SYSTEMMEM ), m_pSysMemMesh->GetFVF(), pd3dDevice, &m_pLocalMesh ) ) )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L376) **unary_expression** `~D3DXMESH_SYSTEMMEM`
- [L376–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L376-L377) **call_expression** `FAILED( m_pSysMemMesh->CloneMeshFVF( D3DXMESH_MANAGED \| ( m_pSysMemMesh->GetOptions() & ~D3DXMESH_SYSTEMMEM ), m_pSysMemMesh->GetFVF(), pd3dDevice, &m_pLocalMesh ) )`
- [L376–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L376-L377) **call_expression** `m_pSysMemMesh->CloneMeshFVF( D3DXMESH_MANAGED \| ( m_pSysMemMesh->GetOptions() & ~D3DXMESH_SYSTEMMEM ), m_pSysMemMesh->GetFVF(), pd3dDevice, &m_pLocalMesh )`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L377) **call_expression** `m_pSysMemMesh->GetFVF()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L378) **return_statement** `return E_FAIL;`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L380) **return_statement** `return S_OK;`


### CDXUTMesh::InvalidateDeviceObjects — [L391–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L391-L396)

`HRESULT CDXUTMesh::InvalidateDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L393) **call_expression** `SAFE_RELEASE( m_pLocalMesh )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L395) **return_statement** `return S_OK;`


### CDXUTMesh::Destroy — [L405–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L405-L418)

`HRESULT CDXUTMesh::Destroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L407) **call_expression** `InvalidateDeviceObjects()`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L408) **binary_expression** `i<m_dwNumMaterials`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L408) **for_statement** `for( UINT i=0; i<m_dwNumMaterials; i++ )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L408) **init_declarator** `i=0`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L408) **update_expression** `i++`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L409) **call_expression** `SAFE_RELEASE( m_pTextures[i] )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L410) **call_expression** `SAFE_DELETE_ARRAY( m_pTextures )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L411) **call_expression** `SAFE_DELETE_ARRAY( m_pMaterials )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L413) **call_expression** `SAFE_RELEASE( m_pSysMemMesh )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L415) **assignment_expression** `m_dwNumMaterials = 0L`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L417) **return_statement** `return S_OK;`


### CDXUTMesh::Render — [L427–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L427-L465)

`HRESULT CDXUTMesh::Render( LPDIRECT3DDEVICEQ pd3dDevice, bool bDrawOpaqueSubsets, bool bDrawAlphaSubsets )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L430) **binary_expression** `NULL == m_pLocalMesh`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L430) **if_statement** `if( NULL == m_pLocalMesh )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L431) **return_statement** `return E_FAIL;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L434) **if_statement** `if( bDrawOpaqueSubsets )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L436) **binary_expression** `i<m_dwNumMaterials`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L436) **for_statement** `for( DWORD i=0; i<m_dwNumMaterials; i++ )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L436) **init_declarator** `i=0`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L436) **update_expression** `i++`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L438) **if_statement** `if( m_bUseMaterials )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L440) **binary_expression** `m_pMaterials[i].Diffuse.a < 1.0f`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L440) **if_statement** `if( m_pMaterials[i].Diffuse.a < 1.0f )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L441) **continue_statement** `continue;`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L442) **call_expression** `pd3dDevice->SetMaterial( &m_pMaterials[i] )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L443) **call_expression** `pd3dDevice->SetTexture( 0, m_pTextures[i] )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L445) **call_expression** `m_pLocalMesh->DrawSubset( i )`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L450) **binary_expression** `bDrawAlphaSubsets && m_bUseMaterials`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L450) **if_statement** `if( bDrawAlphaSubsets && m_bUseMaterials )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L452) **binary_expression** `i<m_dwNumMaterials`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L452) **for_statement** `for( DWORD i=0; i<m_dwNumMaterials; i++ )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L452) **init_declarator** `i=0`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L452) **update_expression** `i++`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L454) **binary_expression** `m_pMaterials[i].Diffuse.a == 1.0f`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L454) **if_statement** `if( m_pMaterials[i].Diffuse.a == 1.0f )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L455) **continue_statement** `continue;`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L458) **call_expression** `pd3dDevice->SetMaterial( &m_pMaterials[i] )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L459) **call_expression** `pd3dDevice->SetTexture( 0, m_pTextures[i] )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L460) **call_expression** `m_pLocalMesh->DrawSubset( i )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L464) **return_statement** `return S_OK;`


### CDXUTMesh::Render — [L474–561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L474-L561)

`HRESULT CDXUTMesh::Render( ID3DXEffect *pEffect, D3DXHANDLE hTexture, D3DXHANDLE hDiffuse, D3DXHANDLE hAmbient, D3DXHANDLE hSpecular, D3DXHANDLE hEmissive, D3DXHANDLE hPower, bool bDrawOpaqueSubsets, bool bDrawAlphaSubsets )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L484) **binary_expression** `NULL == m_pLocalMesh`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L484) **if_statement** `if( NULL == m_pLocalMesh )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L485) **return_statement** `return E_FAIL;`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L489) **if_statement** `if( bDrawOpaqueSubsets )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L491) **call_expression** `pEffect->Begin( &cPasses, 0 )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L492) **binary_expression** `p < cPasses`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L492) **for_statement** `for( UINT p = 0; p < cPasses; ++p )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L492) **init_declarator** `p = 0`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L492) **update_expression** `++p`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L494) **call_expression** `pEffect->BeginPass( p )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L495) **binary_expression** `i<m_dwNumMaterials`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L495) **for_statement** `for( DWORD i=0; i<m_dwNumMaterials; i++ )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L495) **init_declarator** `i=0`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L495) **update_expression** `i++`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L497) **if_statement** `if( m_bUseMaterials )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L499) **binary_expression** `m_pMaterials[i].Diffuse.a < 1.0f`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L499) **if_statement** `if( m_pMaterials[i].Diffuse.a < 1.0f )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L500) **continue_statement** `continue;`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L501) **if_statement** `if( hTexture )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L502) **call_expression** `pEffect->SetTexture( hTexture, m_pTextures[i] )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L505) **if_statement** `if( hDiffuse )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L506) **call_expression** `pEffect->SetVector( hDiffuse, (D3DXVECTOR4*)&m_pMaterials[i].Diffuse )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L506) **cast_expression** `(D3DXVECTOR4*)&m_pMaterials[i].Diffuse`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L507) **if_statement** `if( hAmbient )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L508) **call_expression** `pEffect->SetVector( hAmbient, (D3DXVECTOR4*)&m_pMaterials[i].Ambient )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L508) **cast_expression** `(D3DXVECTOR4*)&m_pMaterials[i].Ambient`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L509) **if_statement** `if( hSpecular )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L510) **call_expression** `pEffect->SetVector( hSpecular, (D3DXVECTOR4*)&m_pMaterials[i].Specular )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L510) **cast_expression** `(D3DXVECTOR4*)&m_pMaterials[i].Specular`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L511) **if_statement** `if( hEmissive )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L512) **call_expression** `pEffect->SetVector( hEmissive, (D3DXVECTOR4*)&m_pMaterials[i].Emissive )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L512) **cast_expression** `(D3DXVECTOR4*)&m_pMaterials[i].Emissive`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L513) **if_statement** `if( hPower )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L514) **call_expression** `pEffect->SetVector( hPower, (D3DXVECTOR4*)&m_pMaterials[i].Power )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L514) **cast_expression** `(D3DXVECTOR4*)&m_pMaterials[i].Power`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L515) **call_expression** `pEffect->CommitChanges()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L517) **call_expression** `m_pLocalMesh->DrawSubset( i )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L519) **call_expression** `pEffect->EndPass()`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L521) **call_expression** `pEffect->End()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L525) **binary_expression** `bDrawAlphaSubsets && m_bUseMaterials`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L525) **if_statement** `if( bDrawAlphaSubsets && m_bUseMaterials )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L527) **call_expression** `pEffect->Begin( &cPasses, 0 )`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L528) **binary_expression** `p < cPasses`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L528) **for_statement** `for( UINT p = 0; p < cPasses; ++p )`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L528) **init_declarator** `p = 0`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L528) **update_expression** `++p`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L530) **call_expression** `pEffect->BeginPass( p )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L531) **binary_expression** `i<m_dwNumMaterials`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L531) **for_statement** `for( DWORD i=0; i<m_dwNumMaterials; i++ )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L531) **init_declarator** `i=0`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L531) **update_expression** `i++`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L533) **if_statement** `if( m_bUseMaterials )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L535) **binary_expression** `m_pMaterials[i].Diffuse.a == 1.0f`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L535) **if_statement** `if( m_pMaterials[i].Diffuse.a == 1.0f )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L536) **continue_statement** `continue;`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L537) **if_statement** `if( hTexture )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L538) **call_expression** `pEffect->SetTexture( hTexture, m_pTextures[i] )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L541) **if_statement** `if( hDiffuse )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L542) **call_expression** `pEffect->SetVector( hDiffuse, (D3DXVECTOR4*)&m_pMaterials[i].Diffuse )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L542) **cast_expression** `(D3DXVECTOR4*)&m_pMaterials[i].Diffuse`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L543) **if_statement** `if( hAmbient )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L544) **call_expression** `pEffect->SetVector( hAmbient, (D3DXVECTOR4*)&m_pMaterials[i].Ambient )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L544) **cast_expression** `(D3DXVECTOR4*)&m_pMaterials[i].Ambient`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L545) **if_statement** `if( hSpecular )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L546) **call_expression** `pEffect->SetVector( hSpecular, (D3DXVECTOR4*)&m_pMaterials[i].Specular )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L546) **cast_expression** `(D3DXVECTOR4*)&m_pMaterials[i].Specular`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L547) **if_statement** `if( hEmissive )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L548) **call_expression** `pEffect->SetVector( hEmissive, (D3DXVECTOR4*)&m_pMaterials[i].Emissive )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L548) **cast_expression** `(D3DXVECTOR4*)&m_pMaterials[i].Emissive`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L549) **if_statement** `if( hPower )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L550) **call_expression** `pEffect->SetVector( hPower, (D3DXVECTOR4*)&m_pMaterials[i].Power )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L550) **cast_expression** `(D3DXVECTOR4*)&m_pMaterials[i].Power`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L551) **call_expression** `pEffect->CommitChanges()`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L553) **call_expression** `m_pLocalMesh->DrawSubset( i )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L555) **call_expression** `pEffect->EndPass()`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L557) **call_expression** `pEffect->End()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L560) **return_statement** `return S_OK;`


### CDXUTMeshFrame::CDXUTMeshFrame — [L570–578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L570-L578)

`CDXUTMeshFrame::CDXUTMeshFrame( LPCWSTR strName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L572) **call_expression** `StringCchCopyW( m_strName, 512, strName )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L573) **call_expression** `D3DXMatrixIdentity( &m_mat )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L574) **assignment_expression** `m_pMesh = NULL`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L576) **assignment_expression** `m_pChild = NULL`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L577) **assignment_expression** `m_pNext = NULL`


### CDXUTMeshFrame::~CDXUTMeshFrame — [L587–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L587-L591)

`CDXUTMeshFrame::~CDXUTMeshFrame()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L589) **call_expression** `SAFE_DELETE( m_pChild )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L590) **call_expression** `SAFE_DELETE( m_pNext )`


### CDXUTMeshFrame::EnumMeshes — [L600–611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L600-L611)

`bool CDXUTMeshFrame::EnumMeshes( bool (*EnumMeshCB)(CDXUTMesh*,void*), void* pContext )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L603) **if_statement** `if( m_pMesh )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L604) **call_expression** `EnumMeshCB( m_pMesh, pContext )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L605) **if_statement** `if( m_pChild )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L606) **call_expression** `m_pChild->EnumMeshes( EnumMeshCB, pContext )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L607) **if_statement** `if( m_pNext )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L608) **call_expression** `m_pNext->EnumMeshes( EnumMeshCB, pContext )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L610) **return_statement** `return TRUE;`


### CDXUTMeshFrame::FindMesh — [L620–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L620-L637)

`CDXUTMesh* CDXUTMeshFrame::FindMesh( LPCWSTR strMeshName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L624) **if_statement** `if( m_pMesh )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L625) **call_expression** `lstrcmpiW( m_pMesh->m_strName, strMeshName )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L625) **if_statement** `if( !lstrcmpiW( m_pMesh->m_strName, strMeshName ) )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L625) **unary_expression** `!lstrcmpiW( m_pMesh->m_strName, strMeshName )`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L626) **return_statement** `return m_pMesh;`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L628) **if_statement** `if( m_pChild )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L629) **assignment_expression** `pMesh = m_pChild->FindMesh( strMeshName )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L629) **binary_expression** `NULL != ( pMesh = m_pChild->FindMesh( strMeshName ) )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L629) **call_expression** `m_pChild->FindMesh( strMeshName )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L629) **if_statement** `if( NULL != ( pMesh = m_pChild->FindMesh( strMeshName ) ) )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L630) **return_statement** `return pMesh;`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L632) **if_statement** `if( m_pNext )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L633) **assignment_expression** `pMesh = m_pNext->FindMesh( strMeshName )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L633) **binary_expression** `NULL != ( pMesh = m_pNext->FindMesh( strMeshName ) )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L633) **call_expression** `m_pNext->FindMesh( strMeshName )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L633) **if_statement** `if( NULL != ( pMesh = m_pNext->FindMesh( strMeshName ) ) )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L634) **return_statement** `return pMesh;`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L636) **return_statement** `return NULL;`


### CDXUTMeshFrame::FindFrame — [L646–662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L646-L662)

`CDXUTMeshFrame* CDXUTMeshFrame::FindFrame( LPCWSTR strFrameName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L650) **call_expression** `lstrcmpiW( m_strName, strFrameName )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L650) **if_statement** `if( !lstrcmpiW( m_strName, strFrameName ) )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L650) **unary_expression** `!lstrcmpiW( m_strName, strFrameName )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L651) **return_statement** `return this;`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L653) **if_statement** `if( m_pChild )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L654) **assignment_expression** `pFrame = m_pChild->FindFrame( strFrameName )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L654) **binary_expression** `NULL != ( pFrame = m_pChild->FindFrame( strFrameName ) )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L654) **call_expression** `m_pChild->FindFrame( strFrameName )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L654) **if_statement** `if( NULL != ( pFrame = m_pChild->FindFrame( strFrameName ) ) )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L655) **return_statement** `return pFrame;`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L657) **if_statement** `if( m_pNext )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L658) **assignment_expression** `pFrame = m_pNext->FindFrame( strFrameName )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L658) **binary_expression** `NULL != ( pFrame = m_pNext->FindFrame( strFrameName ) )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L658) **call_expression** `m_pNext->FindFrame( strFrameName )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L658) **if_statement** `if( NULL != ( pFrame = m_pNext->FindFrame( strFrameName ) ) )`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L659) **return_statement** `return pFrame;`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L661) **return_statement** `return NULL;`


### CDXUTMeshFrame::Destroy — [L671–682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L671-L682)

`HRESULT CDXUTMeshFrame::Destroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L673) **call_expression** `m_pMesh->Destroy()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L673) **if_statement** `if( m_pMesh )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L674) **call_expression** `m_pChild->Destroy()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L674) **if_statement** `if( m_pChild )`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L675) **call_expression** `m_pNext->Destroy()`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L675) **if_statement** `if( m_pNext )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L677) **call_expression** `SAFE_DELETE( m_pMesh )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L678) **call_expression** `SAFE_DELETE( m_pNext )`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L679) **call_expression** `SAFE_DELETE( m_pChild )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L681) **return_statement** `return S_OK;`


### CDXUTMeshFrame::RestoreDeviceObjects — [L691–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L691-L697)

`HRESULT CDXUTMeshFrame::RestoreDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L693) **call_expression** `m_pMesh->RestoreDeviceObjects( pd3dDevice )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L693) **if_statement** `if( m_pMesh )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L694) **call_expression** `m_pChild->RestoreDeviceObjects( pd3dDevice )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L694) **if_statement** `if( m_pChild )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L695) **call_expression** `m_pNext->RestoreDeviceObjects( pd3dDevice )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L695) **if_statement** `if( m_pNext )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L696) **return_statement** `return S_OK;`


### CDXUTMeshFrame::InvalidateDeviceObjects — [L706–712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L706-L712)

`HRESULT CDXUTMeshFrame::InvalidateDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L708) **call_expression** `m_pMesh->InvalidateDeviceObjects()`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L708) **if_statement** `if( m_pMesh )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L709) **call_expression** `m_pChild->InvalidateDeviceObjects()`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L709) **if_statement** `if( m_pChild )`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L710) **call_expression** `m_pNext->InvalidateDeviceObjects()`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L710) **if_statement** `if( m_pNext )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L711) **return_statement** `return S_OK;`


### CDXUTMeshFrame::Render — [L721–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L721-L749)

`HRESULT CDXUTMeshFrame::Render( LPDIRECT3DDEVICEQ pd3dDevice, bool bDrawOpaqueSubsets, bool bDrawAlphaSubsets, D3DXMATRIX* pmatWorldMatrix )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L729) **binary_expression** `NULL == pmatWorldMatrix`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L729) **if_statement** `if ( NULL == pmatWorldMatrix )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L730) **call_expression** `pd3dDevice->GetTransform( D3DTS_WORLD, &matSavedWorld )`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L732) **assignment_expression** `matSavedWorld = *pmatWorldMatrix`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L734) **call_expression** `D3DXMatrixMultiply( &matWorld, &m_mat, &matSavedWorld )`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L735) **call_expression** `pd3dDevice->SetTransform( D3DTS_WORLD, &matWorld )`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L737) **if_statement** `if( m_pMesh )`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L738) **call_expression** `m_pMesh->Render( pd3dDevice, bDrawOpaqueSubsets, bDrawAlphaSubsets )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L740) **if_statement** `if( m_pChild )`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L741) **call_expression** `m_pChild->Render( pd3dDevice, bDrawOpaqueSubsets, bDrawAlphaSubsets, &matWorld )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L743) **call_expression** `pd3dDevice->SetTransform( D3DTS_WORLD, &matSavedWorld )`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L745) **if_statement** `if( m_pNext )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L746) **call_expression** `m_pNext->Render( pd3dDevice, bDrawOpaqueSubsets, bDrawAlphaSubsets, &matSavedWorld )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L748) **return_statement** `return S_OK;`


### CDXUTMeshFile::LoadFrame — [L758–827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L758-L827)

`HRESULT CDXUTMeshFile::LoadFrame( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXFILEDATA pFileData, CDXUTMeshFrame* pParentFrame )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L762) **init_declarator** `pChildData = NULL`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L769) **assignment_expression** `hr = pFileData->GetType( &Guid )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L769) **call_expression** `FAILED( hr = pFileData->GetType( &Guid ) )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L769) **call_expression** `pFileData->GetType( &Guid )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L769) **if_statement** `if( FAILED( hr = pFileData->GetType( &Guid ) ) )`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L770) **return_statement** `return hr;`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L772) **binary_expression** `Guid == TID_D3DRMMesh`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L772) **if_statement** `if( Guid == TID_D3DRMMesh )`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L774) **assignment_expression** `hr = LoadMesh( pd3dDevice, pFileData, pParentFrame )`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L774) **call_expression** `LoadMesh( pd3dDevice, pFileData, pParentFrame )`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L775) **call_expression** `FAILED(hr)`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L775) **if_statement** `if( FAILED(hr) )`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L776) **return_statement** `return hr;`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L778) **binary_expression** `Guid == TID_D3DRMFrameTransformMatrix`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L778) **if_statement** `if( Guid == TID_D3DRMFrameTransformMatrix )`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L781) **assignment_expression** `hr = pFileData->Lock(&cbSize, (LPCVOID*)&pmatMatrix )`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L781) **call_expression** `pFileData->Lock(&cbSize, (LPCVOID*)&pmatMatrix )`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L781) **cast_expression** `(LPCVOID*)&pmatMatrix`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L782) **call_expression** `FAILED(hr)`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L782) **if_statement** `if( FAILED(hr) )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L783) **return_statement** `return hr;`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L786) **call_expression** `pParentFrame->SetMatrix( pmatMatrix )`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L788) **binary_expression** `Guid == TID_D3DRMFrame`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L788) **if_statement** `if( Guid == TID_D3DRMFrame )`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L791) **init_declarator** `strAnsiName[512] = "<string>"`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L793) **init_declarator** `dwNameLength = 512`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L795) **assignment_expression** `hr = pFileData->GetName( strAnsiName, &dwNameLength )`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L795) **call_expression** `FAILED( hr = pFileData->GetName( strAnsiName, &dwNameLength ) )`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L795) **call_expression** `pFileData->GetName( strAnsiName, &dwNameLength )`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L795) **if_statement** `if( FAILED( hr = pFileData->GetName( strAnsiName, &dwNameLength ) ) )`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L796) **return_statement** `return hr;`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L798) **call_expression** `WideCharToMultiByte( CP_ACP, 0, strName, -1, strAnsiName, 512, NULL, NULL )`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L799) **assignment_expression** `strName[511] = 0`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L802) **assignment_expression** `pCurrentFrame = new CDXUTMeshFrame( strName )`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L802) **new_expression** `new CDXUTMeshFrame( strName )`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L803) **binary_expression** `pCurrentFrame == NULL`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L803) **if_statement** `if( pCurrentFrame == NULL )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L804) **return_statement** `return E_OUTOFMEMORY;`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L806) **assignment_expression** `pCurrentFrame->m_pNext = pParentFrame->m_pChild`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L807) **assignment_expression** `pParentFrame->m_pChild = pCurrentFrame`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L810) **call_expression** `pFileData->GetChildren(&cChildren)`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L811) **binary_expression** `iChild < cChildren`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L811) **for_statement** `for (UINT iChild = 0; iChild < cChildren; iChild++)`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L811) **init_declarator** `iChild = 0`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L811) **update_expression** `iChild++`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L814) **assignment_expression** `hr = pFileData->GetChild(iChild, &pChildData )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L814) **call_expression** `pFileData->GetChild(iChild, &pChildData )`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L815) **call_expression** `SUCCEEDED(hr)`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L815) **if_statement** `if( SUCCEEDED(hr) )`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L817) **assignment_expression** `hr = LoadFrame( pd3dDevice, pChildData, pCurrentFrame )`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L817) **call_expression** `LoadFrame( pd3dDevice, pChildData, pCurrentFrame )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L818) **call_expression** `SAFE_RELEASE( pChildData )`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L821) **call_expression** `FAILED(hr)`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L821) **if_statement** `if( FAILED(hr) )`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L822) **return_statement** `return hr;`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L826) **return_statement** `return S_OK;`


### CDXUTMeshFile::LoadMesh — [L836–862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L836-L862)

`HRESULT CDXUTMeshFile::LoadMesh( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXFILEDATA pFileData, CDXUTMeshFrame* pParentFrame )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L841) **if_statement** `if( pParentFrame->m_pMesh )`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L842) **return_statement** `return E_FAIL;`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L845) **init_declarator** `strAnsiName[512] = {0}`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L847) **init_declarator** `dwNameLength = 512`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L849) **assignment_expression** `hr = pFileData->GetName( strAnsiName, &dwNameLength )`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L849) **call_expression** `FAILED( hr = pFileData->GetName( strAnsiName, &dwNameLength ) )`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L849) **call_expression** `pFileData->GetName( strAnsiName, &dwNameLength )`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L849) **if_statement** `if( FAILED( hr = pFileData->GetName( strAnsiName, &dwNameLength ) ) )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L850) **return_statement** `return hr;`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L852) **call_expression** `MultiByteToWideChar( CP_ACP, 0, strAnsiName, -1, strName, 512 )`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L853) **assignment_expression** `strName[511] = 0`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L856) **assignment_expression** `pParentFrame->m_pMesh = new CDXUTMesh( strName )`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L856) **new_expression** `new CDXUTMesh( strName )`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L857) **binary_expression** `pParentFrame->m_pMesh == NULL`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L857) **if_statement** `if( pParentFrame->m_pMesh == NULL )`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L858) **return_statement** `return E_OUTOFMEMORY;`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L859) **call_expression** `pParentFrame->m_pMesh->Create( pd3dDevice, pFileData )`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L861) **return_statement** `return S_OK;`


### CDXUTMeshFile::CreateFromResource — [L871–937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L871-L937)

`HRESULT CDXUTMeshFile::CreateFromResource( LPDIRECT3DDEVICEQ pd3dDevice, LPCWSTR strResource, LPCWSTR strType )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L873) **init_declarator** `pDXFile = NULL`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L874) **init_declarator** `pEnumObj = NULL`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L875) **init_declarator** `pFileData = NULL`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L880) **assignment_expression** `hr = D3DXFileCreate( &pDXFile )`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L880) **call_expression** `D3DXFileCreate( &pDXFile )`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L880) **call_expression** `FAILED( hr = D3DXFileCreate( &pDXFile ) )`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L880) **if_statement** `if( FAILED( hr = D3DXFileCreate( &pDXFile ) ) )`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L881) **return_statement** `return E_FAIL;`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L884) **cast_expression** `(void*)D3DRM_XTEMPLATES`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L884) **if_statement** `if( FAILED( hr = pDXFile->RegisterTemplates( (void*)D3DRM_XTEMPLATES, D3DRM_XTEMPLATE_BYTES ) ) )`
- [L884–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L884-L885) **assignment_expression** `hr = pDXFile->RegisterTemplates( (void*)D3DRM_XTEMPLATES, D3DRM_XTEMPLATE_BYTES )`
- [L884–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L884-L885) **call_expression** `FAILED( hr = pDXFile->RegisterTemplates( (void*)D3DRM_XTEMPLATES, D3DRM_XTEMPLATE_BYTES ) )`
- [L884–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L884-L885) **call_expression** `pDXFile->RegisterTemplates( (void*)D3DRM_XTEMPLATES, D3DRM_XTEMPLATE_BYTES )`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L887) **call_expression** `SAFE_RELEASE( pDXFile )`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L888) **return_statement** `return E_FAIL;`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L894) **call_expression** `WideCharToMultiByte( CP_ACP, 0, strType, -1, strTypeAnsi, MAX_PATH, NULL, NULL )`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L895) **assignment_expression** `strTypeAnsi[MAX_PATH-1] = 0`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L895) **binary_expression** `MAX_PATH-1`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L897) **call_expression** `WideCharToMultiByte( CP_ACP, 0, strResource, -1, strResourceAnsi, MAX_PATH, NULL, NULL )`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L898) **assignment_expression** `strResourceAnsi[MAX_PATH-1] = 0`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L898) **binary_expression** `MAX_PATH-1`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L901) **assignment_expression** `dxlr.hModule = NULL`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L902) **assignment_expression** `dxlr.lpName = strResourceAnsi`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L903) **assignment_expression** `dxlr.lpType = strTypeAnsi`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L906) **cast_expression** `(void*)&dxlr`
- [L906–907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L906-L907) **assignment_expression** `hr = pDXFile->CreateEnumObject( (void*)&dxlr, D3DXF_FILELOAD_FROMRESOURCE, &pEnumObj )`
- [L906–907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L906-L907) **call_expression** `pDXFile->CreateEnumObject( (void*)&dxlr, D3DXF_FILELOAD_FROMRESOURCE, &pEnumObj )`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L908) **call_expression** `FAILED(hr)`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L908) **if_statement** `if( FAILED(hr) )`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L910) **call_expression** `SAFE_RELEASE( pDXFile )`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L911) **return_statement** `return hr;`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L915) **call_expression** `pEnumObj->GetChildren(&cChildren)`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L916) **binary_expression** `iChild < cChildren`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L916) **for_statement** `for (UINT iChild = 0; iChild < cChildren; iChild++)`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L916) **init_declarator** `iChild = 0`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L916) **update_expression** `iChild++`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L918) **assignment_expression** `hr = pEnumObj->GetChild(iChild, &pFileData)`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L918) **call_expression** `pEnumObj->GetChild(iChild, &pFileData)`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L919) **call_expression** `FAILED(hr)`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L919) **if_statement** `if (FAILED(hr))`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L920) **return_statement** `return hr;`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L922) **assignment_expression** `hr = LoadFrame( pd3dDevice, pFileData, this )`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L922) **call_expression** `LoadFrame( pd3dDevice, pFileData, this )`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L923) **call_expression** `SAFE_RELEASE( pFileData )`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L924) **call_expression** `FAILED(hr)`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L924) **if_statement** `if( FAILED(hr) )`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L926) **call_expression** `SAFE_RELEASE( pEnumObj )`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L927) **call_expression** `SAFE_RELEASE( pDXFile )`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L928) **return_statement** `return E_FAIL;`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L932) **call_expression** `SAFE_RELEASE( pFileData )`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L933) **call_expression** `SAFE_RELEASE( pEnumObj )`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L934) **call_expression** `SAFE_RELEASE( pDXFile )`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L936) **return_statement** `return S_OK;`


### CDXUTMeshFile::Create — [L946–1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L946-L1008)

`HRESULT CDXUTMeshFile::Create( LPDIRECT3DDEVICEQ pd3dDevice, LPCWSTR strFilename )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L948) **init_declarator** `pDXFile = NULL`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L949) **init_declarator** `pEnumObj = NULL`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L950) **init_declarator** `pFileData = NULL`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L955) **assignment_expression** `hr = D3DXFileCreate( &pDXFile )`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L955) **call_expression** `D3DXFileCreate( &pDXFile )`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L955) **call_expression** `FAILED( hr = D3DXFileCreate( &pDXFile ) )`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L955) **if_statement** `if( FAILED( hr = D3DXFileCreate( &pDXFile ) ) )`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L956) **return_statement** `return E_FAIL;`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L959) **cast_expression** `(void*)D3DRM_XTEMPLATES`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L959) **if_statement** `if( FAILED( hr = pDXFile->RegisterTemplates( (void*)D3DRM_XTEMPLATES, D3DRM_XTEMPLATE_BYTES ) ) )`
- [L959–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L959-L960) **assignment_expression** `hr = pDXFile->RegisterTemplates( (void*)D3DRM_XTEMPLATES, D3DRM_XTEMPLATE_BYTES )`
- [L959–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L959-L960) **call_expression** `FAILED( hr = pDXFile->RegisterTemplates( (void*)D3DRM_XTEMPLATES, D3DRM_XTEMPLATE_BYTES ) )`
- [L959–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L959-L960) **call_expression** `pDXFile->RegisterTemplates( (void*)D3DRM_XTEMPLATES, D3DRM_XTEMPLATE_BYTES )`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L962) **call_expression** `SAFE_RELEASE( pDXFile )`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L963) **return_statement** `return E_FAIL;`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L969) **binary_expression** `sizeof(strPath) / sizeof(WCHAR)`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L969) **call_expression** `DXUTFindDXSDKMediaFileCch( strPath, sizeof(strPath) / sizeof(WCHAR), strFilename )`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L969) **sizeof_expression** `sizeof(WCHAR)`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L969) **sizeof_expression** `sizeof(strPath)`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L972) **call_expression** `WideCharToMultiByte( CP_ACP, 0, strPath, -1, strPathANSI, MAX_PATH, NULL, NULL )`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L973) **assignment_expression** `strPathANSI[MAX_PATH-1] = 0`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L973) **binary_expression** `MAX_PATH-1`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L977) **cast_expression** `(void*)strPathANSI`
- [L977–978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L977-L978) **assignment_expression** `hr = pDXFile->CreateEnumObject( (void*)strPathANSI, D3DXF_FILELOAD_FROMFILE, &pEnumObj )`
- [L977–978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L977-L978) **call_expression** `pDXFile->CreateEnumObject( (void*)strPathANSI, D3DXF_FILELOAD_FROMFILE, &pEnumObj )`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L979) **call_expression** `FAILED(hr)`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L979) **if_statement** `if( FAILED(hr) )`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L981) **call_expression** `SAFE_RELEASE( pDXFile )`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L982) **return_statement** `return hr;`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L986) **call_expression** `pEnumObj->GetChildren(&cChildren)`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L987) **binary_expression** `iChild < cChildren`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L987) **for_statement** `for (UINT iChild = 0; iChild < cChildren; iChild++)`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L987) **init_declarator** `iChild = 0`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L987) **update_expression** `iChild++`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L989) **assignment_expression** `hr = pEnumObj->GetChild(iChild, &pFileData)`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L989) **call_expression** `pEnumObj->GetChild(iChild, &pFileData)`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L990) **call_expression** `FAILED(hr)`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L990) **if_statement** `if (FAILED(hr))`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L991) **return_statement** `return hr;`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L993) **assignment_expression** `hr = LoadFrame( pd3dDevice, pFileData, this )`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L993) **call_expression** `LoadFrame( pd3dDevice, pFileData, this )`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L994) **call_expression** `SAFE_RELEASE( pFileData )`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L995) **call_expression** `FAILED(hr)`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L995) **if_statement** `if( FAILED(hr) )`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L997) **call_expression** `SAFE_RELEASE( pEnumObj )`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L998) **call_expression** `SAFE_RELEASE( pDXFile )`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L999) **return_statement** `return E_FAIL;`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1003) **call_expression** `SAFE_RELEASE( pFileData )`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1004) **call_expression** `SAFE_RELEASE( pEnumObj )`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1005) **call_expression** `SAFE_RELEASE( pDXFile )`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1007) **return_statement** `return S_OK;`


### CDXUTMeshFile::Render — [L1017–1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1017-L1052)

`HRESULT CDXUTMeshFile::Render( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX* pmatWorldMatrix )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1026) **binary_expression** `NULL == pmatWorldMatrix`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1026) **if_statement** `if ( NULL == pmatWorldMatrix )`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1027) **call_expression** `pd3dDevice->GetTransform( D3DTS_WORLD, &matSavedWorld )`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1029) **assignment_expression** `matSavedWorld = *pmatWorldMatrix`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1031) **call_expression** `D3DXMatrixMultiply( &matWorld, &matSavedWorld, &m_mat )`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1032) **call_expression** `pd3dDevice->SetTransform( D3DTS_WORLD, &matWorld )`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1035) **if_statement** `if( m_pChild )`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1036) **call_expression** `m_pChild->Render( pd3dDevice, TRUE, FALSE, &matWorld )`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1039) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1040) **call_expression** `pd3dDevice->SetRenderState( D3DRS_SRCBLEND, D3DBLEND_SRCALPHA )`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1041) **call_expression** `pd3dDevice->SetRenderState( D3DRS_DESTBLEND, D3DBLEND_INVSRCALPHA )`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1044) **if_statement** `if( m_pChild )`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1045) **call_expression** `m_pChild->Render( pd3dDevice, FALSE, TRUE, &matWorld )`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1048) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ALPHABLENDENABLE, FALSE )`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1049) **call_expression** `pd3dDevice->SetTransform( D3DTS_WORLD, &matSavedWorld )`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1051) **return_statement** `return S_OK;`


## Call-name cross-reference candidates
- [`Begin`](../../../symbols/c3.md#sym-c3651ab2341efb9dcb0bcf24d1dfb1787e75386b): [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L491), [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L527)
- [`BeginPass`](../../../symbols/ce.md#sym-ce96320d26c3ec5351f772959ecc8dfff759807f): [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L494), [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L530)
- [`CloneMesh`](../../../symbols/a8.md#sym-a8506dcfa91ac04cf6a0c975f1bcff0db4519534): [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L293), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L300)
- [`CloneMeshFVF`](../../../symbols/1f.md#sym-1fec7a173dc46e089bbca3b067cf814c26ff7c1c): [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L240), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L246), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L376)
- [`CommitChanges`](../../../symbols/bc.md#sym-bc5ab99ea7fe8c14a0a880a43b99128237132e92): [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L515), [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L551)
- [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L859)
- [`CreateEnumObject`](../../../symbols/67.md#sym-67bd15642545d0b8c331e04ccca799d82009f430): [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L906), [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L977)
- [`CreateMaterials`](../../../symbols/a9.md#sym-a9c1668215946e65a6946b222046beb03846210a): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L88), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L128)
- [`D3DXComputeNormals`](../../../symbols/a2.md#sym-a2ef388cc233b9cf1b57d7e2f882b64a197b9e13): [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L270), [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L272), [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L344), [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L355)
- [`D3DXCreateCubeTextureFromFileW`](../../../symbols/c7.md#sym-c74bd99159b51123d709a3f8f4d27451d6c13414): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L201)
- [`D3DXCreateTextureFromFileW`](../../../symbols/4b.md#sym-4b0cecf8fefa9d2de135bed7be43ca8e1bcff831): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L189)
- [`D3DXCreateVolumeTextureFromFileW`](../../../symbols/66.md#sym-666b5177e879ac0945b99a2f99355b49b7b6dd42): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L213)
- [`D3DXFileCreate`](../../../symbols/15.md#sym-153a1c0410c2717fed7a6b9490bb18909f34f61e): [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L880), [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L955)
- [`D3DXGetDeclLength`](../../../symbols/7a.md#sym-7acd34db6557b672c087ddb7a48c6dab75299584): [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L313), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L326)
- [`D3DXGetImageInfoFromFileW`](../../../symbols/d3.md#sym-d3103f34b05e7c01af0800d15ca66f124c1de524): [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L174), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L180)
- [`D3DXLoadMeshFromXW`](../../../symbols/62.md#sym-6279683623f0ecf30b49f8f5507bbe81c4e6d63e): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L64)
- [`D3DXLoadMeshFromXof`](../../../symbols/e0.md#sym-e070f3a0944e01df8e4bb0ff93c2a4c6ca5c5c6c): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L111)
- [`D3DXMatrixIdentity`](../../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L573)
- [`D3DXMatrixMultiply`](../../../symbols/24.md#sym-249bdaa27ba4d76a1094804d2dd509339bb0fc29): [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L734), [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1031)
- [`DXUTFindDXSDKMediaFileCch`](../../../symbols/e5.md#sym-e5460356410c446c6c5298576c8457eb024c4bdc): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L61), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L177), [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L969)
- [`Destroy`](../../../symbols/57.md#sym-577ef7dc1516f4b3c43ddbe63327a8a039a0edec): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L43), [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L673), [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L674), [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L675)
- [`DrawSubset`](../../../symbols/e9.md#sym-e92fc0ca31a8fb0b876d08a033479bf7405cd9d9): [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L445), [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L460), [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L517), [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L553)
- [`End`](../../../symbols/a2.md#sym-a2bb9d34b8a1a79665858d354585cf147e0dee4e): [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L521), [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L557)
- [`EndPass`](../../../symbols/c3.md#sym-c3a669af5532772441807f69827d4dd4ef766ea9): [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L519), [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L555)
- [`EnumMeshCB`](../../../symbols/60.md#sym-60308759e92066cce19afa5795b2ded41d7d4af6): [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L604)
- [`EnumMeshes`](../../../symbols/8f.md#sym-8f4f6504cb9554b894c1bc525673f0986aa571be): [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L606), [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L608)
- [`FAILED`](../../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L64), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L72), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L111), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L119), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L174), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L177), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L240), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L246), [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L293), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L300), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L376), [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L769), [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L775), [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L782), [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L795), [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L821), [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L849), [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L880), [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L884), [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L908), [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L919), [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L924), [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L955), [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L959), [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L979), [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L990), [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L995)
- [`FindFrame`](../../../symbols/c9.md#sym-c9eddb2a5ed2565958475def495bcd6fee3ef9c6): [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L654), [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L658)
- [`FindMesh`](../../../symbols/74.md#sym-74fa7b3d2e488d6eef198f22b3da052aad38241f): [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L629), [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L633)
- [`GetBufferPointer`](../../../symbols/90.md#sym-90831453a00830b564da6624faa27b396a7ba082): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L74), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L121), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L144)
- [`GetChild`](../../../symbols/2d.md#sym-2da1bf77403bc6c51b041d045ffe4fef716d964e): [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L814), [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L918), [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L989)
- [`GetChildren`](../../../symbols/5f.md#sym-5f374a0b1acc0adeaa5b1ff506bdbf3dc5e40f2a): [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L810), [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L915), [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L986)
- [`GetDeclaration`](../../../symbols/99.md#sym-994ea4ccea9a6b8d4dadc800b0f4cb786709bbf6): [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L311), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L324)
- [`GetFVF`](../../../symbols/2c.md#sym-2ce6a0368d3ed6656288999be385a89ccb32fc33): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L257), [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L377)
- [`GetName`](../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L795), [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L849)
- [`GetOptions`](../../../symbols/2d.md#sym-2de6ed36e4970f7428c55ec330fbcddc90bb49a5): [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L240), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L246), [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L293), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L300), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L376)
- [`GetTransform`](../../../symbols/95.md#sym-9559819d944ef71794f64016ed76f0e9aa731f50): [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L730), [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp#L1027)
