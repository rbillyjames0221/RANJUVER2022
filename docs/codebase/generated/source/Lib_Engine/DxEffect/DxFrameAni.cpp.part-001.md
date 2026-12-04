# RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp — part 1

[Back to file index](DxFrameAni.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L2) `algorithm` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L4) `../Common/StlFunctions.h` — relative-exact: [RanSource/Lib_Engine/Common/StlFunctions.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StlFunctions.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L5) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L7) `../DxCommon/DxRenderStates.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxRenderStates.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L8) `../DxCommon/TextureManager.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/TextureManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/TextureManager.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L9) `../Meshs/DxFrameMesh.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxFrameMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L11) `../DxEffect/DxTexEffMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxTexEffMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffMan.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L12) `../DxEffect/DxTexEffDiffuse.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L13) `../DxEffect/DxTexEffSpecular.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxTexEffSpecular.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffSpecular.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L14) `../DxEffect/DxTexEffVisualMaterial.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L15) `./DxFrameAni.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxFrameAni.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h)


## Types, fields, declarations, enumerators and macros
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L19-L20) **preproc_def** `#define new DEBUG_NEW`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L242) **declaration** `const DWORD DxFrameAniVBTEX::VERTEX::FVF = D3DFVF_XYZ\|D3DFVF_NORMAL\|D3DFVF_TEX1;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L244) **declaration** `const DWORD DxFrameAniVBTEX::VERSION = 0x0100;`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L754) **declaration** `const DWORD DxFrameAni::VERSION = 0x0100;`


## Conditional compilation and directives
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L18) `#ifdef _DEBUG`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L19) `#define new DEBUG_NEW`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L20) `#endif`


## Function list
- [L25–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L25-L32) `DxFrameAttribute::DxFrameAttribute() : m_pFrameLink(NULL), m_dwVertexStart(0L), m_dwVertexCount(0L), m_dwFaceStart(0L), m_dwFaceCount(0L)` → [`DxFrameAttribute`](../../../symbols/52.md#sym-52a0e8ee7d4693fc50c8d1b0e2644b6ec630332b)
- [L34–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L34-L39) `DxFrameAttribute::~DxFrameAttribute()` → [`~DxFrameAttribute`](../../../symbols/04.md#sym-0493acc85092de42f866e504baa9d22911e0151e)
- [L41–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L41-L48) `void DxFrameAttribute::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L50–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L50-L55) `void DxFrameAttribute::Render( LPDIRECT3DDEVICEQ pd3dDevice )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L57–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L57-L65) `void DxFrameAttribute::SetFrameAttribute( DxFrame* pFrame, const DWORD& dwVertexStart, const DWORD& dwVertexCount, const DWORD& dwFaceStart, const DWORD& dwFaceCount )` → [`SetFrameAttribute`](../../../symbols/c2.md#sym-c2b8320e514a7d780a3241ac0fc20cd28cb60feb)
- [L67–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L67-L86) `void DxFrameAttribute::Save( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L88–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L88-L110) `void DxFrameAttribute::Load( CSerialFile& SFile, DxAnimationMan* pAniManHead )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L116–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L116-L124) `DxFrameAniVBTEX::ANIMESH::ANIMESH() : m_dwVertices(0L), m_pVB(NULL), m_dwFaces(0L), m_pIB(NULL), m_pFrameAttrib(NULL), m_pNext(NULL)` → [`ANIMESH`](../../../symbols/19.md#sym-19bb240b7f269fc1eefbdf92d6ad6c58804be083)
- [L126–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L126-L131) `DxFrameAniVBTEX::ANIMESH::~ANIMESH()` → [`~ANIMESH`](../../../symbols/b0.md#sym-b0200185c7c43244fe548b553a67b24fefd0cd92)
- [L133–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L133-L141) `void DxFrameAniVBTEX::ANIMESH::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L143–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L143-L164) `void DxFrameAniVBTEX::ANIMESH::CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, VERTEX* pArrayVB, const DWORD& dwVertices, WORD* pArrayIB, const DWORD& dwFaces, DxFrameAttribute* pAttribute )` → [`CreateMesh`](../../../symbols/18.md#sym-18a0e9bc9a54dc0c7f22779612fe4b504c2dfc33)
- [L166–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L166-L197) `void DxFrameAniVBTEX::ANIMESH::Save( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L199–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L199-L235) `void DxFrameAniVBTEX::ANIMESH::Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxAnimationMan* pAniManHead )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L246–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L246-L258) `DxFrameAniVBTEX::DxFrameAniVBTEX() : m_pArrayVB(NULL), m_pArrayIB(NULL), m_dwNumVB(0L), m_dwFaces(0L), m_pAniMesh(NULL), m_pTexName(NULL), m_pTex(NULL), m_emType(TextureManager::EMTT_NORMAL), m_dwFlag(0L), m_pFrameAttribHead(NULL)` → [`DxFrameAniVBTEX`](../../../symbols/84.md#sym-8473cd98b0ce6764dc2a622ba76455724e8b57af)
- [L260–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L260-L263) `DxFrameAniVBTEX::~DxFrameAniVBTEX()` → [`~DxFrameAniVBTEX`](../../../symbols/f4.md#sym-f4afaa247a2eab8c644a5f641edd3e108faf7a97)
- [L265–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L265-L276) `void DxFrameAniVBTEX::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L278–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L278-L331) `void DxFrameAniVBTEX::Render( LPDIRECT3DDEVICEQ pd3dDevice )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L333–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L333-L351) `void DxFrameAniVBTEX::RenderOnly( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RenderOnly`](../../../symbols/04.md#sym-04742a073292556f68b14ee055cf1d39ac1e4314)
- [L353–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L353-L381) `void DxFrameAniVBTEX::RenderTexEff( LPDIRECT3DDEVICEQ pd3dDevice, DxTextureEffMan::MAPTEXEFF* pmapTexEff )` → [`RenderTexEff`](../../../symbols/df.md#sym-dfc04cb360d91507c51b61b30dbf92632f766a77)
- [L383–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L383-L503) `void DxFrameAniVBTEX::AddCloneMesh( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pFrame, LPD3DXMESH pMesh, const DWORD& dwVertexStart, const DWORD& dwVertexCount, const DWORD& dwFaceStart, const DWORD& dwFaceCount )` → [`AddCloneMesh`](../../../symbols/cf.md#sym-cf4f44f56f5ef269c9c490116850593c70b98670)
- [L505–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L505-L616) `void DxFrameAniVBTEX::AddCloneMesh( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pFrame, LPDIRECT3DVERTEXBUFFERQ pVB, LPDIRECT3DINDEXBUFFERQ pIB, const DWORD& dwVertexStart, const DWORD& dwVertexCount, const DWORD& dwFaceStart, const DWORD& dwFaceCount )` → [`AddCloneMesh`](../../../symbols/cf.md#sym-cf4f44f56f5ef269c9c490116850593c70b98670)
- [L618–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L618-L655) `void DxFrameAniVBTEX::CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, const char* pName, DxTextureEffMan* pTexEffMan )` → [`CreateMesh`](../../../symbols/18.md#sym-18a0e9bc9a54dc0c7f22779612fe4b504c2dfc33)
- [L657–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L657-L673) `void DxFrameAniVBTEX::CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice )` → [`CreateMesh`](../../../symbols/18.md#sym-18a0e9bc9a54dc0c7f22779612fe4b504c2dfc33)
- [L675–701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L675-L701) `void DxFrameAniVBTEX::Save( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L703–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L703-L748) `void DxFrameAniVBTEX::Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxAnimationMan* pAniManHead, const char* pName )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)
- [L756–758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L756-L758) `DxFrameAni::DxFrameAni()` → [`DxFrameAni`](../../../symbols/a0.md#sym-a0b9f40015427ac133434649d16d8e6fc587a956)
- [L760–764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L760-L764) `DxFrameAni::~DxFrameAni()` → [`~DxFrameAni`](../../../symbols/50.md#sym-50fdfb7908c8c38c413b934c8ed5a79c7d02b2c9)
- [L766–774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L766-L774) `void DxFrameAni::Render( LPDIRECT3DDEVICEQ pd3dDevice, DxTextureEffMan::MAPTEXEFF* pTexEffList )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L776–783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L776-L783) `void DxFrameAni::Render_EDIT( LPDIRECT3DDEVICEQ pd3dDevice )` → [`Render_EDIT`](../../../symbols/55.md#sym-55b2dc3c36dd3466dec0c922817b0daa7f9688ed)
- [L785–826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L785-L826) `void DxFrameAni::SetFrameLink( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pFrame )` → [`SetFrameLink`](../../../symbols/48.md#sym-4887ed2b3ed8ae5297b266ba4eb5b72dd593267a)
- [L876–883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L876-L883) `void DxFrameAni::CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, DxTextureEffMan* pTexEffMan )` → [`CreateMesh`](../../../symbols/18.md#sym-18a0e9bc9a54dc0c7f22779612fe4b504c2dfc33)
- [L885–902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L885-L902) `void DxFrameAni::Save( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L904–936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L904-L936) `void DxFrameAni::Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxAnimationMan* pAniManHead )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)


### DxFrameAttribute::DxFrameAttribute — [L25–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L25-L32)

`DxFrameAttribute::DxFrameAttribute() : m_pFrameLink(NULL), m_dwVertexStart(0L), m_dwVertexCount(0L), m_dwFaceStart(0L), m_dwFaceCount(0L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxFrameAttribute::~DxFrameAttribute — [L34–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L34-L39)

`DxFrameAttribute::~DxFrameAttribute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L36) **call_expression** `CleanUp()`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L38) **call_expression** `SAFE_DELETE( m_pNext )`


