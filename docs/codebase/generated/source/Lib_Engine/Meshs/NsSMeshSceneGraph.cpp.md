# RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp

Source: [RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp)

- Encoding: `cp949`; lines: 674
- Parsed function definitions: 46; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L2) `algorithm` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L4) `StlFunctions.h` — basename-candidate: [RanSource/Lib_Engine/Common/StlFunctions.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StlFunctions.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L5) `NsSMeshSceneGraph.h` — relative-exact: [RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h)

## Types, fields, declarations, enumerators and macros
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L26) **declaration** `IDirect3DDevice9* DxDynamicMesh::g_pd3dDevice = NULL;`
- [L477–482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L477-L482) **struct_specifier** `COUNTVERTEXFACE`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L479) **field_declaration** `DWORD dwCount;`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L480) **field_declaration** `DWORD dwVertex;`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L481) **field_declaration** `DWORD dwFace;`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L485) **type_definition** `typedef std::map<DWORD,COUNTVERTEXFACE> MAP_TEX;`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L486) **type_definition** `typedef MAP_TEX::iterator MAP_TEX_ITER;`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L487) **type_definition** `typedef MAP_TEX::reverse_iterator MAP_TEX_RITER;`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L491) **declaration** `MAP_TEX g_mapIDnCOUNT;`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L492) **declaration** `MMAP_TEX g_mapSortID;`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L494) **declaration** `SMeshDynamicRenderMan g_sMeshDynamicRenderMAN;`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L497) **declaration** `DWORD g_dwVERTEX_SIZE = 5000;`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L498) **declaration** `DWORD g_dwFACE_SIZE = 5000;`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L499) **declaration** `LPDIRECT3DVERTEXBUFFERQ g_pVB = NULL;`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L500) **declaration** `LPDIRECT3DINDEXBUFFERQ g_pIB = NULL;`

## Function list
- [L11–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L11-L17) `AttributeIB::AttributeIB() : m_dwVertexStart(0), m_dwFaceStart(0), m_dwFaceCount(0), m_rIB(NULL)` → [`AttributeIB`](../../../symbols/b2.md#sym-b23db7a68910bd24339d4f067e331aab248d9296)
- [L19–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L19-L21) `AttributeIB::~AttributeIB()` → [`~AttributeIB`](../../../symbols/dc.md#sym-dc1915e95f42ebf206c812a42515787a9e3ffdd1)
- [L28–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L28-L39) `DxDynamicMesh::DxDynamicMesh() : // m_pVertices(NULL), // m_pIndies(NULL), m_rTexture(NULL), m_pVB(NULL), //m_pIB(NULL), m_dwVertexCUR(0), m_dwFaceCUR(0), m_dwVertexMAX(0), m_dwFaceMAX(0)` → [`DxDynamicMesh`](../../../symbols/de.md#sym-dee2810b8eb9cb5dad3f07de084de2a320a2dae7)
- [L41–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L41-L44) `DxDynamicMesh::~DxDynamicMesh()` → [`~DxDynamicMesh`](../../../symbols/ad.md#sym-ad1c139d314c275063fd47270eeef4ea6b202c46)
- [L46–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L46-L52) `void DxDynamicMesh::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L54–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L54-L61) `void DxDynamicMesh::Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L63–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L63-L74) `void DxDynamicMesh::InitVBIB( DWORD dwPointer )` → [`InitVBIB`](../../../symbols/95.md#sym-95abfdcf3905c69ee3c61ad3a30f1944d0d1dcad)
- [L76–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L76-L106) `void DxDynamicMesh::InsertVBIB( VERTEX* pVertices, WORD* pIndices, DWORD dwVertexNUM, DWORD dwFaceNUM )` → [`InsertVBIB`](../../../symbols/9e.md#sym-9eaf9507e6efeb4ee458909201562a72e86cd9cd)
- [L108–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L108-L146) `void DxDynamicMesh::InsertIB( LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable )` → [`InsertIB`](../../../symbols/3c.md#sym-3c240532a771ab05634b081c3406901c3e4b1d71)
- [L148–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L148-L151) `void DxDynamicMesh::SetTexture( DWORD dwPointer )` → [`SetTexture`](../../../symbols/96.md#sym-965f6c9ad8b9de1a8fdfda44d9fc75bc6ecd7be0)
- [L153–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L153-L164) `void DxDynamicMesh::CreateDoubleVB( DWORD dwMinVertexNUM )` → [`CreateDoubleVB`](../../../symbols/6d.md#sym-6d5964da4a969d9cecc1df61366552453087dd49)
- [L166–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L166-L177) `void DxDynamicMesh::CreateDoubleIB( DWORD dwMinFaceNUM )` → [`CreateDoubleIB`](../../../symbols/45.md#sym-45100443f4cc063f0e22f1f43218a1dbe0186d5b)
- [L211–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L211-L233) `void DxDynamicMesh::CheckVBIB( DWORD dwVertexCount, DWORD dwFaceCount )` → [`CheckVBIB`](../../../symbols/dc.md#sym-dce799701172eaed51b2cc62a36713c1e1673e62)
- [L235–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L235-L249) `void DxDynamicMesh::Clone( LPDIRECT3DVERTEXBUFFERQ pVB, LPDIRECT3DINDEXBUFFERQ pIB )` → [`Clone`](../../../symbols/d8.md#sym-d8cdb573350de78596e4852bc9cacfc94e8d17ed)
- [L251–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L251-L278) `BYTE* DxDynamicMesh::GetFreeVB( DWORD dwVertexNUM )` → [`GetFreeVB`](../../../symbols/6a.md#sym-6a861257d65a462b6ee8ed0e9b6b6339d098d240)
- [L280–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L280-L283) `void DxDynamicMesh::UnlockVB()` → [`UnlockVB`](../../../symbols/f2.md#sym-f2cef2e264292e64374485776f0bd23857fb53c7)
- [L285–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L285-L289) `void DxDynamicMesh::GetVertexFaceMAX( DWORD& dwVertexMAX, DWORD& dwFaceMAX )` → [`GetVertexFaceMAX`](../../../symbols/3b.md#sym-3bc96dfd7d35869fe4dc72693fcb4094711d56a8)
- [L291–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L291-L316) `void DxDynamicMesh::Render()` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L321–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L321-L324) `SMeshDynamicRenderMan::SMeshDynamicRenderMan() : m_dwIndexCUR(0)` → [`SMeshDynamicRenderMan`](../../../symbols/03.md#sym-037a900523918c827cc7d4d6145e8d4cb056d540)
- [L326–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L326-L330) `SMeshDynamicRenderMan::~SMeshDynamicRenderMan()` → [`~SMeshDynamicRenderMan`](../../../symbols/6d.md#sym-6d9f5754ea12e2b2c785bd361ae4da3e7e408a8b)
- [L332–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L332-L340) `void SMeshDynamicRenderMan::Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L342–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L342-L345) `void SMeshDynamicRenderMan::Init( DWORD dwPointer, DWORD nCount )` → [`Init`](../../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L347–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L347-L365) `void SMeshDynamicRenderMan::InsertVBIB( DWORD dwPointer, VERTEX* pVertices, WORD* pIndices, DWORD dwVertexNUM, DWORD dwFaceNUM )` → [`InsertVBIB`](../../../symbols/9e.md#sym-9eaf9507e6efeb4ee458909201562a72e86cd9cd)
- [L367–373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L367-L373) `void SMeshDynamicRenderMan::InsertIB( DWORD dwPointer, LPDIRECT3DINDEXBUFFERQ pIB, DWORD dwVertexStart, DWORD dwFaceStart, DWORD dwFaceCount )` → [`InsertIB`](../../../symbols/3c.md#sym-3c240532a771ab05634b081c3406901c3e4b1d71)
- [L375–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L375-L381) `void SMeshDynamicRenderMan::Clone( LPDIRECT3DVERTEXBUFFERQ pVB, LPDIRECT3DINDEXBUFFERQ pIB )` → [`Clone`](../../../symbols/d8.md#sym-d8cdb573350de78596e4852bc9cacfc94e8d17ed)
- [L383–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L383-L402) `BYTE* SMeshDynamicRenderMan::GetFreeVB( DWORD dwPointer, DWORD dwVertexNUM )` → [`GetFreeVB`](../../../symbols/6a.md#sym-6a861257d65a462b6ee8ed0e9b6b6339d098d240)
- [L404–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L404-L428) `BOOL SMeshDynamicRenderMan::IsGetIndex( DWORD dwPointer, DWORD& dwIndex )` → [`IsGetIndex`](../../../symbols/16.md#sym-167738474a4c88e1febff718aa1e0905c0283d7e)
- [L430–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L430-L441) `BYTE* SMeshDynamicRenderMan::GetFreeVBInsertIB( DWORD dwIndex, LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable )` → [`GetFreeVBInsertIB`](../../../symbols/b4.md#sym-b47e050eb0af5c3865b6d7a77859e36008e1ed72)
- [L443–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L443-L446) `void SMeshDynamicRenderMan::UnlockVB()` → [`UnlockVB`](../../../symbols/f2.md#sym-f2cef2e264292e64374485776f0bd23857fb53c7)
- [L448–462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L448-L462) `void SMeshDynamicRenderMan::GetVertexFaceMAX( DWORD& dwVertexMAX, DWORD& dwFaceMAX )` → [`GetVertexFaceMAX`](../../../symbols/3b.md#sym-3bc96dfd7d35869fe4dc72693fcb4094711d56a8)
- [L464–470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L464-L470) `void SMeshDynamicRenderMan::Render()` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L502–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L502-L511) `void OnCreateDevice( IDirect3DDevice9* pd3dDevice )` → [`OnCreateDevice`](../../../symbols/de.md#sym-dec482f4da91eafc5a371bfbff30046b55e47b97)
- [L513–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L513-L517) `void OnDestroyDevice()` → [`OnDestroyDevice`](../../../symbols/e0.md#sym-e05aae8e7089144ce4ad8256756a386d89a8a309)
- [L519–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L519-L531) `void Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L533–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L533-L550) `void InsertRenderTexID( DWORD dwID, DWORD dwVertex, DWORD dwFace )` → [`InsertRenderTexID`](../../../symbols/0f.md#sym-0f2c38da8d6a9daa38f6b8601c938f6d943c3d64)
- [L552–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L552-L562) `void InsertVBIB( DWORD dwPointer, VERTEX* pVertices, WORD* pIndices, const D3DXATTRIBUTERANGE& dwAttrib )` → [`InsertVBIB`](../../../symbols/9e.md#sym-9eaf9507e6efeb4ee458909201562a72e86cd9cd)
- [L564–573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L564-L573) `void InsertIB( DWORD dwPointer, LPDIRECT3DINDEXBUFFERQ pIB, DWORD dwVertexStart, DWORD dwFaceStart, DWORD dwFaceCount )` → [`InsertIB`](../../../symbols/3c.md#sym-3c240532a771ab05634b081c3406901c3e4b1d71)
- [L575–578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L575-L578) `BYTE* GetFreeVB( DWORD dwPointer, const D3DXATTRIBUTERANGE& dwAttrib )` → [`GetFreeVB`](../../../symbols/6a.md#sym-6a861257d65a462b6ee8ed0e9b6b6339d098d240)
- [L580–583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L580-L583) `BYTE* GetFreeVBInsertIB( DWORD dwIndex, LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable )` → [`GetFreeVBInsertIB`](../../../symbols/b4.md#sym-b47e050eb0af5c3865b6d7a77859e36008e1ed72)
- [L585–588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L585-L588) `void UnlockVB()` → [`UnlockVB`](../../../symbols/f2.md#sym-f2cef2e264292e64374485776f0bd23857fb53c7)
- [L590–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L590-L593) `BOOL IsGetIndex( DWORD dwPointer, DWORD& dwIndex )` → [`IsGetIndex`](../../../symbols/16.md#sym-167738474a4c88e1febff718aa1e0905c0283d7e)
- [L595–609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L595-L609) `void SortTextureID()` → [`SortTextureID`](../../../symbols/32.md#sym-32f4612d06dbadd9a509aea74186ba40e117d894)
- [L611–624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L611-L624) `void RenderSortTEST()` → [`RenderSortTEST`](../../../symbols/40.md#sym-4069b2c0a165c894991987c110dc5cf192c22985)
- [L627–649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L627-L649) `void CheckVBIB( IDirect3DDevice9* pd3dDevice )` → [`CheckVBIB`](../../../symbols/dc.md#sym-dce799701172eaed51b2cc62a36713c1e1673e62)
- [L651–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L651-L661) `void Render( IDirect3DDevice9* pd3dDevice )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L663–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L663-L673) `void ReleaseTexture( DWORD dwPointer )` → [`ReleaseTexture`](../../../symbols/34.md#sym-34173ccf84896183112c54bf64008a06705d7115)

### AttributeIB::AttributeIB — [L11–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L11-L17)

`AttributeIB::AttributeIB() : m_dwVertexStart(0), m_dwFaceStart(0), m_dwFaceCount(0), m_rIB(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### AttributeIB::~AttributeIB — [L19–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L19-L21)

`AttributeIB::~AttributeIB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxDynamicMesh::DxDynamicMesh — [L28–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L28-L39)

`DxDynamicMesh::DxDynamicMesh() : // m_pVertices(NULL), // m_pIndies(NULL), m_rTexture(NULL), m_pVB(NULL), //m_pIB(NULL), m_dwVertexCUR(0), m_dwFaceCUR(0), m_dwVertexMAX(0), m_dwFaceMAX(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxDynamicMesh::~DxDynamicMesh — [L41–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L41-L44)

`DxDynamicMesh::~DxDynamicMesh()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L43) **call_expression** `CleanUp()`

### DxDynamicMesh::CleanUp — [L46–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L46-L52)

`void DxDynamicMesh::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L48) **call_expression** `SAFE_RELEASE( m_pVB )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L50) **call_expression** `m_vecAttributeIB.begin()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L50) **call_expression** `m_vecAttributeIB.end()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L50) **call_expression** `std::for_each( m_vecAttributeIB.begin(), m_vecAttributeIB.end(), std_afunc::DeleteObject() )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L50) **call_expression** `std_afunc::DeleteObject()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L51) **call_expression** `m_vecAttributeIB.clear()`

### DxDynamicMesh::Reset — [L54–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L54-L61)

`void DxDynamicMesh::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L56) **assignment_expression** `m_dwVertexCUR = 0`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L57) **assignment_expression** `m_dwFaceCUR = 0`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L59) **call_expression** `m_vecAttributeIB.begin()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L59) **call_expression** `m_vecAttributeIB.end()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L59) **call_expression** `std::for_each( m_vecAttributeIB.begin(), m_vecAttributeIB.end(), std_afunc::DeleteObject() )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L59) **call_expression** `std_afunc::DeleteObject()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L60) **call_expression** `m_vecAttributeIB.clear()`

### DxDynamicMesh::InitVBIB — [L63–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L63-L74)

`void DxDynamicMesh::InitVBIB( DWORD dwPointer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L65) **assignment_expression** `m_dwVertexCUR = 0`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L66) **assignment_expression** `m_dwFaceCUR = 0`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L67) **assignment_expression** `m_dwVertexMAX = 3000`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L68) **assignment_expression** `m_dwFaceMAX = 1000`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L70) **assignment_expression** `m_rTexture = (LPDIRECT3DTEXTURE9) dwPointer`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L70) **cast_expression** `(LPDIRECT3DTEXTURE9) dwPointer`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L72) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L72) **binary_expression** `sizeof(VERTEX)*m_dwVertexMAX`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L72) **call_expression** `g_pd3dDevice->CreateVertexBuffer( sizeof(VERTEX)*m_dwVertexMAX, D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, VERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pVB, NULL )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L72) **sizeof_expression** `sizeof(VERTEX)`

### DxDynamicMesh::InsertVBIB — [L76–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L76-L106)

`void DxDynamicMesh::InsertVBIB( VERTEX* pVertices, WORD* pIndices, DWORD dwVertexNUM, DWORD dwFaceNUM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxDynamicMesh::InsertIB — [L108–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L108-L146)

`void DxDynamicMesh::InsertIB( LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L137) **init_declarator** `* pNew = new AttributeIB`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L137) **new_expression** `new AttributeIB`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L138) **assignment_expression** `pNew->m_dwBaseVertexIndex = m_dwVertexCUR - sAttribTable.VertexStart`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L138) **binary_expression** `m_dwVertexCUR - sAttribTable.VertexStart`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L139) **assignment_expression** `pNew->m_dwVertexStart = sAttribTable.VertexStart`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L140) **assignment_expression** `pNew->m_dwVertexCount = sAttribTable.VertexCount`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L141) **assignment_expression** `pNew->m_dwFaceStart = sAttribTable.FaceStart`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L142) **assignment_expression** `pNew->m_dwFaceCount = sAttribTable.FaceCount`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L143) **assignment_expression** `pNew->m_rIB = pIB`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L145) **call_expression** `m_vecAttributeIB.push_back( pNew )`

### DxDynamicMesh::SetTexture — [L148–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L148-L151)

`void DxDynamicMesh::SetTexture( DWORD dwPointer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L150) **assignment_expression** `m_rTexture = (LPDIRECT3DTEXTURE9) dwPointer`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L150) **cast_expression** `(LPDIRECT3DTEXTURE9) dwPointer`

### DxDynamicMesh::CreateDoubleVB — [L153–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L153-L164)

`void DxDynamicMesh::CreateDoubleVB( DWORD dwMinVertexNUM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L155) **binary_expression** `m_dwVertexMAX*2`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L155) **init_declarator** `dwLimitVertexNUM = m_dwVertexMAX*2`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L156) **binary_expression** `dwLimitVertexNUM<dwMinVertexNUM`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L156) **if_statement** `if( dwLimitVertexNUM<dwMinVertexNUM ) // 요구 점 갯수를 맞추기 못하면`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L158) **assignment_expression** `dwLimitVertexNUM = dwMinVertexNUM`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L160) **assignment_expression** `m_dwVertexMAX = dwLimitVertexNUM`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L162) **call_expression** `SAFE_RELEASE( m_pVB )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L163) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L163) **binary_expression** `sizeof(VERTEX)*m_dwVertexMAX`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L163) **call_expression** `g_pd3dDevice->CreateVertexBuffer( sizeof(VERTEX)*m_dwVertexMAX, D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, VERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pVB, NULL )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L163) **sizeof_expression** `sizeof(VERTEX)`