### DxFrameAttribute::CleanUp — [L41–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L41-L48)

`void DxFrameAttribute::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L43) **assignment_expression** `m_pFrameLink = NULL`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L44) **assignment_expression** `m_dwVertexStart = 0L`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L45) **assignment_expression** `m_dwVertexCount = 0L`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L46) **assignment_expression** `m_dwFaceStart = 0L`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L47) **assignment_expression** `m_dwFaceCount = 0L`


### DxFrameAttribute::Render — [L50–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L50-L55)

`void DxFrameAttribute::Render( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L52) **call_expression** `pd3dDevice->SetTransform( D3DTS_WORLD, &m_pFrameLink->matCombined )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L54) **binary_expression** `m_dwFaceStart*3`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L54) **call_expression** `pd3dDevice->DrawIndexedPrimitive( D3DPT_TRIANGLELIST, 0, m_dwVertexStart, m_dwVertexCount, m_dwFaceStart*3, m_dwFaceCount )`


### DxFrameAttribute::SetFrameAttribute — [L57–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L57-L65)

`void DxFrameAttribute::SetFrameAttribute( DxFrame* pFrame, const DWORD& dwVertexStart, const DWORD& dwVertexCount, const DWORD& dwFaceStart, const DWORD& dwFaceCount )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L60) **assignment_expression** `m_pFrameLink = pFrame`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L61) **assignment_expression** `m_dwVertexStart = dwVertexStart`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L62) **assignment_expression** `m_dwVertexCount = dwVertexCount`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L63) **assignment_expression** `m_dwFaceStart = dwFaceStart`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L64) **assignment_expression** `m_dwFaceCount = dwFaceCount`


### DxFrameAttribute::Save — [L67–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L67-L86)

`void DxFrameAttribute::Save( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L69) **binary_expression** `SFile << m_dwVertexStart`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L70) **binary_expression** `SFile << m_dwVertexCount`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L71) **binary_expression** `SFile << m_dwFaceStart`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L72) **binary_expression** `SFile << m_dwFaceCount`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L74) **if_statement** `if( m_pFrameLink->szName )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L76) **binary_expression** `SFile << (BOOL)TRUE`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L76) **cast_expression** `(BOOL)TRUE`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L77) **init_declarator** `nCount = 0`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L78) **assignment_expression** `nCount = (UINT)strlen(m_pFrameLink->szName)+1`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L78) **binary_expression** `(UINT)strlen(m_pFrameLink->szName)+1`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L78) **call_expression** `strlen(m_pFrameLink->szName)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L78) **cast_expression** `(UINT)strlen(m_pFrameLink->szName)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L79) **binary_expression** `SFile << nCount`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L80) **binary_expression** `sizeof(char)*nCount`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L80) **call_expression** `SFile.WriteBuffer( m_pFrameLink->szName, sizeof(char)*nCount )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L80) **sizeof_expression** `sizeof(char)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L84) **binary_expression** `SFile << (BOOL)FALSE`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L84) **cast_expression** `(BOOL)FALSE`


### DxFrameAttribute::Load — [L88–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L88-L110)

`void DxFrameAttribute::Load( CSerialFile& SFile, DxAnimationMan* pAniManHead )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L90) **call_expression** `CleanUp()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L92) **binary_expression** `SFile >> m_dwVertexStart`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L93) **binary_expression** `SFile >> m_dwVertexCount`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L94) **binary_expression** `SFile >> m_dwFaceStart`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L95) **binary_expression** `SFile >> m_dwFaceCount`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L98) **binary_expression** `SFile >> bExist`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L99) **if_statement** `if( bExist )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L101) **init_declarator** `nCount = 0`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L102) **binary_expression** `SFile >> nCount`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L103) **init_declarator** `* pFrameName = new char[nCount]`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L103) **new_expression** `new char[nCount]`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L104) **binary_expression** `sizeof(char)*nCount`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L104) **call_expression** `SFile.ReadBuffer( pFrameName, sizeof(char)*nCount )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L104) **sizeof_expression** `sizeof(char)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L106) **assignment_expression** `m_pFrameLink = pAniManHead->FindFrame( pFrameName )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L106) **call_expression** `pAniManHead->FindFrame( pFrameName )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L108) **call_expression** `SAFE_DELETE_ARRAY( pFrameName )`


### DxFrameAniVBTEX::ANIMESH::ANIMESH — [L116–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L116-L124)

`DxFrameAniVBTEX::ANIMESH::ANIMESH() : m_dwVertices(0L), m_pVB(NULL), m_dwFaces(0L), m_pIB(NULL), m_pFrameAttrib(NULL), m_pNext(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxFrameAniVBTEX::ANIMESH::~ANIMESH — [L126–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L126-L131)

`DxFrameAniVBTEX::ANIMESH::~ANIMESH()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L128) **call_expression** `CleanUp()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L130) **call_expression** `SAFE_DELETE( m_pNext )`


### DxFrameAniVBTEX::ANIMESH::CleanUp — [L133–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L133-L141)

`void DxFrameAniVBTEX::ANIMESH::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L135) **assignment_expression** `m_dwVertices = 0L`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L136) **assignment_expression** `m_dwFaces = 0L`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L137) **call_expression** `SAFE_RELEASE( m_pVB )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L138) **call_expression** `SAFE_RELEASE( m_pIB )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L140) **call_expression** `SAFE_DELETE( m_pFrameAttrib )`


### DxFrameAniVBTEX::ANIMESH::CreateMesh — [L143–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L143-L164)

`void DxFrameAniVBTEX::ANIMESH::CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, VERTEX* pArrayVB, const DWORD& dwVertices, WORD* pArrayIB, const DWORD& dwFaces, DxFrameAttribute* pAttribute )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L146) **assignment_expression** `m_pFrameAttrib = pAttribute`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L148) **assignment_expression** `m_dwVertices = dwVertices`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L149) **assignment_expression** `m_dwFaces = dwFaces`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L151) **call_expression** `SAFE_RELEASE( m_pVB )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L152) **binary_expression** `sizeof(VERTEX)*m_dwVertices`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L152) **call_expression** `pd3dDevice->CreateVertexBuffer( sizeof(VERTEX)*m_dwVertices, 0L, VERTEX::FVF, D3DPOOL_MANAGED, &m_pVB, NULL )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L152) **sizeof_expression** `sizeof(VERTEX)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L154) **call_expression** `m_pVB->Lock( 0L, 0L, (VOID**)&pVertices, 0L )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L154) **cast_expression** `(VOID**)&pVertices`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L155) **binary_expression** `sizeof(VERTEX)*m_dwVertices`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L155) **call_expression** `memcpy( pVertices, pArrayVB, sizeof(VERTEX)*m_dwVertices )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L155) **sizeof_expression** `sizeof(VERTEX)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L156) **call_expression** `m_pVB->Unlock()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L158) **call_expression** `SAFE_RELEASE( m_pIB )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L159) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L159) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L159) **call_expression** `pd3dDevice->CreateIndexBuffer( sizeof(WORD)*m_dwFaces*3, 0L, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L159) **sizeof_expression** `sizeof(WORD)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L161) **call_expression** `m_pIB->Lock( 0L, 0L, (VOID**)&pIndices, 0L )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L161) **cast_expression** `(VOID**)&pIndices`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L162) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L162) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L162) **call_expression** `memcpy( pIndices, pArrayIB, sizeof(WORD)*m_dwFaces*3 )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L162) **sizeof_expression** `sizeof(WORD)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L163) **call_expression** `m_pIB->Unlock()`


### DxFrameAniVBTEX::ANIMESH::Save — [L166–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L166-L197)

`void DxFrameAniVBTEX::ANIMESH::Save( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L168) **binary_expression** `SFile << m_dwVertices`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L169) **binary_expression** `SFile << m_dwFaces`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L172) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pVertices, 0L )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L172) **cast_expression** `(VOID**)&pVertices`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L173) **binary_expression** `sizeof(VERTEX)*m_dwVertices`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L173) **call_expression** `SFile.WriteBuffer( pVertices, sizeof(VERTEX)*m_dwVertices )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L173) **sizeof_expression** `sizeof(VERTEX)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L174) **call_expression** `m_pVB->Unlock()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L177) **call_expression** `m_pIB->Lock( 0, 0, (VOID**)&pIndices, 0L )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L177) **cast_expression** `(VOID**)&pIndices`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L178) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L178) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L178) **call_expression** `SFile.WriteBuffer( pIndices, sizeof(WORD)*m_dwFaces*3 )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L178) **sizeof_expression** `sizeof(WORD)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L179) **call_expression** `m_pIB->Unlock()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L181) **init_declarator** `nCount = 0`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L182) **init_declarator** `* pCur = m_pFrameAttrib`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L183) **while_statement** `while( pCur )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L185) **update_expression** `++nCount`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L186) **assignment_expression** `pCur = pCur->m_pNext`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L189) **binary_expression** `SFile << nCount`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L191) **assignment_expression** `pCur = m_pFrameAttrib`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L192) **while_statement** `while( pCur )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L194) **call_expression** `pCur->Save( SFile )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L195) **assignment_expression** `pCur = pCur->m_pNext`