### DxDynamicMesh::CreateDoubleIB — [L166–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L166-L177)

`void DxDynamicMesh::CreateDoubleIB( DWORD dwMinFaceNUM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxDynamicMesh::CheckVBIB — [L211–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L211-L233)

`void DxDynamicMesh::CheckVBIB( DWORD dwVertexCount, DWORD dwFaceCount )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L214) **binary_expression** `m_dwVertexCUR+dwVertexCount`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L214) **init_declarator** `dwNeedVertexNUM = m_dwVertexCUR+dwVertexCount`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L215) **binary_expression** `dwNeedVertexNUM > m_dwVertexMAX`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L215) **if_statement** `if( dwNeedVertexNUM > m_dwVertexMAX )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L218) **call_expression** `Render()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L221) **call_expression** `CreateDoubleVB( dwNeedVertexNUM )`

### DxDynamicMesh::Clone — [L235–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L235-L249)

`void DxDynamicMesh::Clone( LPDIRECT3DVERTEXBUFFERQ pVB, LPDIRECT3DINDEXBUFFERQ pIB )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxDynamicMesh::GetFreeVB — [L251–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L251-L278)

`BYTE* DxDynamicMesh::GetFreeVB( DWORD dwVertexNUM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265–271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L265-L271) **call_expression** `m_pVB->Lock ( sizeof(VERTEX)*m_dwVertexCUR, sizeof(VERTEX)*dwVertexNUM, (VOID**)&pReturn, D3DLOCK_DISCARD )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L267) **binary_expression** `sizeof(VERTEX)*m_dwVertexCUR`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L267) **sizeof_expression** `sizeof(VERTEX)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L268) **binary_expression** `sizeof(VERTEX)*dwVertexNUM`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L268) **sizeof_expression** `sizeof(VERTEX)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L269) **cast_expression** `(VOID**)&pReturn`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L273) **assignment_expression** `m_dwVertexCUR += dwVertexNUM`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L277) **return_statement** `return pReturn;`

### DxDynamicMesh::UnlockVB — [L280–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L280-L283)

`void DxDynamicMesh::UnlockVB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L282) **call_expression** `m_pVB->Unlock()`

### DxDynamicMesh::GetVertexFaceMAX — [L285–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L285-L289)

`void DxDynamicMesh::GetVertexFaceMAX( DWORD& dwVertexMAX, DWORD& dwFaceMAX )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L287) **assignment_expression** `dwVertexMAX = m_dwVertexCUR`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L288) **assignment_expression** `dwFaceMAX = m_dwFaceCUR`

### DxDynamicMesh::Render — [L291–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L291-L316)

`void DxDynamicMesh::Render()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L293) **call_expression** `g_pd3dDevice->SetTexture( 0, m_rTexture )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L295) **call_expression** `g_pd3dDevice->SetFVF( VERTEX::FVF )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L296) **call_expression** `g_pd3dDevice->SetStreamSource( 0, m_pVB, NULL, sizeof(VERTEX) )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L296) **sizeof_expression** `sizeof(VERTEX)`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L298) **binary_expression** `i<m_vecAttributeIB.size()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L298) **call_expression** `m_vecAttributeIB.size()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L298) **for_statement** `for( DWORD i=0; i<m_vecAttributeIB.size(); ++i )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L298) **init_declarator** `i=0`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L298) **update_expression** `++i`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L300) **init_declarator** `* sAttribIB = m_vecAttributeIB[i]`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L302) **call_expression** `g_pd3dDevice->SetIndices( sAttribIB->m_rIB )`
- [L304–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L304-L312) **call_expression** `g_pd3dDevice->DrawIndexedPrimitive ( D3DPT_TRIANGLELIST, sAttribIB->m_dwBaseVertexIndex, sAttribIB->m_dwVertexStart, sAttribIB->m_dwVertexCount, sAttribIB->m_dwFaceStart*3, sAttribIB->m_dwFaceCount )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L310) **binary_expression** `sAttribIB->m_dwFaceStart*3`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L315) **call_expression** `Reset()`

### SMeshDynamicRenderMan::SMeshDynamicRenderMan — [L321–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L321-L324)

`SMeshDynamicRenderMan::SMeshDynamicRenderMan() : m_dwIndexCUR(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SMeshDynamicRenderMan::~SMeshDynamicRenderMan — [L326–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L326-L330)

`SMeshDynamicRenderMan::~SMeshDynamicRenderMan()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L328) **call_expression** `m_vecDynamicRENDER.begin()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L328) **call_expression** `m_vecDynamicRENDER.end()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L328) **call_expression** `std::for_each( m_vecDynamicRENDER.begin(), m_vecDynamicRENDER.end(), std_afunc::DeleteObject() )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L328) **call_expression** `std_afunc::DeleteObject()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L329) **call_expression** `m_vecDynamicRENDER.clear()`

### SMeshDynamicRenderMan::Reset — [L332–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L332-L340)

`void SMeshDynamicRenderMan::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L334) **call_expression** `m_mapIndex.clear()`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L336) **binary_expression** `i<m_vecDynamicRENDER.size()`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L336) **call_expression** `m_vecDynamicRENDER.size()`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L336) **for_statement** `for( DWORD i=0; i<m_vecDynamicRENDER.size(); ++i )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L336) **init_declarator** `i=0`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L336) **update_expression** `++i`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L338) **call_expression** `m_vecDynamicRENDER[i]->Reset()`

### SMeshDynamicRenderMan::Init — [L342–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L342-L345)

`void SMeshDynamicRenderMan::Init( DWORD dwPointer, DWORD nCount )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L344) **call_expression** `m_mapIndex.insert( std::make_pair( dwPointer, nCount ) )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L344) **call_expression** `std::make_pair( dwPointer, nCount )`

### SMeshDynamicRenderMan::InsertVBIB — [L347–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L347-L365)

`void SMeshDynamicRenderMan::InsertVBIB( DWORD dwPointer, VERTEX* pVertices, WORD* pIndices, DWORD dwVertexNUM, DWORD dwFaceNUM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L349) **call_expression** `m_mapIndex.find( dwPointer )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L349) **init_declarator** `iter = m_mapIndex.find( dwPointer )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L350) **binary_expression** `iter==m_mapIndex.end()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L350) **call_expression** `m_mapIndex.end()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L350) **if_statement** `if( iter==m_mapIndex.end() )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L350) **return_statement** `return;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L353) **init_declarator** `dwIndexCUR = (*iter).second`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L354) **binary_expression** `dwIndexCUR > m_vecDynamicRENDER.size()`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L354) **call_expression** `m_vecDynamicRENDER.size()`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L354) **if_statement** `if( dwIndexCUR > m_vecDynamicRENDER.size() )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L356) **binary_expression** `dwIndexCUR-m_vecDynamicRENDER.size()`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L356) **binary_expression** `i<dwIndexCUR-m_vecDynamicRENDER.size()`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L356) **call_expression** `m_vecDynamicRENDER.size()`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L356) **for_statement** `for( DWORD i=0; i<dwIndexCUR-m_vecDynamicRENDER.size(); ++i )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L356) **init_declarator** `i=0`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L356) **update_expression** `++i`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L358) **init_declarator** `* pNew = new DxDynamicMesh`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L358) **new_expression** `new DxDynamicMesh`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L359) **call_expression** `m_vecDynamicRENDER.push_back( pNew )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L364) **call_expression** `m_vecDynamicRENDER[ dwIndexCUR ]->InsertVBIB( pVertices, pIndices, dwVertexNUM, dwFaceNUM )`

### SMeshDynamicRenderMan::InsertIB — [L367–373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L367-L373)

`void SMeshDynamicRenderMan::InsertIB( DWORD dwPointer, LPDIRECT3DINDEXBUFFERQ pIB, DWORD dwVertexStart, DWORD dwFaceStart, DWORD dwFaceCount )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SMeshDynamicRenderMan::Clone — [L375–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L375-L381)