### DxFrameAniVBTEX::ANIMESH::Load — [L199–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L199-L235)

`void DxFrameAniVBTEX::ANIMESH::Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxAnimationMan* pAniManHead )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L202) **call_expression** `CleanUp()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L205) **binary_expression** `SFile >> m_dwVertices`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L206) **binary_expression** `SFile >> m_dwFaces`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L208) **call_expression** `SAFE_RELEASE( m_pVB )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L209) **binary_expression** `sizeof(VERTEX)*m_dwVertices`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L209) **call_expression** `pd3dDevice->CreateVertexBuffer( sizeof(VERTEX)*m_dwVertices, 0L, VERTEX::FVF, D3DPOOL_MANAGED, &m_pVB, NULL )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L209) **sizeof_expression** `sizeof(VERTEX)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L211) **call_expression** `m_pVB->Lock( 0L, 0L, (VOID**)&pVertices, 0L )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L211) **cast_expression** `(VOID**)&pVertices`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L212) **binary_expression** `sizeof(VERTEX)*m_dwVertices`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L212) **call_expression** `SFile.ReadBuffer( pVertices, sizeof(VERTEX)*m_dwVertices )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L212) **sizeof_expression** `sizeof(VERTEX)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L213) **call_expression** `m_pVB->Unlock()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L215) **call_expression** `SAFE_RELEASE( m_pIB )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L216) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L216) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L216) **call_expression** `pd3dDevice->CreateIndexBuffer( sizeof(WORD)*m_dwFaces*3, 0L, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L216) **sizeof_expression** `sizeof(WORD)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L218) **call_expression** `m_pIB->Lock( 0L, 0L, (VOID**)&pIndices, 0L )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L218) **cast_expression** `(VOID**)&pIndices`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L219) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L219) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L219) **call_expression** `SFile.ReadBuffer( pIndices, sizeof(WORD)*m_dwFaces*3 )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L219) **sizeof_expression** `sizeof(WORD)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L220) **call_expression** `m_pIB->Unlock()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L222) **init_declarator** `nCount = 0`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L223) **binary_expression** `SFile >> nCount`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L225) **binary_expression** `i<nCount`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L225) **for_statement** `for( UINT i=0; i<nCount; ++i )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L225) **init_declarator** `i=0`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L225) **update_expression** `++i`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L227) **init_declarator** `* pCur = new DxFrameAttribute`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L227) **new_expression** `new DxFrameAttribute`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L228) **call_expression** `pCur->Load( SFile, pAniManHead )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L230) **assignment_expression** `pCur->m_pNext = m_pFrameAttrib`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L231) **assignment_expression** `m_pFrameAttrib = pCur`


### DxFrameAniVBTEX::DxFrameAniVBTEX — [L246–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L246-L258)

`DxFrameAniVBTEX::DxFrameAniVBTEX() : m_pArrayVB(NULL), m_pArrayIB(NULL), m_dwNumVB(0L), m_dwFaces(0L), m_pAniMesh(NULL), m_pTexName(NULL), m_pTex(NULL), m_emType(TextureManager::EMTT_NORMAL), m_dwFlag(0L), m_pFrameAttribHead(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxFrameAniVBTEX::~DxFrameAniVBTEX — [L260–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L260-L263)

`DxFrameAniVBTEX::~DxFrameAniVBTEX()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L262) **call_expression** `CleanUp()`


### DxFrameAniVBTEX::CleanUp — [L265–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L265-L276)

`void DxFrameAniVBTEX::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L267) **assignment_expression** `m_dwNumVB = 0L`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L268) **assignment_expression** `m_dwFaces = 0L`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L269) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayVB )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L270) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayIB )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L271) **call_expression** `SAFE_DELETE( m_pFrameAttribHead )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L273) **call_expression** `SAFE_DELETE( m_pAniMesh )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L274) **call_expression** `TextureManager::ReleaseTexture( m_pTexName, m_pTex )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L275) **call_expression** `SAFE_DELETE_ARRAY( m_pTexName )`


### DxFrameAniVBTEX::Render — [L278–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L278-L331)