`void SMeshDynamicRenderMan::Clone( LPDIRECT3DVERTEXBUFFERQ pVB, LPDIRECT3DINDEXBUFFERQ pIB )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L377) **binary_expression** `i<m_vecDynamicRENDER.size()`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L377) **call_expression** `m_vecDynamicRENDER.size()`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L377) **for_statement** `for( DWORD i=0; i<m_vecDynamicRENDER.size(); ++i )`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L377) **init_declarator** `i=0`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L377) **update_expression** `++i`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L379) **call_expression** `m_vecDynamicRENDER[i]->Clone( pVB, pIB )`

### SMeshDynamicRenderMan::GetFreeVB — [L383–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L383-L402)

`BYTE* SMeshDynamicRenderMan::GetFreeVB( DWORD dwPointer, DWORD dwVertexNUM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L385) **call_expression** `m_mapIndex.find( dwPointer )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L385) **init_declarator** `iter = m_mapIndex.find( dwPointer )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L386) **binary_expression** `iter==m_mapIndex.end()`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L386) **call_expression** `m_mapIndex.end()`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L386) **if_statement** `if( iter==m_mapIndex.end() )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L386) **return_statement** `return NULL;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L389) **init_declarator** `dwIndexCUR = (*iter).second`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L390) **binary_expression** `(dwIndexCUR+1) > m_vecDynamicRENDER.size()`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L390) **binary_expression** `dwIndexCUR+1`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L390) **call_expression** `m_vecDynamicRENDER.size()`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L390) **if_statement** `if( (dwIndexCUR+1) > m_vecDynamicRENDER.size() )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L392) **binary_expression** `(dwIndexCUR+1)-m_vecDynamicRENDER.size()`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L392) **binary_expression** `dwIndexCUR+1`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L392) **call_expression** `m_vecDynamicRENDER.size()`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L392) **init_declarator** `dwEnd = (dwIndexCUR+1)-m_vecDynamicRENDER.size()`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L393) **binary_expression** `i<dwEnd`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L393) **for_statement** `for( DWORD i=0; i<dwEnd; ++i )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L393) **init_declarator** `i=0`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L393) **update_expression** `++i`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L395) **init_declarator** `* pNew = new DxDynamicMesh`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L395) **new_expression** `new DxDynamicMesh`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L396) **call_expression** `pNew->InitVBIB( dwPointer )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L397) **call_expression** `m_vecDynamicRENDER.push_back( pNew )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L401) **call_expression** `m_vecDynamicRENDER[ dwIndexCUR ]->GetFreeVB( dwVertexNUM )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L401) **return_statement** `return m_vecDynamicRENDER[ dwIndexCUR ]->GetFreeVB( dwVertexNUM );`

### SMeshDynamicRenderMan::IsGetIndex — [L404–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L404-L428)

`BOOL SMeshDynamicRenderMan::IsGetIndex( DWORD dwPointer, DWORD& dwIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L406) **call_expression** `m_mapIndex.find( dwPointer )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L406) **init_declarator** `iter = m_mapIndex.find( dwPointer )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L407) **binary_expression** `iter==m_mapIndex.end()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L407) **call_expression** `m_mapIndex.end()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L407) **if_statement** `if( iter==m_mapIndex.end() )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L407) **return_statement** `return FALSE;`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L409) **assignment_expression** `dwIndex = (*iter).second`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L412) **assignment_expression** `m_dwIndexCUR = dwIndex`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L413) **binary_expression** `(m_dwIndexCUR+1) > m_vecDynamicRENDER.size()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L413) **binary_expression** `m_dwIndexCUR+1`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L413) **call_expression** `m_vecDynamicRENDER.size()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L413) **if_statement** `if( (m_dwIndexCUR+1) > m_vecDynamicRENDER.size() )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L415) **binary_expression** `(m_dwIndexCUR+1)-m_vecDynamicRENDER.size()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L415) **binary_expression** `m_dwIndexCUR+1`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L415) **call_expression** `m_vecDynamicRENDER.size()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L415) **init_declarator** `dwEnd = (m_dwIndexCUR+1)-m_vecDynamicRENDER.size()`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L416) **binary_expression** `i<dwEnd`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L416) **for_statement** `for( DWORD i=0; i<dwEnd; ++i )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L416) **init_declarator** `i=0`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L416) **update_expression** `++i`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L418) **init_declarator** `* pNew = new DxDynamicMesh`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L418) **new_expression** `new DxDynamicMesh`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L419) **call_expression** `pNew->InitVBIB( dwPointer )`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L420) **call_expression** `m_vecDynamicRENDER.push_back( pNew )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L425) **call_expression** `m_vecDynamicRENDER[ m_dwIndexCUR ]->SetTexture( dwPointer )`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L427) **return_statement** `return TRUE;`

### SMeshDynamicRenderMan::GetFreeVBInsertIB — [L430–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L430-L441)

`BYTE* SMeshDynamicRenderMan::GetFreeVBInsertIB( DWORD dwIndex, LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L432) **assignment_expression** `m_dwIndexCUR = dwIndex`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L435) **call_expression** `m_vecDynamicRENDER[ m_dwIndexCUR ]->CheckVBIB( sAttribTable.VertexCount, sAttribTable.FaceCount )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L438) **call_expression** `m_vecDynamicRENDER[ m_dwIndexCUR ]->InsertIB( pIB, sAttribTable )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L440) **call_expression** `m_vecDynamicRENDER[ m_dwIndexCUR ]->GetFreeVB( sAttribTable.VertexCount )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L440) **return_statement** `return m_vecDynamicRENDER[ m_dwIndexCUR ]->GetFreeVB( sAttribTable.VertexCount );`

### SMeshDynamicRenderMan::UnlockVB — [L443–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L443-L446)

`void SMeshDynamicRenderMan::UnlockVB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L445) **call_expression** `m_vecDynamicRENDER[ m_dwIndexCUR ]->UnlockVB()`

### SMeshDynamicRenderMan::GetVertexFaceMAX — [L448–462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L448-L462)

`void SMeshDynamicRenderMan::GetVertexFaceMAX( DWORD& dwVertexMAX, DWORD& dwFaceMAX )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L450) **assignment_expression** `dwVertexMAX = 0`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L451) **assignment_expression** `dwFaceMAX = 0`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L453) **init_declarator** `dwCurVertex(0)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L454) **init_declarator** `dwCurFace(0)`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L455) **binary_expression** `i<m_vecDynamicRENDER.size()`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L455) **call_expression** `m_vecDynamicRENDER.size()`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L455) **for_statement** `for( DWORD i=0; i<m_vecDynamicRENDER.size(); ++i )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L455) **init_declarator** `i=0`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L455) **update_expression** `++i`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L457) **call_expression** `m_vecDynamicRENDER[i]->GetVertexFaceMAX( dwCurVertex, dwCurFace )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L459) **assignment_expression** `dwVertexMAX = dwCurVertex`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L459) **binary_expression** `dwVertexMAX < dwCurVertex`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L459) **if_statement** `if( dwVertexMAX < dwCurVertex )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L460) **assignment_expression** `dwFaceMAX = dwCurFace`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L460) **binary_expression** `dwFaceMAX < dwCurFace`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L460) **if_statement** `if( dwFaceMAX < dwCurFace )`

### SMeshDynamicRenderMan::Render — [L464–470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L464-L470)

`void SMeshDynamicRenderMan::Render()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L466) **binary_expression** `i<m_vecDynamicRENDER.size()`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L466) **call_expression** `m_vecDynamicRENDER.size()`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L466) **for_statement** `for( DWORD i=0; i<m_vecDynamicRENDER.size(); ++i )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L466) **init_declarator** `i=0`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L466) **update_expression** `++i`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L468) **call_expression** `m_vecDynamicRENDER[i]->Render()`

### OnCreateDevice — [L502–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L502-L511)

`void OnCreateDevice( IDirect3DDevice9* pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L504) **assignment_expression** `DxDynamicMesh::g_pd3dDevice = pd3dDevice`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L506) **call_expression** `SAFE_RELEASE( g_pVB )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L507) **call_expression** `SAFE_RELEASE( g_pIB )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L509) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L509) **binary_expression** `sizeof(VERTEX)*g_dwVERTEX_SIZE`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L509) **call_expression** `pd3dDevice->CreateVertexBuffer( sizeof(VERTEX)*g_dwVERTEX_SIZE, D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, VERTEX::FVF, D3DPOOL_SYSTEMMEM, &g_pVB, NULL )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L509) **sizeof_expression** `sizeof(VERTEX)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L510) **binary_expression** `3*g_dwFACE_SIZE`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L510) **binary_expression** `3*g_dwFACE_SIZE*sizeof(WORD)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L510) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L510) **call_expression** `pd3dDevice->CreateIndexBuffer( 3*g_dwFACE_SIZE*sizeof(WORD), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, D3DFMT_INDEX16, D3DPOOL_SYSTEMMEM, &g_pIB, NULL )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L510) **sizeof_expression** `sizeof(WORD)`

### OnDestroyDevice — [L513–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L513-L517)

`void OnDestroyDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L515) **call_expression** `SAFE_RELEASE( g_pVB )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L516) **call_expression** `SAFE_RELEASE( g_pIB )`

### Reset — [L519–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L519-L531)

`void Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L521) **call_expression** `g_mapIDnCOUNT.clear()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L523) **call_expression** `g_sMeshDynamicRenderMAN.Reset()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L525) **init_declarator** `nCount(0)`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L526) **call_expression** `g_mapSortID.rbegin()`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L526) **init_declarator** `riter = g_mapSortID.rbegin()`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L527) **binary_expression** `riter!=g_mapSortID.rend()`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L527) **call_expression** `g_mapSortID.rend()`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L527) **for_statement** `for( ; riter!=g_mapSortID.rend(); ++riter, ++nCount )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L527) **update_expression** `++nCount`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L527) **update_expression** `++riter`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L529) **call_expression** `g_sMeshDynamicRenderMAN.Init( (*riter).second.dwID, nCount )`

### InsertRenderTexID — [L533–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L533-L550)

`void InsertRenderTexID( DWORD dwID, DWORD dwVertex, DWORD dwFace )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L535) **call_expression** `g_mapIDnCOUNT.find( dwID )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L535) **init_declarator** `iter = g_mapIDnCOUNT.find( dwID )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L536) **binary_expression** `iter!= g_mapIDnCOUNT.end()`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L536) **call_expression** `g_mapIDnCOUNT.end()`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L536) **if_statement** `if( iter!= g_mapIDnCOUNT.end() ) // 같은 값이 있다면.. !!`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L538) **assignment_expression** `(*iter).second.dwCount += 1`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L539) **assignment_expression** `(*iter).second.dwVertex += dwVertex`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L540) **assignment_expression** `(*iter).second.dwFace += dwFace`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L545) **assignment_expression** `sData.dwCount = 1`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L546) **assignment_expression** `sData.dwVertex = dwVertex`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L547) **assignment_expression** `sData.dwFace = dwFace`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L548) **call_expression** `g_mapIDnCOUNT.insert( std::make_pair( dwID, sData ) )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L548) **call_expression** `std::make_pair( dwID, sData )`

### InsertVBIB — [L552–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L552-L562)

`void InsertVBIB( DWORD dwPointer, VERTEX* pVertices, WORD* pIndices, const D3DXATTRIBUTERANGE& dwAttrib )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L554–561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L554-L561) **call_expression** `g_sMeshDynamicRenderMAN.InsertVBIB ( dwPointer, pVertices, pIndices, dwAttrib.VertexCount, dwAttrib.FaceCount )`

### InsertIB — [L564–573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L564-L573)

`void InsertIB( DWORD dwPointer, LPDIRECT3DINDEXBUFFERQ pIB, DWORD dwVertexStart, DWORD dwFaceStart, DWORD dwFaceCount )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetFreeVB — [L575–578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L575-L578)

`BYTE* GetFreeVB( DWORD dwPointer, const D3DXATTRIBUTERANGE& dwAttrib )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L577) **call_expression** `g_sMeshDynamicRenderMAN.GetFreeVB( dwPointer, dwAttrib.VertexCount )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L577) **return_statement** `return g_sMeshDynamicRenderMAN.GetFreeVB( dwPointer, dwAttrib.VertexCount );`

### GetFreeVBInsertIB — [L580–583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L580-L583)

`BYTE* GetFreeVBInsertIB( DWORD dwIndex, LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L582) **call_expression** `g_sMeshDynamicRenderMAN.GetFreeVBInsertIB( dwIndex, pIB, sAttribTable )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L582) **return_statement** `return g_sMeshDynamicRenderMAN.GetFreeVBInsertIB( dwIndex, pIB, sAttribTable );`

### UnlockVB — [L585–588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L585-L588)

`void UnlockVB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L587) **call_expression** `g_sMeshDynamicRenderMAN.UnlockVB()`

### IsGetIndex — [L590–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L590-L593)