`void DxFrameAniVBTEX::Render( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L280) **if_statement** `if( !m_pTex )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L280) **unary_expression** `!m_pTex`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L282) **call_expression** `TextureManager::GetTexture( m_pTexName, m_pTex )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L283) **assignment_expression** `m_emType = TextureManager::GetTexType( m_pTexName )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L283) **call_expression** `TextureManager::GetTexType( m_pTexName )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L285) **if_statement** `if( !m_pTex )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L285) **return_statement** `return;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L285) **unary_expression** `!m_pTex`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L287) **call_expression** `pd3dDevice->SetTexture( 0, m_pTex )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L289) **init_declarator** `fBias = -0.0000f`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L290) **switch_statement** `switch( m_emType )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L292) **case_statement** `case TextureManager::EMTT_ALPHA_HARD`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L293) **call_expression** `DxRenderStates::GetInstance()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L293) **call_expression** `DxRenderStates::GetInstance().SetOnAlphaMap( pd3dDevice )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L294) **break_statement** `break;`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L295) **case_statement** `case TextureManager::EMTT_ALPHA_SOFT`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L296) **call_expression** `DxRenderStates::GetInstance()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L296) **call_expression** `DxRenderStates::GetInstance().SetOnSoftAlphaMap( pd3dDevice )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L297) **break_statement** `break;`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L298) **case_statement** `case TextureManager::EMTT_ALPHA_SOFT01`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L299) **assignment_expression** `fBias = -0.0001f`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L300) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DEPTHBIAS, *((DWORD*)&fBias) )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L300) **cast_expression** `(DWORD*)&fBias`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L301) **call_expression** `DxRenderStates::GetInstance()`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L301) **call_expression** `DxRenderStates::GetInstance().SetOnSoftAlphaMap( pd3dDevice )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L302) **break_statement** `break;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L303) **case_statement** `case TextureManager::EMTT_ALPHA_SOFT02`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L304) **assignment_expression** `fBias = -0.0002f`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L305) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DEPTHBIAS, *((DWORD*)&fBias) )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L305) **cast_expression** `(DWORD*)&fBias`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L306) **call_expression** `DxRenderStates::GetInstance()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L306) **call_expression** `DxRenderStates::GetInstance().SetOnSoftAlphaMap( pd3dDevice )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L307) **break_statement** `break;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L310) **call_expression** `RenderOnly( pd3dDevice )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L312) **switch_statement** `switch( m_emType )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L314) **case_statement** `case TextureManager::EMTT_ALPHA_HARD`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L315) **call_expression** `DxRenderStates::GetInstance()`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L315) **call_expression** `DxRenderStates::GetInstance().ReSetOnAlphaMap( pd3dDevice )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L316) **break_statement** `break;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L317) **case_statement** `case TextureManager::EMTT_ALPHA_SOFT`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L318) **call_expression** `DxRenderStates::GetInstance()`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L318) **call_expression** `DxRenderStates::GetInstance().ReSetOnSoftAlphaMap( pd3dDevice )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L319) **break_statement** `break;`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L320) **case_statement** `case TextureManager::EMTT_ALPHA_SOFT01`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L321) **assignment_expression** `fBias = 0.0000f`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L322) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DEPTHBIAS, *((DWORD*)&fBias) )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L322) **cast_expression** `(DWORD*)&fBias`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L323) **call_expression** `DxRenderStates::GetInstance()`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L323) **call_expression** `DxRenderStates::GetInstance().ReSetOnSoftAlphaMap( pd3dDevice )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L324) **break_statement** `break;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L325) **case_statement** `case TextureManager::EMTT_ALPHA_SOFT02`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L326) **assignment_expression** `fBias = 0.0000f`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L327) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DEPTHBIAS, *((DWORD*)&fBias) )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L327) **cast_expression** `(DWORD*)&fBias`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L328) **call_expression** `DxRenderStates::GetInstance()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L328) **call_expression** `DxRenderStates::GetInstance().ReSetOnSoftAlphaMap( pd3dDevice )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L329) **break_statement** `break;`


### DxFrameAniVBTEX::RenderOnly — [L333–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L333-L351)

`void DxFrameAniVBTEX::RenderOnly( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L335) **init_declarator** `* pCur = m_pAniMesh`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L336) **while_statement** `while( pCur )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L338) **call_expression** `pd3dDevice->SetFVF( VERTEX::FVF )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L339) **call_expression** `pd3dDevice->SetStreamSource( 0, pCur->m_pVB, 0, sizeof(VERTEX) )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L339) **sizeof_expression** `sizeof(VERTEX)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L340) **call_expression** `pd3dDevice->SetIndices( pCur->m_pIB )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L342) **init_declarator** `* pCurAttrib = pCur->m_pFrameAttrib`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L343) **while_statement** `while( pCurAttrib )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L345) **call_expression** `pCurAttrib->Render( pd3dDevice )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L346) **assignment_expression** `pCurAttrib = pCurAttrib->m_pNext`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L349) **assignment_expression** `pCur = pCur->m_pNext`


### DxFrameAniVBTEX::RenderTexEff — [L353–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L353-L381)

`void DxFrameAniVBTEX::RenderTexEff( LPDIRECT3DDEVICEQ pd3dDevice, DxTextureEffMan::MAPTEXEFF* pmapTexEff )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L355) **if_statement** `if( !pmapTexEff )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L355) **return_statement** `return;`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L355) **unary_expression** `!pmapTexEff`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L356) **binary_expression** `m_dwFlag&DEF_TEXEFF_ALL`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L356) **if_statement** `if( !(m_dwFlag&DEF_TEXEFF_ALL) )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L356) **return_statement** `return;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L356) **unary_expression** `!(m_dwFlag&DEF_TEXEFF_ALL)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L358) **call_expression** `pmapTexEff->find( m_pTexName )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L358) **init_declarator** `iter = pmapTexEff->find( m_pTexName )`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L359) **binary_expression** `iter!=pmapTexEff->end()`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L359) **call_expression** `pmapTexEff->end()`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L359) **if_statement** `if( iter!=pmapTexEff->end() )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L361) **init_declarator** `* pCur = (*iter).second`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L362) **while_statement** `while( pCur )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L364) **call_expression** `pCur->GetTypeID()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L364) **switch_statement** `switch( pCur->GetTypeID() )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L366) **case_statement** `case DEF_TEXEFF_DIFFUSE`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L367) **call_expression** `((DxTexEffDiffuse*)pCur)->SetRenderBegin( pd3dDevice )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L367) **cast_expression** `(DxTexEffDiffuse*)pCur`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L368) **call_expression** `RenderOnly( pd3dDevice )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L369) **call_expression** `((DxTexEffDiffuse*)pCur)->SetRenderEnd( pd3dDevice )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L369) **cast_expression** `(DxTexEffDiffuse*)pCur`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L370) **break_statement** `break;`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L371) **case_statement** `case DEF_TEXEFF_SPECULAR`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L372) **call_expression** `((DxTexEffSpecular*)pCur)->SetRenderBegin( pd3dDevice )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L372) **cast_expression** `(DxTexEffSpecular*)pCur`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L373) **call_expression** `RenderOnly( pd3dDevice )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L374) **call_expression** `((DxTexEffSpecular*)pCur)->SetRenderEnd( pd3dDevice )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L374) **cast_expression** `(DxTexEffSpecular*)pCur`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L375) **break_statement** `break;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L378) **assignment_expression** `pCur = pCur->m_pNext`


### DxFrameAniVBTEX::AddCloneMesh — [L383–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L383-L503)