`BOOL IsGetIndex( DWORD dwPointer, DWORD& dwIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L592) **call_expression** `g_sMeshDynamicRenderMAN.IsGetIndex( dwPointer, dwIndex )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L592) **return_statement** `return g_sMeshDynamicRenderMAN.IsGetIndex( dwPointer, dwIndex );`

### SortTextureID — [L595–609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L595-L609)

`void SortTextureID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L597) **call_expression** `g_mapSortID.clear()`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L598) **call_expression** `g_mapIDnCOUNT.begin()`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L598) **init_declarator** `iter = g_mapIDnCOUNT.begin()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L599) **binary_expression** `iter!=g_mapIDnCOUNT.end()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L599) **call_expression** `g_mapIDnCOUNT.end()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L599) **for_statement** `for( ; iter!=g_mapIDnCOUNT.end(); ++iter )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L599) **update_expression** `++iter`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L601) **binary_expression** `(*iter).second.dwCount > 1`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L601) **if_statement** `if( (*iter).second.dwCount > 1 ) // 갯수가 1개 이상인 애들만 작업한다.`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L604) **assignment_expression** `sData.dwID = (*iter).first`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L605) **assignment_expression** `sData.dwFace = (*iter).second.dwFace`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L606) **call_expression** `g_mapSortID.insert( std::make_pair( (*iter).second.dwVertex, sData ) )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L606) **call_expression** `std::make_pair( (*iter).second.dwVertex, sData )`

### RenderSortTEST — [L611–624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L611-L624)

`void RenderSortTEST()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L613) **init_declarator** `nCount(14)`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L614) **call_expression** `g_mapSortID.rbegin()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L614) **init_declarator** `riter = g_mapSortID.rbegin()`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L615) **binary_expression** `riter!=g_mapSortID.rend()`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L615) **call_expression** `g_mapSortID.rend()`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L615) **for_statement** `for( ; riter!=g_mapSortID.rend(); ++riter, ++nCount )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L615) **update_expression** `++nCount`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L615) **update_expression** `++riter`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L617) **call_expression** `CDebugSet::ToView( nCount, "<string>", (*riter).first, (*riter).second.dwFace )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L619) **binary_expression** `nCount==21`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L619) **goto_statement** `goto _RETURN;`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L619) **if_statement** `if( nCount==21 )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L623) **call_expression** `CDebugSet::ToView( 22, "<string>", g_mapSortID.size() )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L623) **call_expression** `g_mapSortID.size()`

### CheckVBIB — [L627–649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L627-L649)

`void CheckVBIB( IDirect3DDevice9* pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L629) **init_declarator** `dwNeedVertexNUM(0)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L630) **init_declarator** `dwNeedFaceNUM(0)`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L632) **init_declarator** `dwVertexMAX(0)`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L633) **init_declarator** `dwFaceMAX(0)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L634) **call_expression** `g_sMeshDynamicRenderMAN.GetVertexFaceMAX( dwVertexMAX, dwFaceMAX )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L636) **binary_expression** `g_dwVERTEX_SIZE < dwVertexMAX`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L636) **if_statement** `if( g_dwVERTEX_SIZE < dwVertexMAX )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L638) **assignment_expression** `g_dwVERTEX_SIZE = dwVertexMAX`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L639) **call_expression** `SAFE_RELEASE( g_pVB )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L640) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L640) **binary_expression** `sizeof(VERTEX)*g_dwVERTEX_SIZE`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L640) **call_expression** `pd3dDevice->CreateVertexBuffer( sizeof(VERTEX)*g_dwVERTEX_SIZE, D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, VERTEX::FVF, D3DPOOL_SYSTEMMEM, &g_pVB, NULL )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L640) **sizeof_expression** `sizeof(VERTEX)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L643) **binary_expression** `g_dwFACE_SIZE < dwFaceMAX`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L643) **if_statement** `if( g_dwFACE_SIZE < dwFaceMAX )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L645) **assignment_expression** `g_dwFACE_SIZE = dwFaceMAX`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L646) **call_expression** `SAFE_RELEASE( g_pIB )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L647) **binary_expression** `3*g_dwFACE_SIZE`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L647) **binary_expression** `3*g_dwFACE_SIZE*sizeof(WORD)`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L647) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L647) **call_expression** `pd3dDevice->CreateIndexBuffer( 3*g_dwFACE_SIZE*sizeof(WORD), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, D3DFMT_INDEX16, D3DPOOL_SYSTEMMEM, &g_pIB, NULL )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L647) **sizeof_expression** `sizeof(WORD)`

### Render — [L651–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L651-L661)

`void Render( IDirect3DDevice9* pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L656) **call_expression** `g_sMeshDynamicRenderMAN.Render()`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L659) **call_expression** `SortTextureID()`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L660) **call_expression** `RenderSortTEST()`

### ReleaseTexture — [L663–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L663-L673)

`void ReleaseTexture( DWORD dwPointer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L665) **if_statement** `if( !dwPointer )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L665) **return_statement** `return;`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L665) **unary_expression** `!dwPointer`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L667) **call_expression** `g_mapIDnCOUNT.find( dwPointer )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L667) **init_declarator** `iter = g_mapIDnCOUNT.find( dwPointer )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L668) **binary_expression** `iter!= g_mapIDnCOUNT.end()`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L668) **call_expression** `g_mapIDnCOUNT.end()`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L668) **if_statement** `if( iter!= g_mapIDnCOUNT.end() ) // 같은 값이 있다면.. !!`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L670) **call_expression** `g_mapIDnCOUNT.erase( iter )`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L671) **return_statement** `return;`

## Global, member initializer and inline expression evidence
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L26) **init_declarator** `* DxDynamicMesh::g_pd3dDevice = NULL`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L497) **init_declarator** `g_dwVERTEX_SIZE = 5000`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L498) **init_declarator** `g_dwFACE_SIZE = 5000`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L499) **init_declarator** `g_pVB = NULL`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L500) **init_declarator** `g_pIB = NULL`

## Call-name cross-reference candidates
- [`CheckVBIB`](../../../symbols/dc.md#sym-dce799701172eaed51b2cc62a36713c1e1673e62): [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L435)
- [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L43)
- [`Clone`](../../../symbols/d8.md#sym-d8cdb573350de78596e4852bc9cacfc94e8d17ed): [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L379)
- [`CreateDoubleVB`](../../../symbols/6d.md#sym-6d5964da4a969d9cecc1df61366552453087dd49): [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L221)
- [`CreateIndexBuffer`](../../../symbols/f1.md#sym-f10ec244bf9fc514d0f06ee6e0de2c0a7a61e4e3): [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L510), [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L647)
- [`CreateVertexBuffer`](../../../symbols/d3.md#sym-d3441ab8cfd63095889fe30cde36e690222b393a): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L72), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L163), [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L509), [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L640)
- [`DeleteObject`](../../../symbols/a9.md#sym-a91593f68233e0621ab90da126db0c60e234af92): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L50), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L59), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L328)
- [`DrawIndexedPrimitive`](../../../symbols/f9.md#sym-f9a4acd3042f217652a7117a89f538668fc65fb3): [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L304)
- [`GetFreeVB`](../../../symbols/6a.md#sym-6a861257d65a462b6ee8ed0e9b6b6339d098d240): [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L401), [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L440), [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L577)
- [`GetFreeVBInsertIB`](../../../symbols/b4.md#sym-b47e050eb0af5c3865b6d7a77859e36008e1ed72): [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L582)
- [`GetVertexFaceMAX`](../../../symbols/3b.md#sym-3bc96dfd7d35869fe4dc72693fcb4094711d56a8): [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L457), [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L634)
- [`Init`](../../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456): [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L529)
- [`InitVBIB`](../../../symbols/95.md#sym-95abfdcf3905c69ee3c61ad3a30f1944d0d1dcad): [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L396), [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L419)
- [`InsertIB`](../../../symbols/3c.md#sym-3c240532a771ab05634b081c3406901c3e4b1d71): [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L438)
- [`InsertVBIB`](../../../symbols/9e.md#sym-9eaf9507e6efeb4ee458909201562a72e86cd9cd): [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L364), [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L554)
- [`IsGetIndex`](../../../symbols/16.md#sym-167738474a4c88e1febff718aa1e0905c0283d7e): [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L592)
- [`Lock`](../../../symbols/89.md#sym-891ebccd5baa32daed16fb5a0825ca7a4464931f): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L265)
- [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L218), [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L468), [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L656)
- [`RenderSortTEST`](../../../symbols/40.md#sym-4069b2c0a165c894991987c110dc5cf192c22985): [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L660)
- [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L315), [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L338), [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L523)
- [`SAFE_RELEASE`](../../../symbols/ff.md#sym-ff783a204496f5618ae07e8275080ee07c779df2): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L48), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L162), [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L506), [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L507), [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L515), [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L516), [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L639), [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L646)
- [`SetFVF`](../../../symbols/f3.md#sym-f3c1be28672d35b31c7e6db4869eaff18e8014fd): [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L295)
- [`SetIndices`](../../../symbols/e2.md#sym-e24984fc54a5891a46789ada1527561e5eb3f1f9): [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L302)
- [`SetStreamSource`](../../../symbols/fc.md#sym-fc5c99443be5a94992c5f13bc302d6c67ee512e6): [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L296)
- [`SetTexture`](../../../symbols/96.md#sym-965f6c9ad8b9de1a8fdfda44d9fc75bc6ecd7be0): [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L293), [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L425)
- [`SortTextureID`](../../../symbols/32.md#sym-32f4612d06dbadd9a509aea74186ba40e117d894): [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L659)
- [`ToView`](../../../symbols/1b.md#sym-1b4a0a91bb71bc7079ba545a11d0ca97d8de9202): [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L617), [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L623)
- [`Unlock`](../../../symbols/15.md#sym-1526a17ee7570e6235eb76a6fef8ce4b6d9a3486): [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L282)
- [`UnlockVB`](../../../symbols/f2.md#sym-f2cef2e264292e64374485776f0bd23857fb53c7): [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L445), [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L587)
- [`begin`](../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L50), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L59), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L328), [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L598)
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L51), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L60), [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L329), [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L334), [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L521), [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L597)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L50), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L59), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L328), [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L350), [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L386), [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L407), [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L536), [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L599), [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L668)
- [`erase`](../../../symbols/f9.md#sym-f9423825bbdc0bb8f4adc5b2b82bf13d7b5a9d50): [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L670)
- [`find`](../../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L349), [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L385), [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L406), [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L535), [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L667)
- [`for_each`](../../../symbols/ea.md#sym-eaa7b46519bfcc73f5bcdb878bb298fdafcfdecf): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L50), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L59), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L328)
- [`insert`](../../../symbols/a2.md#sym-a26aafc1f521420b84a65c0884ceaff6c083f05b): [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L344), [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L548), [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L606)
- [`make_pair`](../../../symbols/c0.md#sym-c087b8a383720ea953fd432f3aea9b33ff23014c): [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L344), [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L548), [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L606)
- [`push_back`](../../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L145), [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L359), [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L397), [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L420)
- [`rbegin`](../../../symbols/64.md#sym-64ed3873f47fcb5725820b6e94039c3144e22009): [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L526), [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L614)
- [`rend`](../../../symbols/c8.md#sym-c810c92e2e651ecd9f907d2df388b7d790c13a71): [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L527), [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L615)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L298), [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L336), [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L354), [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L356), [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L377), [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L390), [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L392), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L413), [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L415), [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L455), [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L466), [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L623)

## Lexical fallback (review macro or parser coverage)
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L76) `void DxDynamicMesh::InsertVBIB( VERTEX* pVertices, WORD* pIndices, DWORD dwVertexNUM, DWORD dwFaceNUM )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L251) `BYTE* DxDynamicMesh::GetFreeVB( DWORD dwVertexNUM )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L264) `BYTE* pReturn(NULL);`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L347) `void SMeshDynamicRenderMan::InsertVBIB( DWORD dwPointer, VERTEX* pVertices, WORD* pIndices, DWORD dwVertexNUM, DWORD dwFaceNUM )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L383) `BYTE* SMeshDynamicRenderMan::GetFreeVB( DWORD dwPointer, DWORD dwVertexNUM )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L430) `BYTE* SMeshDynamicRenderMan::GetFreeVBInsertIB( DWORD dwIndex, LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L502) `void OnCreateDevice( IDirect3DDevice9* pd3dDevice )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L542) `else`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L552) `void InsertVBIB( DWORD dwPointer, VERTEX* pVertices, WORD* pIndices, const D3DXATTRIBUTERANGE& dwAttrib )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L575) `BYTE* GetFreeVB( DWORD dwPointer, const D3DXATTRIBUTERANGE& dwAttrib )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L580) `BYTE* GetFreeVBInsertIB( DWORD dwIndex, LPDIRECT3DINDEXBUFFERQ pIB, const D3DXATTRIBUTERANGE& sAttribTable )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L627) `void CheckVBIB( IDirect3DDevice9* pd3dDevice )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp#L651) `void Render( IDirect3DDevice9* pd3dDevice )`