`void DxFrameAniVBTEX::AddCloneMesh( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pFrame, LPD3DXMESH pMesh, const DWORD& dwVertexStart, const DWORD& dwVertexCount, const DWORD& dwFaceStart, const DWORD& dwFaceCount )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L389) **binary_expression** `m_dwNumVB + dwVertexCount`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L389) **binary_expression** `m_dwNumVB + dwVertexCount > 65000`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L389) **if_statement** `if( m_dwNumVB + dwVertexCount > 65000 )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L391) **call_expression** `CreateMesh( pd3dDevice )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L394) **init_declarator** `dwNumPREV = 0`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L396) **if_statement** `if( m_pArrayVB )`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L399) **init_declarator** `* pArrayTEMP = new VERTEX[m_dwNumVB]`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L399) **new_expression** `new VERTEX[m_dwNumVB]`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L400) **binary_expression** `sizeof(VERTEX)*m_dwNumVB`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L400) **call_expression** `memcpy( pArrayTEMP, m_pArrayVB, sizeof(VERTEX)*m_dwNumVB )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L400) **sizeof_expression** `sizeof(VERTEX)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L403) **assignment_expression** `dwNumPREV = m_dwNumVB`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L404) **assignment_expression** `m_dwNumVB += dwVertexCount`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L407) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayVB )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L408) **assignment_expression** `m_pArrayVB = new VERTEX[m_dwNumVB]`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L408) **new_expression** `new VERTEX[m_dwNumVB]`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L409) **binary_expression** `sizeof(VERTEX)*dwNumPREV`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L409) **call_expression** `memcpy( m_pArrayVB, pArrayTEMP, sizeof(VERTEX)*dwNumPREV )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L409) **sizeof_expression** `sizeof(VERTEX)`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L410) **call_expression** `SAFE_DELETE_ARRAY( pArrayTEMP )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L415) **call_expression** `pMesh->GetVertexBuffer( &pVB )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L416) **binary_expression** `sizeof(VERTEX)*dwVertexCount`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L416) **binary_expression** `sizeof(VERTEX)*dwVertexStart`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L416) **call_expression** `pVB->Lock( sizeof(VERTEX)*dwVertexStart, sizeof(VERTEX)*dwVertexCount, (VOID**)&pVertices, D3DLOCK_READONLY )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L416) **cast_expression** `(VOID**)&pVertices`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L416) **sizeof_expression** `sizeof(VERTEX)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L417) **binary_expression** `m_pArrayVB+dwNumPREV`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L417) **binary_expression** `sizeof(VERTEX)*dwVertexCount`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L417) **call_expression** `memcpy( m_pArrayVB+dwNumPREV, pVertices, sizeof(VERTEX)*dwVertexCount )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L417) **sizeof_expression** `sizeof(VERTEX)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L418) **call_expression** `pVB->Unlock()`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L422) **assignment_expression** `dwNumPREV = 0`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L423) **assignment_expression** `m_dwNumVB = dwVertexCount`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L425) **assignment_expression** `m_pArrayVB = new VERTEX[m_dwNumVB]`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L425) **new_expression** `new VERTEX[m_dwNumVB]`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L427) **call_expression** `pMesh->GetVertexBuffer( &pVB )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L430) **binary_expression** `sizeof(VERTEX)*dwVertexCount`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L430) **binary_expression** `sizeof(VERTEX)*dwVertexStart`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L430) **call_expression** `pVB->Lock( sizeof(VERTEX)*dwVertexStart, sizeof(VERTEX)*dwVertexCount, (VOID**)&pVertices, D3DLOCK_READONLY )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L430) **cast_expression** `(VOID**)&pVertices`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L430) **sizeof_expression** `sizeof(VERTEX)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L431) **binary_expression** `sizeof(VERTEX)*dwVertexCount`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L431) **call_expression** `memcpy( m_pArrayVB, pVertices, sizeof(VERTEX)*dwVertexCount )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L431) **sizeof_expression** `sizeof(VERTEX)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L432) **call_expression** `pVB->Unlock()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L438) **init_declarator** `dwFacesNUMPREV = 0`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L440) **if_statement** `if( m_pArrayIB )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L443) **binary_expression** `m_dwFaces*3`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L443) **init_declarator** `* pArrayTEMP = new WORD[m_dwFaces*3]`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L443) **new_expression** `new WORD[m_dwFaces*3]`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L444) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L444) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L444) **call_expression** `memcpy( pArrayTEMP, m_pArrayIB, sizeof(WORD)*m_dwFaces*3 )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L444) **sizeof_expression** `sizeof(WORD)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L447) **assignment_expression** `dwFacesNUMPREV = m_dwFaces`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L448) **assignment_expression** `m_dwFaces += dwFaceCount`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L451) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayIB )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L452) **assignment_expression** `m_pArrayIB = new WORD[m_dwFaces*3]`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L452) **binary_expression** `m_dwFaces*3`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L452) **new_expression** `new WORD[m_dwFaces*3]`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L453) **binary_expression** `sizeof(WORD)*dwFacesNUMPREV`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L453) **binary_expression** `sizeof(WORD)*dwFacesNUMPREV*3`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L453) **call_expression** `memcpy( m_pArrayIB, pArrayTEMP, sizeof(WORD)*dwFacesNUMPREV*3 )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L453) **sizeof_expression** `sizeof(WORD)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L454) **call_expression** `SAFE_DELETE_ARRAY( pArrayTEMP )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L459) **call_expression** `pMesh->GetIndexBuffer( &pIB )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L460) **binary_expression** `sizeof(WORD)*dwFaceCount`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L460) **binary_expression** `sizeof(WORD)*dwFaceCount*3`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L460) **binary_expression** `sizeof(WORD)*dwFaceStart`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L460) **binary_expression** `sizeof(WORD)*dwFaceStart*3`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L460) **call_expression** `pIB->Lock( sizeof(WORD)*dwFaceStart*3, sizeof(WORD)*dwFaceCount*3, (VOID**)&pIndices, D3DLOCK_READONLY )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L460) **cast_expression** `(VOID**)&pIndices`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L460) **sizeof_expression** `sizeof(WORD)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L462) **init_declarator** `nCount = 0`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L463) **binary_expression** `dwFacesNUMPREV+dwFaceCount`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L463) **binary_expression** `i<dwFacesNUMPREV+dwFaceCount`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L463) **for_statement** `for( UINT i=dwFacesNUMPREV; i<dwFacesNUMPREV+dwFaceCount; ++i, ++nCount )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L463) **init_declarator** `i=dwFacesNUMPREV`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L463) **update_expression** `++i`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L463) **update_expression** `++nCount`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L465) **assignment_expression** `m_pArrayIB[i*3+0] = (WORD)(pIndices[nCount*3+0] - dwVertexStart + dwNumPREV)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L465) **binary_expression** `i*3`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L465) **binary_expression** `i*3+0`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L465) **binary_expression** `nCount*3`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L465) **binary_expression** `nCount*3+0`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L465) **binary_expression** `pIndices[nCount*3+0] - dwVertexStart`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L465) **binary_expression** `pIndices[nCount*3+0] - dwVertexStart + dwNumPREV`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L465) **call_expression** `(WORD)(pIndices[nCount*3+0] - dwVertexStart + dwNumPREV)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L466) **assignment_expression** `m_pArrayIB[i*3+1] = (WORD)(pIndices[nCount*3+1] - dwVertexStart + dwNumPREV)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L466) **binary_expression** `i*3`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L466) **binary_expression** `i*3+1`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L466) **binary_expression** `nCount*3`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L466) **binary_expression** `nCount*3+1`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L466) **binary_expression** `pIndices[nCount*3+1] - dwVertexStart`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L466) **binary_expression** `pIndices[nCount*3+1] - dwVertexStart + dwNumPREV`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L466) **call_expression** `(WORD)(pIndices[nCount*3+1] - dwVertexStart + dwNumPREV)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L467) **assignment_expression** `m_pArrayIB[i*3+2] = (WORD)(pIndices[nCount*3+2] - dwVertexStart + dwNumPREV)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L467) **binary_expression** `i*3`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L467) **binary_expression** `i*3+2`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L467) **binary_expression** `nCount*3`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L467) **binary_expression** `nCount*3+2`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L467) **binary_expression** `pIndices[nCount*3+2] - dwVertexStart`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L467) **binary_expression** `pIndices[nCount*3+2] - dwVertexStart + dwNumPREV`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L467) **call_expression** `(WORD)(pIndices[nCount*3+2] - dwVertexStart + dwNumPREV)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L470) **call_expression** `pIB->Unlock()`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L474) **assignment_expression** `dwFacesNUMPREV = 0`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L475) **assignment_expression** `m_dwFaces = dwFaceCount`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L477) **assignment_expression** `m_pArrayIB = new WORD[dwFaceCount*3]`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L477) **binary_expression** `dwFaceCount*3`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L477) **new_expression** `new WORD[dwFaceCount*3]`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L479) **call_expression** `pMesh->GetIndexBuffer( &pIB )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L482) **binary_expression** `sizeof(WORD)*dwFaceCount`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L482) **binary_expression** `sizeof(WORD)*dwFaceCount*3`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L482) **binary_expression** `sizeof(WORD)*dwFaceStart`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L482) **binary_expression** `sizeof(WORD)*dwFaceStart*3`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L482) **call_expression** `pIB->Lock( sizeof(WORD)*dwFaceStart*3, sizeof(WORD)*dwFaceCount*3, (VOID**)&pIndices, D3DLOCK_READONLY )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L482) **cast_expression** `(VOID**)&pIndices`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L482) **sizeof_expression** `sizeof(WORD)`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L484) **init_declarator** `nCount = 0`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L485) **binary_expression** `dwFacesNUMPREV+dwFaceCount`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L485) **binary_expression** `i<dwFacesNUMPREV+dwFaceCount`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L485) **for_statement** `for( UINT i=dwFacesNUMPREV; i<dwFacesNUMPREV+dwFaceCount; ++i, ++nCount )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L485) **init_declarator** `i=dwFacesNUMPREV`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L485) **update_expression** `++i`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L485) **update_expression** `++nCount`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L487) **assignment_expression** `m_pArrayIB[i*3+0] = (WORD)(pIndices[nCount*3+0] - dwVertexStart + dwNumPREV)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L487) **binary_expression** `i*3`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L487) **binary_expression** `i*3+0`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L487) **binary_expression** `nCount*3`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L487) **binary_expression** `nCount*3+0`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L487) **binary_expression** `pIndices[nCount*3+0] - dwVertexStart`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L487) **binary_expression** `pIndices[nCount*3+0] - dwVertexStart + dwNumPREV`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L487) **call_expression** `(WORD)(pIndices[nCount*3+0] - dwVertexStart + dwNumPREV)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L488) **assignment_expression** `m_pArrayIB[i*3+1] = (WORD)(pIndices[nCount*3+1] - dwVertexStart + dwNumPREV)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L488) **binary_expression** `i*3`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L488) **binary_expression** `i*3+1`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L488) **binary_expression** `nCount*3`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L488) **binary_expression** `nCount*3+1`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L488) **binary_expression** `pIndices[nCount*3+1] - dwVertexStart`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L488) **binary_expression** `pIndices[nCount*3+1] - dwVertexStart + dwNumPREV`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L488) **call_expression** `(WORD)(pIndices[nCount*3+1] - dwVertexStart + dwNumPREV)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L489) **assignment_expression** `m_pArrayIB[i*3+2] = (WORD)(pIndices[nCount*3+2] - dwVertexStart + dwNumPREV)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L489) **binary_expression** `i*3`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L489) **binary_expression** `i*3+2`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L489) **binary_expression** `nCount*3`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L489) **binary_expression** `nCount*3+2`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L489) **binary_expression** `pIndices[nCount*3+2] - dwVertexStart`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L489) **binary_expression** `pIndices[nCount*3+2] - dwVertexStart + dwNumPREV`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L489) **call_expression** `(WORD)(pIndices[nCount*3+2] - dwVertexStart + dwNumPREV)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L492) **call_expression** `pIB->Unlock()`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L499) **init_declarator** `* pNew = new DxFrameAttribute`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L499) **new_expression** `new DxFrameAttribute`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L500) **call_expression** `pNew->SetFrameAttribute( pFrame, dwNumPREV, dwVertexCount, dwFacesNUMPREV, dwFaceCount )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L501) **assignment_expression** `pNew->m_pNext = m_pFrameAttribHead`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L502) **assignment_expression** `m_pFrameAttribHead = pNew`


### DxFrameAniVBTEX::AddCloneMesh — [L505–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L505-L616)

`void DxFrameAniVBTEX::AddCloneMesh( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pFrame, LPDIRECT3DVERTEXBUFFERQ pVB, LPDIRECT3DINDEXBUFFERQ pIB, const DWORD& dwVertexStart, const DWORD& dwVertexCount, const DWORD& dwFaceStart, const DWORD& dwFaceCount )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L510) **binary_expression** `m_dwNumVB + dwVertexCount`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L510) **binary_expression** `m_dwNumVB + dwVertexCount > 65000`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L510) **if_statement** `if( m_dwNumVB + dwVertexCount > 65000 )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L512) **call_expression** `CreateMesh( pd3dDevice )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L515) **init_declarator** `dwNumPREV = 0`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L517) **if_statement** `if( m_pArrayVB )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L520) **init_declarator** `* pArrayTEMP = new VERTEX[m_dwNumVB]`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L520) **new_expression** `new VERTEX[m_dwNumVB]`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L521) **binary_expression** `sizeof(VERTEX)*m_dwNumVB`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L521) **call_expression** `memcpy( pArrayTEMP, m_pArrayVB, sizeof(VERTEX)*m_dwNumVB )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L521) **sizeof_expression** `sizeof(VERTEX)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L524) **assignment_expression** `dwNumPREV = m_dwNumVB`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L525) **assignment_expression** `m_dwNumVB += dwVertexCount`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L528) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayVB )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L529) **assignment_expression** `m_pArrayVB = new VERTEX[m_dwNumVB]`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L529) **new_expression** `new VERTEX[m_dwNumVB]`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L530) **binary_expression** `sizeof(VERTEX)*dwNumPREV`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L530) **call_expression** `memcpy( m_pArrayVB, pArrayTEMP, sizeof(VERTEX)*dwNumPREV )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L530) **sizeof_expression** `sizeof(VERTEX)`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L531) **call_expression** `SAFE_DELETE_ARRAY( pArrayTEMP )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L535) **binary_expression** `sizeof(VERTEX)*dwVertexCount`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L535) **binary_expression** `sizeof(VERTEX)*dwVertexStart`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L535) **call_expression** `pVB->Lock( sizeof(VERTEX)*dwVertexStart, sizeof(VERTEX)*dwVertexCount, (VOID**)&pVertices, D3DLOCK_READONLY )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L535) **cast_expression** `(VOID**)&pVertices`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L535) **sizeof_expression** `sizeof(VERTEX)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L536) **binary_expression** `sizeof(VERTEX)*dwVertexCount`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L536) **call_expression** `memcpy( &m_pArrayVB[dwNumPREV], pVertices, sizeof(VERTEX)*dwVertexCount )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L536) **sizeof_expression** `sizeof(VERTEX)`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L537) **call_expression** `pVB->Unlock()`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L541) **assignment_expression** `dwNumPREV = 0`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L542) **assignment_expression** `m_dwNumVB = dwVertexCount`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L544) **assignment_expression** `m_pArrayVB = new VERTEX[m_dwNumVB]`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L544) **new_expression** `new VERTEX[m_dwNumVB]`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L547) **binary_expression** `sizeof(VERTEX)*dwVertexCount`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L547) **binary_expression** `sizeof(VERTEX)*dwVertexStart`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L547) **call_expression** `pVB->Lock( sizeof(VERTEX)*dwVertexStart, sizeof(VERTEX)*dwVertexCount, (VOID**)&pVertices, D3DLOCK_READONLY )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L547) **cast_expression** `(VOID**)&pVertices`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L547) **sizeof_expression** `sizeof(VERTEX)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L548) **binary_expression** `sizeof(VERTEX)*dwVertexCount`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L548) **call_expression** `memcpy( m_pArrayVB, pVertices, sizeof(VERTEX)*dwVertexCount )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L548) **sizeof_expression** `sizeof(VERTEX)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L549) **call_expression** `pVB->Unlock()`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L555) **init_declarator** `dwFacesNUMPREV = 0`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L557) **if_statement** `if( m_pArrayIB )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L560) **binary_expression** `m_dwFaces*3`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L560) **init_declarator** `* pArrayTEMP = new WORD[m_dwFaces*3]`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L560) **new_expression** `new WORD[m_dwFaces*3]`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L561) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L561) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L561) **call_expression** `memcpy( pArrayTEMP, m_pArrayIB, sizeof(WORD)*m_dwFaces*3 )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L561) **sizeof_expression** `sizeof(WORD)`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L564) **assignment_expression** `dwFacesNUMPREV = m_dwFaces`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L565) **assignment_expression** `m_dwFaces += dwFaceCount`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L568) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayIB )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L569) **assignment_expression** `m_pArrayIB = new WORD[m_dwFaces*3]`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L569) **binary_expression** `m_dwFaces*3`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L569) **new_expression** `new WORD[m_dwFaces*3]`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L570) **binary_expression** `sizeof(WORD)*dwFacesNUMPREV`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L570) **binary_expression** `sizeof(WORD)*dwFacesNUMPREV*3`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L570) **call_expression** `memcpy( m_pArrayIB, pArrayTEMP, sizeof(WORD)*dwFacesNUMPREV*3 )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L570) **sizeof_expression** `sizeof(WORD)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L571) **call_expression** `SAFE_DELETE_ARRAY( pArrayTEMP )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L575) **binary_expression** `sizeof(WORD)*dwFaceCount`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L575) **binary_expression** `sizeof(WORD)*dwFaceCount*3`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L575) **binary_expression** `sizeof(WORD)*dwFaceStart`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L575) **binary_expression** `sizeof(WORD)*dwFaceStart*3`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L575) **call_expression** `pIB->Lock( sizeof(WORD)*dwFaceStart*3, sizeof(WORD)*dwFaceCount*3, (VOID**)&pIndices, D3DLOCK_READONLY )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L575) **cast_expression** `(VOID**)&pIndices`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L575) **sizeof_expression** `sizeof(WORD)`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L577) **init_declarator** `nCount = 0`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L578) **binary_expression** `dwFacesNUMPREV+dwFaceCount`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L578) **binary_expression** `i<dwFacesNUMPREV+dwFaceCount`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L578) **for_statement** `for( UINT i=dwFacesNUMPREV; i<dwFacesNUMPREV+dwFaceCount; ++i, ++nCount )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L578) **init_declarator** `i=dwFacesNUMPREV`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L578) **update_expression** `++i`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L578) **update_expression** `++nCount`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L580) **assignment_expression** `m_pArrayIB[i*3+0] = (WORD)(pIndices[nCount*3+0] - dwVertexStart + dwNumPREV)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L580) **binary_expression** `i*3`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L580) **binary_expression** `i*3+0`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L580) **binary_expression** `nCount*3`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L580) **binary_expression** `nCount*3+0`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L580) **binary_expression** `pIndices[nCount*3+0] - dwVertexStart`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L580) **binary_expression** `pIndices[nCount*3+0] - dwVertexStart + dwNumPREV`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L580) **call_expression** `(WORD)(pIndices[nCount*3+0] - dwVertexStart + dwNumPREV)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L581) **assignment_expression** `m_pArrayIB[i*3+1] = (WORD)(pIndices[nCount*3+1] - dwVertexStart + dwNumPREV)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L581) **binary_expression** `i*3`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L581) **binary_expression** `i*3+1`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L581) **binary_expression** `nCount*3`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L581) **binary_expression** `nCount*3+1`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L581) **binary_expression** `pIndices[nCount*3+1] - dwVertexStart`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L581) **binary_expression** `pIndices[nCount*3+1] - dwVertexStart + dwNumPREV`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L581) **call_expression** `(WORD)(pIndices[nCount*3+1] - dwVertexStart + dwNumPREV)`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L582) **assignment_expression** `m_pArrayIB[i*3+2] = (WORD)(pIndices[nCount*3+2] - dwVertexStart + dwNumPREV)`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L582) **binary_expression** `i*3`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L582) **binary_expression** `i*3+2`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L582) **binary_expression** `nCount*3`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L582) **binary_expression** `nCount*3+2`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L582) **binary_expression** `pIndices[nCount*3+2] - dwVertexStart`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L582) **binary_expression** `pIndices[nCount*3+2] - dwVertexStart + dwNumPREV`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L582) **call_expression** `(WORD)(pIndices[nCount*3+2] - dwVertexStart + dwNumPREV)`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L585) **call_expression** `pIB->Unlock()`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L589) **assignment_expression** `dwFacesNUMPREV = 0`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L590) **assignment_expression** `m_dwFaces = dwFaceCount`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L592) **assignment_expression** `m_pArrayIB = new WORD[dwFaceCount*3]`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L592) **binary_expression** `dwFaceCount*3`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L592) **new_expression** `new WORD[dwFaceCount*3]`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L595) **binary_expression** `sizeof(WORD)*dwFaceCount`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L595) **binary_expression** `sizeof(WORD)*dwFaceCount*3`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L595) **binary_expression** `sizeof(WORD)*dwFaceStart`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L595) **binary_expression** `sizeof(WORD)*dwFaceStart*3`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L595) **call_expression** `pIB->Lock( sizeof(WORD)*dwFaceStart*3, sizeof(WORD)*dwFaceCount*3, (VOID**)&pIndices, D3DLOCK_READONLY )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L595) **cast_expression** `(VOID**)&pIndices`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L595) **sizeof_expression** `sizeof(WORD)`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L597) **init_declarator** `nCount = 0`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L598) **binary_expression** `dwFacesNUMPREV+dwFaceCount`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L598) **binary_expression** `i<dwFacesNUMPREV+dwFaceCount`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L598) **for_statement** `for( UINT i=dwFacesNUMPREV; i<dwFacesNUMPREV+dwFaceCount; ++i, ++nCount )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L598) **init_declarator** `i=dwFacesNUMPREV`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L598) **update_expression** `++i`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L598) **update_expression** `++nCount`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L600) **assignment_expression** `m_pArrayIB[i*3+0] = (WORD)(pIndices[nCount*3+0] - dwVertexStart + dwNumPREV)`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L600) **binary_expression** `i*3`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L600) **binary_expression** `i*3+0`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L600) **binary_expression** `nCount*3`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L600) **binary_expression** `nCount*3+0`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L600) **binary_expression** `pIndices[nCount*3+0] - dwVertexStart`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L600) **binary_expression** `pIndices[nCount*3+0] - dwVertexStart + dwNumPREV`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L600) **call_expression** `(WORD)(pIndices[nCount*3+0] - dwVertexStart + dwNumPREV)`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L601) **assignment_expression** `m_pArrayIB[i*3+1] = (WORD)(pIndices[nCount*3+1] - dwVertexStart + dwNumPREV)`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L601) **binary_expression** `i*3`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L601) **binary_expression** `i*3+1`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L601) **binary_expression** `nCount*3`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L601) **binary_expression** `nCount*3+1`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L601) **binary_expression** `pIndices[nCount*3+1] - dwVertexStart`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L601) **binary_expression** `pIndices[nCount*3+1] - dwVertexStart + dwNumPREV`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L601) **call_expression** `(WORD)(pIndices[nCount*3+1] - dwVertexStart + dwNumPREV)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L602) **assignment_expression** `m_pArrayIB[i*3+2] = (WORD)(pIndices[nCount*3+2] - dwVertexStart + dwNumPREV)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L602) **binary_expression** `i*3`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L602) **binary_expression** `i*3+2`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L602) **binary_expression** `nCount*3`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L602) **binary_expression** `nCount*3+2`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L602) **binary_expression** `pIndices[nCount*3+2] - dwVertexStart`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L602) **binary_expression** `pIndices[nCount*3+2] - dwVertexStart + dwNumPREV`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L602) **call_expression** `(WORD)(pIndices[nCount*3+2] - dwVertexStart + dwNumPREV)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L605) **call_expression** `pIB->Unlock()`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L612) **init_declarator** `* pNew = new DxFrameAttribute`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L612) **new_expression** `new DxFrameAttribute`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L613) **call_expression** `pNew->SetFrameAttribute( pFrame, dwNumPREV, dwVertexCount, dwFacesNUMPREV, dwFaceCount )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L614) **assignment_expression** `pNew->m_pNext = m_pFrameAttribHead`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L615) **assignment_expression** `m_pFrameAttribHead = pNew`


### DxFrameAniVBTEX::CreateMesh — [L618–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L618-L655)

`void DxFrameAniVBTEX::CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, const char* pName, DxTextureEffMan* pTexEffMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L621) **call_expression** `CreateMesh( pd3dDevice )`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L624) **if_statement** `if( pName )`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L626) **call_expression** `TextureManager::ReleaseTexture( m_pTexName, m_pTex )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L627) **call_expression** `SAFE_DELETE_ARRAY( m_pTexName )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L628) **binary_expression** `strlen(pName)+1`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L628) **call_expression** `strlen(pName)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L628) **init_declarator** `nStrLen = strlen(pName)+1`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L629) **assignment_expression** `m_pTexName = new char[ nStrLen ]`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L629) **new_expression** `new char[ nStrLen ]`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L630) **call_expression** `StringCchCopy( m_pTexName, nStrLen, pName )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L631) **call_expression** `TextureManager::LoadTexture( m_pTexName, pd3dDevice, m_pTex, 0, 0, TRUE )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L633) **assignment_expression** `m_emType = TextureManager::GetTexType( m_pTexName )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L633) **call_expression** `TextureManager::GetTexType( m_pTexName )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L633) **if_statement** `if( m_pTex )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L636) **assignment_expression** `m_dwFlag = 0L`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L638) **call_expression** `pTexEffMan->GetMapTexEff()`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L638) **call_expression** `pTexEffMan->GetMapTexEff()->begin()`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L638) **init_declarator** `iter = pTexEffMan->GetMapTexEff()->begin()`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L639) **binary_expression** `iter!=pTexEffMan->GetMapTexEff()->end()`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L639) **call_expression** `pTexEffMan->GetMapTexEff()`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L639) **call_expression** `pTexEffMan->GetMapTexEff()->end()`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L639) **for_statement** `for( ; iter!=pTexEffMan->GetMapTexEff()->end(); ++iter )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L639) **update_expression** `++iter`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L641) **call_expression** `(*iter).second->GetTypeID()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L641) **init_declarator** `dwTypeID = (*iter).second->GetTypeID()`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L642) **switch_statement** `switch( dwTypeID )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L644) **case_statement** `case DEF_TEXEFF_DIFFUSE`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L645) **assignment_expression** `m_dwFlag \|= dwTypeID`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L646) **break_statement** `break;`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L647) **case_statement** `case DEF_TEXEFF_SPECULAR`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L648) **assignment_expression** `m_dwFlag \|= dwTypeID`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L649) **break_statement** `break;`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L650) **case_statement** `case DEF_TEXEFF_VISUALMATERIAL`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L651) **assignment_expression** `m_dwFlag \|= dwTypeID`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L652) **break_statement** `break;`


### DxFrameAniVBTEX::CreateMesh — [L657–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L657-L673)

`void DxFrameAniVBTEX::CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L659) **init_declarator** `* pAniMesh = new ANIMESH`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L659) **new_expression** `new ANIMESH`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L660) **call_expression** `pAniMesh->CreateMesh( pd3dDevice, m_pArrayVB, m_dwNumVB, m_pArrayIB, m_dwFaces, m_pFrameAttribHead )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L662) **assignment_expression** `m_dwNumVB = 0L`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L663) **assignment_expression** `m_dwFaces = 0L`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L664) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayVB )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L665) **call_expression** `SAFE_DELETE_ARRAY( m_pArrayIB )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L668) **assignment_expression** `pAniMesh->m_pNext = m_pAniMesh`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L669) **assignment_expression** `m_pAniMesh = pAniMesh`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L672) **assignment_expression** `m_pFrameAttribHead = NULL`


### DxFrameAniVBTEX::Save — [L675–701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L675-L701)

`void DxFrameAniVBTEX::Save( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L677) **binary_expression** `SFile << VERSION`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L679) **call_expression** `SFile.BeginBlock( EMBLOCK_01 )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L681) **binary_expression** `SFile << m_dwFlag`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L683) **init_declarator** `nCount = 0`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L684) **init_declarator** `* pCur = m_pAniMesh`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L685) **while_statement** `while( pCur )`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L687) **update_expression** `++nCount`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L688) **assignment_expression** `pCur = pCur->m_pNext`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L691) **binary_expression** `SFile << nCount`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L693) **assignment_expression** `pCur = m_pAniMesh`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L694) **while_statement** `while( pCur )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L696) **call_expression** `pCur->Save( SFile )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L697) **assignment_expression** `pCur = pCur->m_pNext`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L700) **call_expression** `SFile.EndBlock( EMBLOCK_01 )`


### DxFrameAniVBTEX::Load — [L703–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L703-L748)

`void DxFrameAniVBTEX::Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, DxAnimationMan* pAniManHead, const char* pName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L706) **call_expression** `CleanUp()`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L711) **binary_expression** `SFile >> dwVer`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L712) **binary_expression** `SFile >> dwSize`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L714) **binary_expression** `dwVer==VERSION`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L714) **if_statement** `if( dwVer==VERSION )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L716) **binary_expression** `SFile >> m_dwFlag`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L719) **call_expression** `TextureManager::ReleaseTexture( m_pTexName, m_pTex )`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L720) **call_expression** `SAFE_DELETE_ARRAY( m_pTexName )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L721) **if_statement** `if( pName )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L723) **binary_expression** `strlen(pName)+1`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L723) **call_expression** `strlen(pName)`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L723) **init_declarator** `nStrLen = strlen(pName)+1`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L724) **assignment_expression** `m_pTexName = new char[ nStrLen ]`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L724) **new_expression** `new char[ nStrLen ]`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L725) **call_expression** `StringCchCopy( m_pTexName, nStrLen, pName )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L727) **call_expression** `TextureManager::LoadTexture( m_pTexName, pd3dDevice, m_pTex, 0, 0, TRUE )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L728) **assignment_expression** `m_emType = TextureManager::GetTexType( m_pTexName )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L728) **call_expression** `TextureManager::GetTexType( m_pTexName )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L728) **if_statement** `if( m_pTex )`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L731) **init_declarator** `nCount = 0`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L732) **binary_expression** `SFile >> nCount`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L734) **binary_expression** `i<nCount`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L734) **for_statement** `for( UINT i=0; i<nCount; ++i )`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L734) **init_declarator** `i=0`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L734) **update_expression** `++i`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L736) **init_declarator** `* pCur = new ANIMESH`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L736) **new_expression** `new ANIMESH`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L737) **call_expression** `pCur->Load( pd3dDevice, SFile, pAniManHead )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L739) **assignment_expression** `pCur->m_pNext = m_pAniMesh`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L740) **assignment_expression** `m_pAniMesh = pCur`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L745) **call_expression** `SFile.GetfTell()`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L745) **init_declarator** `dwCurBuffer = SFile.GetfTell()`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L746) **binary_expression** `dwCurBuffer+dwSize`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L746) **call_expression** `SFile.SetOffSet( dwCurBuffer+dwSize )`


### DxFrameAni::DxFrameAni — [L756–758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L756-L758)

`DxFrameAni::DxFrameAni()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxFrameAni::~DxFrameAni — [L760–764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L760-L764)

`DxFrameAni::~DxFrameAni()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L762) **call_expression** `m_mapFrameAni.begin()`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L762) **call_expression** `m_mapFrameAni.end()`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L762) **call_expression** `std::for_each( m_mapFrameAni.begin(), m_mapFrameAni.end(), std_afunc::DeleteMapObject() )`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L762) **call_expression** `std_afunc::DeleteMapObject()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L763) **call_expression** `m_mapFrameAni.clear()`


### DxFrameAni::Render — [L766–774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L766-L774)

`void DxFrameAni::Render( LPDIRECT3DDEVICEQ pd3dDevice, DxTextureEffMan::MAPTEXEFF* pTexEffList )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L768) **call_expression** `m_mapFrameAni.begin()`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L768) **init_declarator** `iter = m_mapFrameAni.begin()`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L769) **binary_expression** `iter!=m_mapFrameAni.end()`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L769) **call_expression** `m_mapFrameAni.end()`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L769) **for_statement** `for( ; iter!=m_mapFrameAni.end(); ++iter )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L769) **update_expression** `++iter`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L771) **call_expression** `(*iter).second->Render( pd3dDevice )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L772) **call_expression** `(*iter).second->RenderTexEff( pd3dDevice, pTexEffList )`


### DxFrameAni::Render_EDIT — [L776–783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L776-L783)

`void DxFrameAni::Render_EDIT( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L778) **call_expression** `m_mapFrameAni.begin()`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L778) **init_declarator** `iter = m_mapFrameAni.begin()`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L779) **binary_expression** `iter!=m_mapFrameAni.end()`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L779) **call_expression** `m_mapFrameAni.end()`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L779) **for_statement** `for( ; iter!=m_mapFrameAni.end(); ++iter )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L779) **update_expression** `++iter`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L781) **call_expression** `(*iter).second->RenderOnly( pd3dDevice )`


### DxFrameAni::SetFrameLink — [L785–826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L785-L826)

`void DxFrameAni::SetFrameLink( LPDIRECT3DDEVICEQ pd3dDevice, DxFrame* pFrame )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L787) **init_declarator** `* pMeshs = pFrame->pmsMeshs`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L789) **if_statement** `if( pMeshs )`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L791) **init_declarator** `* pMesh = pMeshs->m_pDxOctreeMesh`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L792) **if_statement** `if( pMesh )`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L794) **init_declarator** `* pAttrib = pMesh->m_pAttribTable`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L795) **init_declarator** `dwAttrib = pMesh->m_dwAttribTableSize`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L798) **binary_expression** `i<dwAttrib`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L798) **for_statement** `for( UINT i=0; i<dwAttrib; ++ i )`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L798) **init_declarator** `i=0`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L798) **update_expression** `++ i`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L800) **assignment_expression** `nAttribIdCUR = pAttrib[i].AttribId`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L802) **call_expression** `m_mapFrameAni.find( pMeshs->strTextureFiles[ nAttribIdCUR ].GetString() )`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L802) **call_expression** `pMeshs->strTextureFiles[ nAttribIdCUR ].GetString()`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L802) **init_declarator** `iter = m_mapFrameAni.find( pMeshs->strTextureFiles[ nAttribIdCUR ].GetString() )`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L803) **binary_expression** `iter!=m_mapFrameAni.end()`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L803) **call_expression** `m_mapFrameAni.end()`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L803) **if_statement** `if( iter!=m_mapFrameAni.end() )`
- [L807–809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L807-L809) **call_expression** `(*iter).second->AddCloneMesh( pd3dDevice, pFrame, pMesh->m_pVB, pMesh->m_pIB, pAttrib[nAttribIdCUR].VertexStart, pAttrib[nAttribIdCUR].VertexCount, pAttrib[nAttribIdCUR].FaceStart, pAttrib[nAttribIdCUR].FaceCount)`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L814) **init_declarator** `* pData = new DxFrameAniVBTEX`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L814) **new_expression** `new DxFrameAniVBTEX`
- [L815–817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L815-L817) **call_expression** `pData->AddCloneMesh( pd3dDevice, pFrame, pMesh->m_pVB, pMesh->m_pIB, pAttrib[nAttribIdCUR].VertexStart, pAttrib[nAttribIdCUR].VertexCount, pAttrib[nAttribIdCUR].FaceStart, pAttrib[nAttribIdCUR].FaceCount)`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L819) **call_expression** `m_mapFrameAni.insert( std::make_pair( pMeshs->strTextureFiles[ nAttribIdCUR ].GetString(), pData ) )`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L819) **call_expression** `pMeshs->strTextureFiles[ nAttribIdCUR ].GetString()`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L819) **call_expression** `std::make_pair( pMeshs->strTextureFiles[ nAttribIdCUR ].GetString(), pData )`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L824) **assignment_expression** `pMeshs = pMeshs->pMeshNext`


### DxFrameAni::CreateMesh — [L876–883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L876-L883)

`void DxFrameAni::CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, DxTextureEffMan* pTexEffMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L878) **call_expression** `m_mapFrameAni.begin()`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L878) **init_declarator** `iter = m_mapFrameAni.begin()`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L879) **binary_expression** `iter!=m_mapFrameAni.end()`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L879) **call_expression** `m_mapFrameAni.end()`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L879) **for_statement** `for( ; iter!=m_mapFrameAni.end(); ++iter )`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L879) **update_expression** `++iter`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp#L881) **call_expression** `(*iter).first.c_str()`
